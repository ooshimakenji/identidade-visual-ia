# Exemplo completo: um caso real

Persona de IA de um projeto de vídeo de afiliado (casa e decoração, temporada de Natal, 31/10 a 02/11/2026). O projeto é privado: a persona, a conta e os arquivos ficam lá. Aqui ficam os passos, os prompts que funcionaram e os números. As imagens não foram copiadas.

## A bíblia (resumo)
- **Quem é:** apresentadora jovem, rápida, tom de amiga que conta um segredo. **Apresenta, não testemunha.**
- **Aparência:** uma linha só. O rosto é a referência anexada, não o texto.
- **Lugar fixo:** quarto claro e minimalista; selfie no celular, sorriso cúmplice.
- **Imperfeição: mínima** (é aspiracional): cabo do carregador na cama, cama meio desfeita, selfie levemente torta.
- **Conta:** uma só, no Shopee Video. A Bio declara que ela é personagem criada com IA. Outra conta exige outra persona: a regra brasileira proíbe o mesmo personagem de IA em várias contas.
- **Referências:**
  | arquivo | o que é |
  |---|---|
  | `persona/base.jpg` | imagem-base: selfie, 1536×2752 |
  | `persona/folha-personagem.jpg` | folha de personagem: 3 painéis em fundo cinza, camiseta branca, jeans claro, tênis branco; 16:9 |
  | `persona/folha-cenario.jpg` | folha de cenário: porta, cama com o carregador, janela com planta, escrivaninha com canto vazio; mesma luz do dia |
  | `persona/avatar.jpg` | recorte 800×800 da base, para a foto do perfil |
- **Bloco fixo:** `Woman from the reference images, <idade aproximada>, <cabelo>. Wearing <roupa>. No accessories.`

## Caso 1: imagem-base (31/10, Gemini Create image, modelo Pro)
- Prompt de realismo em português (o modelo está em `referencias/prompt-imagem.md`), com o visual e as imperfeições de cada candidata.
- **Resultado:** 3 prévias, **uma para cada persona candidata** (A, B e C), com pele real e cara de foto de celular. O dono escolheu uma delas.
- **Lição:** o modelo Flash também serviu numa selfie, mas o Pro foi o padrão.

## Caso 2: as folhas (31/10)
- Gerada no Gemini a partir da imagem-base anexada. **O rosto da folha bateu com o da selfie.**
- A folha do quarto foi gerada à parte: 4 ângulos, sem pessoas, 16:9.
- **O texto exato dos 2 prompts não foi guardado** (o motivo do `modelos/registro.md` existir).

## Caso 3: a persona vestindo o produto, com 2 referências (31/10 e 01/11)
- **Anexos:** a persona e a foto do anúncio de uma camisola estampada. Depois, a persona na sala + a foto real da variação branca deram a versão final.
- **No prompt:**
  - dizer o que NÃO pode mudar (estampa, cor, forma, nenhum personagem);
  - "do not use the face of the model in image 2".
- **Conferência lado a lado com 2 fotos reais:**
  - estampa completa: todos os motivos e o texto impresso;
  - alça, viés e barra iguais;
  - luminosidade −11,9 (cena noturna), contra 9,2 de variação entre as 2 fotos do vendedor;
  - matiz e saturação dentro de 5.
  - **Aprovada.**
- **Limite de plataforma:** a persona vestindo o produto desenhado por IA **não entra no TikTok**. Na Shopee, só fiel e com rótulo. As fotos reais continuam no resto do vídeo.

## Caso 4: cena de produto sem a persona (kit de jogo americano, 01/11)
Imagem (Gemini, com a foto do anúncio anexada; a estampa e as cores viraram marcadores):
```
Use the attached photo as the exact product reference. Exactly 4 round scalloped fabric placemats and 1 matching
table runner, <estampa> in <cores>, flat on a simple wooden dining table in a lived-in Brazilian home on Christmas
evening: everyday white plates and glasses, a small Christmas tree in the back corner, warm lamp light, a folded
dish towel on a chair. Vertical 9:16 smartphone photo, natural and slightly imperfect. The print, colors, shapes
and number of pieces match the reference exactly. No text, no logos.
```
- **A quantidade falhou 3 vezes:** veio com 5 jogos americanos. As tentativas foram "exactly 4", depois "table set for exactly 4 people…" e depois "closer framing… exactly 2". O enquadramento fechado foi ignorado.
- **Resolvido por recorte:** um 9:16 com a ponta do caminho e 2 jogos. Daí a regra "2 tentativas, depois recortar".

## Caso 5: clipes Veo (31/10 e 01/11)
- **Abertura:** a selfie animada (piscar, sorriso, boca fechada, câmera parada). 720×1280, 24 fps, 10 s. O rosto ficou igual ao da foto, sem marca d'água visível nos 2 s usados.
- **Camisola (2 clipes) e mesa (1 clipe):** a estampa se manteve. Os primeiros saíram 1280×720 até trocar o seletor para Portrait.
- **Cota:** 3 clipes em ~12 h.
- **No editor:** os clipes crus derrubaram o render do Remotion até serem normalizados (30 fps, sem B-frames).

## Caso 6: o teste real da skill (02/11, Gemini Create image, Pro, 9:16 pelo seletor)
- **Pacote 001:** kit de manta e capas de almofada, na sala. Anexos: a folha de personagem + uma foto do anúncio.
- **Resultado:**
  - **Acertou:** as 4 capas com estampas e letras na ordem, a manta com franja e a roupa da folha.
  - **Reprovou:** a decoração da foto do anúncio vazou como placa "Feliz Natal" na parede.
- **Edição na mesma conversa** ("change only the wall… plain bare beige wall"): passou nas portas, na prévia.

## O que o caso ensinou ao método
- O rosto se segura pela folha anexada, não pelo texto.
- Quantidade não se resolve no prompt depois de 2 tentativas.
- A proporção do vídeo está no seletor, não no prompt.
- Sem registro, o prompt que funcionou se perde (casos 1 e 2).
