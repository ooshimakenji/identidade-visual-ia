# Clipe animado a partir da imagem aprovada

**Só a partir de uma imagem que passou nas portas** (`produto-fiel.md`). O clipe herda a identidade da imagem: se a imagem estiver errada, todos os clipes saem errados.

## Referências, não último quadro
- **Imagens de referência ("Ingredients to Video") funcionaram bem melhor que "Last Frame"** nas lições de campo do Veo, em que o último quadro deu resultado ruim com frequência.
- **No máximo 3 imagens.** As extras são ignoradas sem aviso.
- **Não confirmado:** se o modo vídeo do app Gemini aceita várias imagens de referência. Testar uma vez e anotar no `FONTE.md`.

## Pacote do clipe
Mesmo formato do pacote de imagem (`SKILL.md`), com estes campos no lugar:
```
PACOTE: <persona> / <cena> / clipe / <data>
Objetivo:   <o mesmo da imagem aprovada>
Ferramenta: <ex.: app Gemini, Create video> · Proporção: Portrait 9:16 NO SELETOR
Anexos:     1) <imagem aprovada>   (máx. 3)
Ação:       <uma só>
Câmera:     <locked | um movimento nomeado>
Estado final: <como a cena termina>
Prompt (inglês, até ~200 palavras): <ação + câmera + bloco do produto "unchanged" + estado final + Dialogue/Audio + No text>
Trecho usado: <3–4 s, quais segundos>
Reprova se: <bloqueadores; + boca mexendo como fala; + mão mexendo no produto>
```

## O prompt do clipe
- **Inglês, até ~200 palavras:** **uma** ação, **um** movimento de câmera e o **estado final** escrito.
- **Câmera:**
  - parada: "The camera is locked and does not move." Nunca a palavra "tripod", que o Veo já desenhou na cena;
  - em movimento: um só, nomeado ("slow push-in").
- **A persona não fala:** "Dialogue: None. She does NOT speak. Mouth closed. Silent scene."
  - Não citar boca nem lábios em outro trecho: "lábios se apertam" vira fala.
  - "Smiles slightly" (sorriso de boca fechada) pode, e está no exemplo testado. O que não pode é ação da boca: falar, morder o lábio, apertar os lábios, rir aberto.
- **Áudio:** "Audio: no music." A trilha é sua. Sem essa frase, o Veo compõe música e mexe na cena.
- **Sem interação de mão com objeto** (porta abrindo, mão pegando o produto): deu 1 clipe usável em 12 na produção de referência. Mostrar o resultado (porta já aberta, produto já na mesa) ou resolver com corte.
- **Sem texto nem marca na cena.**
- **O produto, se aparecer:** colar o bloco fixo do produto e dizer que ele fica igual: "…stay flat and unchanged on the table the whole time".

Exemplo (kit, 01/11, gerado a partir da imagem aprovada):
```
Slow push-in toward the table, one smooth move, ending on the placemat in the foreground. Exactly 4 round
scalloped placemats and 1 runner stay flat and unchanged on the table the whole time. Warm lamp light, the
Christmas tree lights twinkle softly. No people. Audio: no music, quiet room tone. No text.
```

Exemplo (persona, abertura, 31/10). **Texto reconstruído:** o registro guardou os elementos (piscar, sorriso leve, cabeça inclinada, boca fechada, câmera parada, mesmo rosto, roupa e quarto, sem texto), não a frase exata:
```
She blinks, smiles slightly and tilts her head. Dialogue: None. She does NOT speak. Mouth closed. Silent scene.
The camera is locked and does not move. Same face, same clothes, same room as the reference. Audio: no music. No text.
```

## Formato e duração
- **Proporção no seletor da ferramenta.** No Gemini, o modo vídeo começa em "Landscape (16:9)", e "vertical" no prompt **não muda isso**: o clipe saiu 1280×720. Trocar para "Portrait (9:16)" antes de enviar; aí saiu 720×1280.
- O Veo devolve ~8–10 s (24 fps). Usar **3–4 s com rosto** e aparar na edição.
- **Clipe com a persona mais baixa no quadro** (rosto abaixo de um título): gerar em 720×1280, não em 1080×1920. O quadro maior pesa no render.
- **Antes de levar para um editor programático** (Remotion e afins): normalizar para 30 fps constante, sem B-frames, com o tempo começando em 0. Os clipes crus do Veo derrubaram o render ("No frame found"). Comando usado em 01/11:
  ```
  ffmpeg -v error -y -i CLIPE.mp4 -an -vf fps=30 -c:v libx264 -preset veryfast -crf 18 -g 15 -keyint_min 15 -bf 0 \
      -pix_fmt yuv420p -movflags +faststart CLIPE-n30.mp4
  ```
  - Conferir com `ffprobe` que o 1º `pts` é 0 e que não há DTS negativo.
  - Mesmo normalizado, o render da Remotion falhou de forma intermitente em 01/11, e a causa não foi isolada.

## Ao refazer
- **Mudar uma coisa por vez,** senão não se sabe o que resolveu.
- Conferir de novo pelas 4 passadas e pelos bloqueadores de `produto-fiel.md`.

## Medido na prática
- **Clipe Veo com 1 imagem manteve a estampa** nos quadros conferidos: camisola (2 clipes) e caminho de mesa (1 clipe), 31/10 e 01/11.
- **Cota de vídeo** (Gemini, plano pago do teste): esgotou no 3º clipe em ~12 h. Planejar 2–3 clipes por dia (`ferramentas.md`).
- **Sem marca d'água visível** nos 2 s usados. A SynthID, invisível, continua.
