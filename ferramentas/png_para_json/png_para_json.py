#!/usr/bin/env python3
"""
Converte um sprite pixel art PNG com fundo transparente em JSON (cores + mapa),
detectando automaticamente a grade de pixels lógicos para não perder pixels.

Uso:
  python png_para_json.py entrada.png saida.json --nome cama --max-cores 24 --preview preview.png
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


CHARS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@#$%&*+=-?!"


def detectar_grade(arr: np.ndarray, min_step: int = 4, max_step: int = 24):
    """Detecta o passo (largura/altura em px reais) e offset da grade pixel art."""
    f = arr.astype(np.float32)
    gx = np.abs(np.diff(f, axis=1)).sum(axis=2).sum(axis=0)
    gy = np.abs(np.diff(f, axis=0)).sum(axis=2).sum(axis=1)

    def melhor_passo(prof: np.ndarray):
        if prof.size == 0:
            raise ValueError("A imagem é pequena demais para detectar a grade.")
        media_global = float(prof.mean()) + 1e-6
        candidatos = []
        for p in range(min_step, max_step + 1):
            melhor_off, melhor_val = 0, -1.0
            for off in range(min(p, len(prof))):
                idx = np.arange(off, len(prof), p)
                val = float(prof[idx].mean())
                if val > melhor_val:
                    melhor_val = val
                    melhor_off = off
            candidatos.append((melhor_val / media_global, p, melhor_off))
        candidatos.sort(reverse=True)
        # Evita escolher múltiplos do passo real quando um menor tem pontuação próxima.
        top_score = candidatos[0][0]
        bons = [c for c in candidatos if c[0] >= top_score * 0.85]
        bons.sort(key=lambda c: c[1])
        return bons[0][1], bons[0][2], bons[0][0]

    px, ox, sx = melhor_passo(gx)
    py, oy, sy = melhor_passo(gy)
    step = px if abs(px - py) <= 1 else min(px, py)
    start_x = (ox + 1) % step
    start_y = (oy + 1) % step
    return step, start_x, start_y, (sx, sy)


def amostrar_grade(
    arr: np.ndarray, step: int, start_x: int, start_y: int
) -> np.ndarray:
    """Amostra o núcleo central de cada bloco step x step."""
    height, width, _ = arr.shape
    grid_width = (width - start_x) // step
    grid_height = (height - start_y) // step
    if grid_width < 1 or grid_height < 1:
        raise ValueError("O passo informado não cabe nas dimensões da imagem.")
    margin = max(1, step // 4) if step >= 4 else 0

    grid = np.zeros((grid_height, grid_width, 4), dtype=np.uint8)
    for gy in range(grid_height):
        y0 = start_y + gy * step
        y1 = y0 + step
        cy0 = y0 + margin
        cy1 = max(cy0 + 1, y1 - margin)
        for gx in range(grid_width):
            x0 = start_x + gx * step
            x1 = x0 + step
            cx0 = x0 + margin
            cx1 = max(cx0 + 1, x1 - margin)
            patch = arr[cy0:cy1, cx0:cx1, :]
            alpha = patch[:, :, 3]
            if np.median(alpha) >= 128:
                opaque = patch[alpha >= 128][:, :3]
                if len(opaque) > 0:
                    rgb = np.median(opaque, axis=0).round().astype(np.uint8)
                    grid[gy, gx, :3] = rgb
                    grid[gy, gx, 3] = 255
    return grid


def reduzir_paleta_preservando_detalhes(
    rgb_pixels: np.ndarray, max_cores: int
) -> np.ndarray:
    """Agrupa variações próximas e preserva cores raras distintas."""
    unique, counts = np.unique(rgb_pixels, axis=0, return_counts=True)
    order = np.argsort(-counts)

    centers = []
    weights = []
    for idx in order:
        color = unique[idx].astype(np.float32)
        weight = int(counts[idx])
        if centers:
            distances = [float(np.linalg.norm(color - center)) for center in centers]
            closest = int(np.argmin(distances))
            if distances[closest] <= 14.0:
                weights[closest] += weight
                continue
        centers.append(color)
        weights.append(weight)

    while len(centers) > max_cores:
        best_cost = 1e18
        best_pair = (0, 1)
        for i in range(len(centers)):
            for j in range(i + 1, len(centers)):
                distance = float(np.linalg.norm(centers[i] - centers[j]))
                pair_weight = min(weights[i], weights[j])
                cost = distance * (1.0 + 0.15 * np.log1p(pair_weight))
                if cost < best_cost:
                    best_cost = cost
                    best_pair = (i, j)
        i, j = best_pair
        if weights[j] > weights[i]:
            i, j = j, i
        weights[i] += weights[j]
        centers.pop(j)
        weights.pop(j)

    pairs = sorted(zip(weights, centers), key=lambda pair: -pair[0])
    return np.array(
        [np.round(pair[1]).astype(np.uint8) for pair in pairs], dtype=np.uint8
    )


def converter_png_para_json(
    src_path: Path,
    dst_path: Path,
    nome: str,
    max_cores: int = 24,
    forced_step: int | None = None,
    preview_path: Path | None = None,
):
    if not 1 <= max_cores <= len(CHARS):
        raise ValueError(f"--max-cores deve ficar entre 1 e {len(CHARS)}.")
    if forced_step is not None and forced_step < 1:
        raise ValueError("--step deve ser um inteiro positivo.")

    img = Image.open(src_path).convert("RGBA")
    arr = np.asarray(img)
    if not np.any(arr[:, :, 3] >= 128):
        raise ValueError("A imagem não contém pixels opacos.")

    if forced_step is not None:
        step = forced_step
        start_x, start_y = 0, 0
    else:
        step, start_x, start_y, scores = detectar_grade(arr)
        print(
            f"Grade detectada: bloco {step}x{step} px, "
            f"início=({start_x},{start_y}), "
            f"scores={scores[0]:.2f}/{scores[1]:.2f}"
        )

    grid = amostrar_grade(arr, step, start_x, start_y)
    mask = grid[:, :, 3] > 0
    ys, xs = np.where(mask)
    if len(xs) == 0:
        raise ValueError(
            "Nenhum pixel opaco foi encontrado na grade. "
            "Confira a imagem ou informe o passo correto com --step."
        )
    y0, y1 = int(ys.min()), int(ys.max())
    x0, x1 = int(xs.min()), int(xs.max())
    crop = grid[y0 : y1 + 1, x0 : x1 + 1]
    height, width, _ = crop.shape

    opaque_pixels = crop[crop[:, :, 3] > 0][:, :3]
    palette = reduzir_paleta_preservando_detalhes(
        opaque_pixels, max_cores=max_cores
    )
    colors = {
        CHARS[i]: (
            f"#{int(rgb[0]):02X}{int(rgb[1]):02X}{int(rgb[2]):02X}"
        )
        for i, rgb in enumerate(palette)
    }

    palette_float = palette.astype(np.float32)
    mapa = []
    preview_arr = np.zeros((height, width, 4), dtype=np.uint8)
    for y in range(height):
        row = []
        for x in range(width):
            if crop[y, x, 3] == 0:
                row.append(".")
            else:
                pixel = crop[y, x, :3].astype(np.float32)
                idx = int(
                    np.argmin(np.sum((palette_float - pixel) ** 2, axis=1))
                )
                row.append(CHARS[idx])
                preview_arr[y, x, :3] = palette[idx]
                preview_arr[y, x, 3] = 255
        mapa.append("".join(row))

    data = {
        "nome": nome,
        "largura": width,
        "altura": height,
        "bloco_original_px": step,
        "transparente": ".",
        "total_cores": len(colors),
        "cores": colors,
        "mapa": mapa,
    }

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    with dst_path.open("w", encoding="utf-8") as output:
        json.dump(data, output, ensure_ascii=False, indent=2)

    if preview_path:
        preview_path.parent.mkdir(parents=True, exist_ok=True)
        preview = Image.fromarray(preview_arr)
        scale = max(4, min(10, 900 // max(width, height)))
        preview.resize(
            (width * scale, height * scale), resample=Image.Resampling.NEAREST
        ).save(preview_path)

    opaque_count = int(np.sum(crop[:, :, 3] > 0))
    print(
        f"Salvo: {dst_path} ({width}x{height}, "
        f"{len(colors)} cores, {opaque_count} pixels opacos)"
    )
    return data


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("entrada", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("--nome", default="sprite")
    parser.add_argument("--max-cores", type=int, default=24)
    parser.add_argument("--step", type=int, default=None)
    parser.add_argument("--preview", type=Path, default=None)
    args = parser.parse_args()

    try:
        converter_png_para_json(
            args.entrada,
            args.saida,
            nome=args.nome,
            max_cores=args.max_cores,
            forced_step=args.step,
            preview_path=args.preview,
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
