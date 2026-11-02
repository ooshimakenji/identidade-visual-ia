# De onde vem cada regra

A skill foi montada em 01/11/2026 a partir do que foi **medido** num projeto real de vídeo de afiliado (Shopee Video, persona de IA; o projeto é privado) e de 2 repositórios MIT, reescritos para este caso.

**Regra nova genérica entra aqui, na skill.** O registro detalhado de cada medição fica nas notas do projeto de origem; esta página guarda o resumo e a data.

## Medido no projeto de origem (31/10 a 02/11/2026)
| regra | quando |
|---|---|
| Prompt de realismo de celular; imperfeição só no ambiente; nada de mofo | 31/10 |
| Folha de personagem de 3 painéis em fundo cinza + folha de cenário de 4 ângulos | 31/10 (método do Kotov, abaixo) |
| 2 referências numa imagem (persona + produto); ΔL −11,9 aceito contra 9,2 entre as fotos reais | 31/10 e 01/11 |
| Quantidade falhou 3×; recortar | 01/11 |
| Proporção do vídeo só pelo seletor; cota de 2–3 clipes; download pela diferença da pasta | 31/10 e 01/11 |
| Operação do Gemini pela extensão (`file_upload`, DOM, captura que trava, qual Chrome) | 31/10 e 01/11 |
| Clipe cru do Veo derruba o render; normalizar | 01/11 (Remotion 4.0.539) |
| Shopee 201777, diretriz BR, TikTok | lidos na fonte em 31/10 e 01/11 (`referencias/plataformas.md`) |
| Kling fora (§4.6), Firefly Video comercialmente seguro | 01/11 (`referencias/plataformas.md`) |

## Adaptado de repositórios (lidos via `gh api` em 01/11; ideias reescritas, sem cópia de texto)
- **`raphaelbgr/ai-video-prompting`** (MIT): `docs/veo3-field-lessons.md` e `docs/character-consistency.md`. São lições de uma produção brasileira no Veo 3.1 (fim de 2025 a início de 2026), não documentação do Google. Delas vieram:
  - referência > último quadro;
  - máximo de 3 referências;
  - bloco fixo colado igual;
  - pouco rosto no texto;
  - "locked camera", sem "tripod";
  - boca fechada;
  - "no music";
  - mão com objeto falhar 11 em 12;
  - mudar uma coisa por vez.
- **`wuwangzhang1216/DirectorSKILL`** (MIT, 304★): `assets/qc-checklist.md` (as portas de qualidade antes e depois, e os bloqueadores) e a seção Veo de `references/ai-video-tool-adapters.md`.
- **Sergey Kotov**, reel `instagram.com/reel/De-fAeOPYGE`: o método das folhas (3 painéis, fundo cinza, folha de locação, câmera com lente, luz e película). Só a ideia, analisada em 31/10.

## Procurado e não usado (busca de 01/11)
- `kingbootoshi/nano-banana-2-skill` (MIT, ★416) e `kkoppenhaver/cc-nano-banana` (MIT, ★382): **geram** pela API paga do Gemini. Não guardam identidade nem conferem produto. Ficam citados como adaptador opcional em `referencias/ferramentas.md`.
- `YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill` (★1895): **sem licença**. Não se copia.
- `smixs/visual-skills` (CC-BY-4.0): é direção de cinema, e a licença exige crédito.

## Calibração do `scripts/conferir.py` (provisória)
| limite | valor | de onde |
|---|---|---|
| matiz | 8° | provisório. A camisola ficou "dentro de 5", medida de outro jeito (01/11). 1º caso com este script: manta (02/11), Δmatiz −0,2° e ΔL −10,4, aprovada no olho |
| a*/b* em produto neutro | 6 (0–255) | herdado do medidor de fidelidade do projeto de origem, calibrado em foto × quadro de vídeo |
| luminosidade | 12 (0–255) | a camisola noturna deu −11,9 e foi aprovada no olho |
| com `--outra-real` | 1,5 × a variação entre as 2 fotos reais (nunca abaixo dos pisos acima) | a mesma lógica que aprovou a camisola |

