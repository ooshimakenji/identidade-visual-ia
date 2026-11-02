# Produto fiel ao anúncio: geração, conferência e bloqueadores

## A regra que manda
- **Shopee** (AI-Generated Content Guidelines, artigo 201777, em vigor desde 01/08/2026):
  - **permitido:** "using AI to enhance presentation while keeping product details accurate and consistent with the listing". Produto fiel num cenário de IA pode;
  - **proibido:** "altering colour, size, material, shape, weight, or design beyond the actual listing".
- **TikTok:** "AI must not be used to replace or fabricate product displays". No TikTok, o produto aparece **só pela foto real**: nada de persona vestindo ou segurando produto desenhado por IA.

Detalhes e penalidades: `plataformas.md`.

## Ordem de geração
1. **Imagem do produto no ambiente**, com a foto real anexada.
2. **Conferência lado a lado** com a foto real (abaixo). Só segue se passar.
3. **Clipe,** a partir da imagem aprovada (`clipe.md`).

Erro pego antes de gastar cota custa uma edição. Pego depois, custa todos os clipes feitos em cima dele.

## O que não pode mudar
- **Cor:** matiz e saturação. A luminosidade pode variar com a luz da cena (ver "Régua" abaixo).
- **Estampa, com todos os elementos.** Numa camisola estampada, por exemplo: cada motivo da estampa e o texto impresso, todos presentes.
- **Forma, corte, comprimento e acabamentos** (alças, viés, barra, franja).
- **Material aparente:** MDF não vira madeira maciça, impressão plana não vira escultura em volume.
- **Número de peças** e o que vem no kit.
- **Nenhum elemento novo no produto:** personagem, logo ou texto.

**Ângulo:** só com foto real daquele ângulo anexada (costas, alça, detalhe). Sem foto real do ângulo, ele não entra.

**Variações (anúncio com várias cores ou estampas):**
- **uma variação por cena**: a que o vídeo vende e o link leva;
- a foto anexada é **dessa** variação;
- o bloco do produto descreve a estampa pelos elementos visíveis (formato: "<motivo 1>, <motivo 2>, <motivo 3>, '<texto impresso>' script");
- foto de outra variação não entra nem como régua de cor.

## Quantidade: 2 tentativas, depois recortar
Em 01/11, "exactly 4 placemats" voltou com 5 jogos americanos **3 vezes seguidas**, inclusive pedindo enquadramento fechado.
- **O que resolveu:** recortar eu mesmo um 9:16 da imagem mostrando só parte da mesa (a ponta do caminho e 2 jogos). Parte da mesa não afirma quantidade, e o recorte não altera o produto.
- **Regra:** depois de 2 tentativas, recortar.
- **Recorte com a persona na cena:** o recorte nunca corta o rosto. Se não der para mostrar parte do produto com o rosto inteiro, a saída é uma cena **só de produto**, sem a persona.
- **O recorte não contradiz a fala** ("quatro capas" com 2 à vista): ele não afirma quantidade. A quantidade fica com a foto real do anúncio, que mostra o kit inteiro em outra cena do vídeo. Se o vídeo não tiver essa cena, não recortar.
- O recorte tem resolução menor: conferir se o lado menor ainda cobre a área onde a imagem vai aparecer no vídeo.

## Conferência lado a lado
```
uv run -q --with opencv-python-headless --with numpy python -I scripts/conferir.py REAL.jpg GERADA.jpg \
    --caixa-real x,y,w,h --caixa-gerada x,y,w,h [--outra-real REAL2.jpg --caixa-outra x,y,w,h]
```
- **Lado a lado:** grava `GERADA-conferir.jpg` (real à esquerda, gerada à direita, caixas em amarelo). O Claude **abre e olha**: estampa, forma, peças e acabamentos. Nenhum número substitui essa olhada.
- **Caixas obrigatórias quando a cena é outra.** Sem caixa, a média de cor mediria o cômodo inteiro, não o produto. O script se recusa a medir cor sem caixa, a não ser com `--mesma-cena`.
- **Achar a caixa:**
  - gerar uma cópia com grade de 10%: `ffmpeg -v error -i FOTO.jpg -vf "drawgrid=w=iw/10:h=ih/10:t=2:c=yellow@0.7" grade.jpg`;
  - abrir a cópia e ler `x,y,w,h` em pixels **da imagem original**;
  - medir **a mesma parte** do produto nas duas imagens (ex.: só a manta, sem as almofadas);
  - cada parte com cor própria (manta e capas, por exemplo) leva sua própria rodada.
- **Régua:** a 2ª foto real precisa mostrar **o mesmo produto, na mesma variação**. A caixa vai na mesma parte. Uma foto de outra estampa serve de régua só para a parte que não muda (a manta vermelha, que é igual nas duas).
- **Cor:**
  - o script compara a matiz pelo ângulo da média em Lab;
  - para produto neutro (branco, cinza, preto), compara a* e b*;
  - avisa quando passa do limite e sai com código 1.
- **Régua (`--outra-real`):** passar uma segunda foto real do mesmo produto. As fotos do próprio vendedor já variam de luz entre si, e o limite se abre na medida dessa variação.
  - Na camisola: a gerada saiu com luminosidade −11,9 (cena noturna); entre as 2 fotos reais, a luminosidade já variava 9,2. Matiz e saturação ficaram dentro de 5, e foi aprovada.
- **Limiares provisórios,** calibrados num caso só. Cada caso novo vai para o `FONTE.md`.

## Portas de qualidade
**Antes de gerar** (custa nada):
- a cena ilustra qual frase do roteiro?
- as referências certas estão anexadas, e só elas?
- o bloco do produto foi colado igual?
- no clipe: 1 ação, 1 movimento de câmera e o estado final estão escritos?

**Depois de gerar:**
- **Imagem:** lado a lado + `conferir.py` com caixas.
- **Clipe:** assistir 4 vezes:
  1. em velocidade normal;
  2. a 0,25× (mãos e rosto);
  3. sem som;
  4. o produto quadro a quadro contra a foto real.

**Bloqueadores (refazer, mesmo com o resto bom):**
- o produto mudou (cor, estampa, peças, formato, material). É o único que também quebra a regra da Shopee;
- o rosto da persona mudou, ou a roupa mudou no meio do clipe;
- dedo a mais; mão ou rosto deformados;
- texto, legenda ou marca d'água desenhados;
- objeto que some, aparece ou vira outro no meio do clipe;
- a persona "fala" (a boca mexe como fala) num clipe em que ela não fala.

Bloqueador não se negocia com nota. O resto (luz levemente diferente, câmera um pouco mais rápida) se corrige na edição: aparar, cortar, recortar.
