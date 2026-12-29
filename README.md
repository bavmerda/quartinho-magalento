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

O catálogo tem 95 itens. A lista abaixo está agrupada por estilo; no editor, também é possível filtrar por tipo e combinar os filtros:

### Fofo (36)

Abajur, almofada creme, almofada rosa, aquário, bandeirinhas, banquinho planta, cama, caneca, cobertor dobrado, cobertor frente, criado-mudo, despertador, estante, flor vasinho, janela cortinas, lixeira, luzinhas, mesa centro, monstera, mural cortiça, pilha livros, planta média, planta pendurada, prateleira livros, prateleira simples, presente, quadro flores, quadro mini, quadro paisagem, sofá, tapete boho, tapete oval, tapete rosa, treliça plantas, trepadeira e ursinho.

### Gamer (20)

Almofada coração, cadeira gamer, cama gamer, cobertor gamer, console portátil, gabinete gamer, headset gato, janela gamer, mesa gamer, monitor azul, monitor roxo, mouse mousepad, neon controle, neon coração, painéis RGB, puff rosa, suculenta gamer, tapete controle, teclado gamer e webcam rosa.

### Gótico (12)

Almofada caveira, bola cristal, cama gótica, cobertor gótico, ervas secas, estante gótica, janela vitral, mesa cristal, poltrona gótica, tapeçaria lua, tapete morcego e velas góticas.

### Otaku (16)

Cama otaku, caneta digital, cobertor otaku, estante mangá, gatinho sorte, janela persiana, luminária mesa, máquina gachapon, mesa desenho, mesa digitalizadora, notebook, pelúcia coelho, porta-lápis, pôster anime, tapete coelho e vitrine figures.

### Patricinha (11)

Abajur dourado, cama patricinha, chaise rosa, cobertor patricinha, guarda-roupa dourado, janela patricinha, lustre dourado, penteadeira dourada, quadro vestido, tapete coração e vaso rosas.

## Sobre o arquivo

As ilustrações dos itens, paredes e pisos estão incorporadas no próprio `Quartinho.html` como imagens PNG em Base64. Assim, o editor funciona sem buscar esses recursos em um servidor externo.

Para preparar sprites transparentes em formato JSON, consulte o [guia do conversor PNG para JSON](ferramentas/png_para_json/README.md). Essa ferramenta é independente do editor.

## Cenários animados

A [galeria de cenários](Cenarios/cenarios_pixel_art_galeria_animada_160_160.html) reúne cinco cenas em pixel art com animações independentes. Abra o arquivo diretamente no navegador para alternar entre os cenários, pausar a animação e ajustar a velocidade. Os dados JSON de cada cena também podem ser copiados ou baixados pela própria interface.