**A cada caso novo,** anotar aqui o produto, os números e o veredito do olho. Se o script e o olho discordarem, o olho manda, e o limite é corrigido.

## Conferido depois do teste "olhos frescos" (01/11, ~0h)
- **Termos do Google** (`policies.google.com/terms`, em vigor desde 30/07/2026): não reivindica a propriedade do conteúdo gerado. Não há licença comercial explícita nem proibição de uso comercial. Detalhe em `referencias/plataformas.md`.
- **Teste "olhos frescos":** um agente Sonnet leu só esta pasta e montou 2 casos (a persona do projeto com o kit manta; uma persona nova, do zero). Cumpriu os 23 itens do gabarito escrito antes. As 20 lacunas que ele apontou viraram correções:
  - persona opcional e plataforma não informada;
  - recorte com a persona;
  - roupa nova;
  - "pouco rosto";
  - pele × defeito;
  - proporção das folhas;
  - pacote de clipe;
  - comando de normalização;
  - como achar a caixa e escolher a régua;
  - variações de estampa;
  - nome do pacote;
  - prompt da folha de cenário;
  - cena fora do lugar fixo.
- **Erro meu corrigido:** eu tinha escrito "gerar 3 prévias" de uma persona. Em 31/10, as 3 prévias foram uma para cada persona candidata (A, B e C).

## Teste real (02/11/2026, ~0h): a persona do projeto com o kit manta, Gemini pelo Chrome
- **Pacote:** o do agente "olhos frescos", corrigido pela skill (pacote 001).
- **1ª geração (1536×2752, 9:16):**
  - produto fiel: 4 capas na ordem e com as letras impressas; manta com franja;
  - persona com a roupa da folha e rosto parecido (o dono confirma);
  - **reprovada** por bloqueador: placa "Feliz Natal" desenhada, vazada da decoração da foto do anúncio.
- **2ª (edição na mesma conversa, mudando só a parede):** passa nas portas na prévia. O arquivo em resolução cheia não baixou (bloqueio de downloads seguidos do Chrome).
- **Cor da manta** (`conferir.py`, caixa no assento): Δmatiz −0,2°, ΔL −10,4. Passou, e o olho concorda.
  - **Erro meu nas caixas:** a 1ª caixa na foto do anúncio pegou um galho de pinheiro (Δa +8,8, falso). A caixa da régua (2ª foto do anúncio) caiu na sombra (ΔL −48) e abriria o limite de luz para 72.
  - **Remédio:** o script ignora régua com |ΔL| > 24 ou |Δmatiz| > 8° e diz por quê. Coberto no autoteste.
- **Download preso, lido no `Preferences` (02/11):** o perfil do Chrome usado pela extensão estava com 0 exceções em `automatic_downloads`, padrão "perguntar", embora a liberação tivesse sido feita na véspera.
  - Garantia de que a leitura estava certa: o mesmo bloco tinha outras 6 permissões preenchidas, e o Gemini aparecia em 4 delas.
  - "Perfil da extensão = o `Preferences` gravado quando a extensão abre aba" foi **1 caso**: o arquivo desse perfil foi gravado na hora em que a extensão abriu a aba, e o do outro perfil estava parado havia dias.
  - O aviso da barra de endereço **não foi visto**: a causa "bate com", mas não foi observada.

## Formatos de cena (02/11/2026, ~9h): `referencias/formatos.md`
- **Origem:** 13 reels avaliados em 01 e 02/11/2026. Os "comandos secretos" são pacotes de prompt entregues por DM e não foram copiados; os formatos foram reescritos com as regras desta skill.
- **Testado no Gemini com o kit manta:** unboxing com mãos, satellite zoom e o "depois" do problema → solução (status em `referencias/formatos.md`). O "antes" foi gerado sem avaliação, e o telão não foi testado (pausa).

## Por conferir
- **"1 download por aba nova"** (em `referencias/ferramentas.md`): não testado. O teste é baixar uma imagem numa aba nova.
- Termos do Gemini Apps e da API além dos Termos de Serviço gerais (não achados em 01/11).
- Se o modo vídeo do app Gemini aceita várias imagens de referência.
- Firefly Video logado: gerações grátis por dia, 9:16 e resolução.
