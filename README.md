# Quartinho

Um editor de quartos em pixel art, no estilo *dollmaker*, feito em um único arquivo HTML. Ele exibe uma pequena sala personalizável: escolha a parede e o piso, depois decore o espaço com móveis e objetos.

## Como usar

Abra `Quartinho.html` em um navegador. Não é preciso instalar dependências nem iniciar um servidor. Filtre os itens por tipo (camas, mesas, assentos, janelas, tapetes, estantes, plantas, iluminação, eletrônicos, decoração ou objetos), combine com o filtro de estilo e/ou pesquise. Clique em um item para adicioná-lo ao quarto e arraste-o para posicionar.

O editor também permite redimensionar, espelhar, duplicar, apagar e organizar os objetos em camadas. LEDs gamer, néons, luzinhas, abajures, luminária, lustre e velas têm brilhos animados e suaves; as animações respeitam a preferência do sistema por movimento reduzido. Guias de alinhamento e ímã podem ser ativados ou desativados. A faixa de divisão entre parede e piso acompanha a cor principal de cada piso. O quarto é salvo automaticamente no armazenamento local do navegador.

A interface inicia no tema escuro. Use o botão **Tema escuro** para alternar entre os temas escuro e claro.

## Paredes e pisos

Ao abrir o editor pela primeira vez, a sala vem montada com uma composição inicial. O padrão é **corações creme** na parede e **madeira diagonal** no piso.

- **Paredes:** gótica, corações creme, listras rosa e parede lisa com cor selecionável.
- **Pisos:** madeira, madeira escura, madeira diagonal, madeira diagonal escura, xadrez rosa, xadrez diagonal rosa e xadrez diagonal lilás.

## Itens disponíveis

O catálogo reúne 562 itens em estilos como fofo, gamer, gótico, otaku e patricinha. Além de filtrar por tipo e estilo, é possível explorar ambientes como cozinha, banheiro, escritório, lavanderia, sala, quarto e jardim.

## Sobre o arquivo

As ilustrações dos itens, paredes e pisos estão incorporadas no próprio `Quartinho.html` como imagens PNG em Base64. Assim, o editor funciona sem buscar esses recursos em um servidor externo.

Para preparar sprites transparentes em formato JSON, consulte o [guia do conversor PNG para JSON](ferramentas/png_para_json/README.md). Essa ferramenta é independente do editor.

## Cenários animados

A [galeria de cenários](Cenarios/cenarios_pixel_art_galeria_animada_160_160.html) reúne cinco cenas em pixel art com animações independentes. Abra o arquivo diretamente no navegador para alternar entre os cenários, pausar a animação e ajustar a velocidade. Os dados JSON de cada cena também podem ser copiados ou baixados pela própria interface.

## Jogo Melancia Dash

O [Melancia Dash](melancia_dash_pixel_runner.html) é um jogo de plataforma em pixel art, jogável no computador e no celular. Salte entre ilhas, desvie de espinhos e use o dash para estourar melancias. Abra o arquivo diretamente no navegador.
