# Conversor de PNG transparente para JSON

Esta pasta contém um script independente para transformar sprites pixel art em PNG com transparência em JSON. O conversor detecta a grade lógica, recorta as bordas transparentes e gera uma paleta de cores junto com um mapa de caracteres.

O JSON produzido é um formato de dados para sprites; o editor `Quartinho.html` continua usando suas imagens PNG incorporadas em Base64.

## Arquivos desta pasta

- `png_para_json.py`: conversor de linha de comando.
- `requirements.txt`: dependências Python.
- `exemplos/exemplo_sofa.png` e `exemplos/exemplo_mesa_centro.png`: PNGs transparentes de exemplo, copiados do pacote de móveis frontais e renomeados.

## Instalação

Requer Python 3.10 ou superior.

No PowerShell do Windows:

```powershell
cd ferramentas\png_para_json
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS ou Linux:

```sh
cd ferramentas/png_para_json
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Converter uma imagem

Execute o comando a partir desta pasta. Por exemplo, para converter o sofá:

```powershell
python png_para_json.py exemplos\exemplo_sofa.png saida\sofa.json --nome sofa --max-cores 24 --preview saida\sofa_preview.png
```

Para a mesa de centro:

```powershell
python png_para_json.py exemplos\exemplo_mesa_centro.png saida\mesa_centro.json --nome mesa_centro --preview saida\mesa_centro_preview.png
```

O script cria a pasta de saída se ela ainda não existir. O JSON inclui o nome, dimensões lógicas, tamanho do bloco original, paleta (`cores`) e o mapa (`mapa`). O caractere `.` representa transparência. A prévia opcional amplia o resultado com interpolação nearest-neighbor para facilitar a inspeção.

## Opções

- `--nome`: identificador gravado no JSON; padrão `sprite`.
- `--max-cores`: limite da paleta; padrão `24`.
- `--step`: tamanho conhecido de cada bloco da grade em pixels reais. Se omitido, o conversor tenta detectá-lo automaticamente.
- `--preview`: caminho opcional para salvar uma prévia ampliada.

Use uma imagem PNG RGBA com fundo transparente e arte em pixel art. Confira a prévia antes de usar o mapa. Se a detecção automática escolher uma grade incorreta, informe o tamanho do bloco com `--step`.
