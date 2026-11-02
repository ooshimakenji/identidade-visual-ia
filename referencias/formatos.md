# Formatos de cena para vídeo de produto (catálogo)

**Origem:** formatos dos reels que circulam como "comandos secretos" (pacotes de prompt entregues por DM), avaliados em 02/11/2026. Nenhum deles é skill instalável; o que se aproveita é o formato. Cada um foi reescrito com as regras desta skill: produto fiel à foto anexada, frase positiva de quantidade e nada de texto inventado.

**Status:** *testado* = gerado no Gemini e conferido pelas portas (`produto-fiel.md`) com o kit manta (os resultados estão no `FONTE.md`, "Formatos de cena"). *não testado* = só o pacote existe.

## Formatos que valem
| formato | para que serve no vídeo | status | prompt-base (inglês; colar o bloco do produto antes) | reprova se, além dos bloqueadores gerais |
|---|---|---|---|---|
| **Unboxing com mãos** (POV, sem rosto) | mostra **o que vem no kit**, sem depoimento | testado: passa com ressalva | `Top-down POV smartphone photo: two hands with natural short nails <manga da roupa aprovada> lifting the lid of a plain brown kraft cardboard box on a light wooden floor. Inside the box, <produto> arranged so every piece is visible. Crumpled plain white tissue paper beside the box. Soft daylight from a window.` + `No logos or labels on the box.` | peça escondida (no teste, uma das 4 capas ficou coberta: pedir `side by side, all <N> fully visible`); caixa com logo; peça que o anúncio não inclui (ex.: enchimento de almofada) |
| **Satellite zoom** (clipe) | gancho dos 3 s: a câmera desce do espaço até o cômodo | testado: passa | `One continuous shot with no cuts. It starts as a satellite view of the Earth at dusk over <região>. The camera dives straight down through thin clouds, over a city glowing with <luzes>, to the rooftop of a small house, and in through a window into <cômodo>, ending close on <lugar vazio onde o produto vai entrar>. Smooth, accelerating, realistic, cinematic. No people, no text, no logos.` | o produto aparece desenhado no clipe. **Ele entra no corte seguinte, pela imagem aprovada**: assim a fidelidade fica garantida pela imagem, não pelo vídeo |
| **Problema → solução** (par antes/depois) | contraste de 2 cenas; a fala é de apresentação ("sofá sem graça? …") | "depois": testado, passa com ressalva; "antes": gerado, não avaliado | "depois": cena normal com o produto. "antes": **edição da mesma conversa**: `Keep everything in this image exactly the same: <cômodo, móveis, luz, ângulo>. Remove only <produto>.` | "antes" com sujeira ou dano (exagera o problema); qualquer mudança além de tirar o produto. **Luz do dia**: a cena noturna escureceu a manta (ΔL −23,6) |
| **Telão na rua** (gancho visual) | o produto num telão de LED, na cidade à noite | não testado | `Use the image as the exact content shown on a screen. A giant curved LED billboard on the corner of a tall building at night, on a busy <cidade> street, displaying exactly the reference photo, unchanged, as a flat image filling the screen. People walking below, slightly motion-blurred. Smartphone photo from the street, looking up.` + `No other text, no logos, no prices.` | a foto no telão mudou. **Plano B:** gerar o telão vazio e colar a foto real por perspectiva (OpenCV), o que garante a fidelidade |
| **Ensaio de anúncio** (foto de estúdio do produto) | cena "de catálogo" para o corte de detalhe | não testado | cena de estúdio com fundo liso e luz de softbox, com o bloco do produto e a foto anexada | fundo com texto ou preço; produto mudado |

## Formatos que NÃO servem (e por quê)
| formato | onde apareceu | motivo |
|---|---|---|
| **Produto gigante** | ChatGPT `/PRODUTOGIGANTE` | muda o tamanho: a Shopee proíbe "altering … size … beyond the actual listing" |
| **Print de conversa** com o produto | ChatGPT `/MENSAGEMDETEXTO` | vira depoimento falso ("avaliações falsas usando IA", na diretriz BR) |
| **Cartaz com preço** / "Black Friday" / animação de promoção | Gemini e ChatGPT (Black Friday) | o preço muda e a promoção vence, e o vídeo segue no ar como "misleading price"; o projeto também proíbe preço no vídeo |
| **Bundle** (vários produtos gerados juntos numa imagem) | `/black-friday-bundle` | cada produto a mais multiplica o risco de infidelidade. Para lista, mostrar as fotos reais lado a lado na edição |
| **Revelação de logo** de marca | Google Flow | logo de terceiro sem autorização (diretriz BR) |
| **Apresentador falando** (avatar com lip sync) | `digital-human-koubo` (MIT; gera pelo Renoise, que é pago) | só se a persona passar a falar para a câmera. Hoje a voz é narração |

## Como usar
1. Escolher o formato pela **frase do roteiro** (passo 2 da skill), não pelo formato da moda.
2. Montar o pacote normal (`SKILL.md`). O prompt-base entra no bloco "cena".
3. Depois de gerar, as portas de sempre. **A caixa de cor do `conferir.py` se acha pela cor do produto**, não no olho (no teste, 2 caixas escolhidas no olho pegaram franja com sombra e capa branca).
4. Registrar no `registro.md` do projeto e atualizar o status aqui.
