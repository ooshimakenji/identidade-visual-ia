# Ferramentas: o adaptador do Gemini (testado) e como avaliar qualquer outra

O método (ficha, pacote, conferência, registro) não depende da ferramenta. O que muda de uma para outra:
- como se anexa a referência;
- onde se escolhe a proporção;
- como se baixa o arquivo;
- quanto se pode gerar;
- **se o resultado pode ser usado comercialmente.**

## Status (01/11/2026)
| ferramenta | status | o que se sabe |
|---|---|---|
| **App Gemini: Create image** (modelos Pro e Flash) | **testado** 31/10 e 01/11 | O Pro deu realismo de celular; o Flash também serviu numa selfie. 2 referências numa geração funcionaram. Saída 1536×2752 |
| **App Gemini: Create video** (Veo) | **testado** 31/10 e 01/11 | Retrato só pelo seletor. 720×1280, 24 fps, ~10 s. Cota de 2–3 clipes por dia |
| API Gemini via CLI `kingbootoshi/nano-banana-2-skill` | não testado | MIT, ★416 (conferido pela API do GitHub em 01/11). Imagens de referência, cobra por imagem, exige chave da API e o Bun. Serve para gerar sem navegador |
| Firefly Video (Adobe) | não testado | É o único marcado "Comercialmente seguro" pela Adobe. 1 geração grátis por dia, segundo vídeo de terceiro, não conferido |
| Modelos de parceiros no Firefly (Kling, Veo, Seedance) | **Kling fora** | Os termos do Kling (§4.6) proíbem uso comercial sem permissão por escrito, e o §4.5 exige a marca dele. Para parceiros, a Adobe diz que a decisão de uso comercial é do criador |
| Google Flow | não testado | 50 créditos por dia, segundo vídeo de terceiro, não conferido |
| **ChatGPT: Criar imagem** (plano Plus, GPT-6.2) | **testado** 10/12 (1 folha de personagem) | Segurou o rosto da imagem-base na folha de 3 painéis. 16:9 pelo prompt deu 1672×941. ~15 s. PNG com manifesto C2PA, sem marca visível. Checklist completo no "Adaptador ChatGPT" abaixo |
| Sora (vídeo da OpenAI) | **fora: descontinuado** | `sora.chatgpt.com` mostra "Sora is no longer available" e só oferece exportar dados; o "+" do ChatGPT não tem vídeo (conferido em 10/12). Blogs dão o fim em 26/04/2026, sem substituto. Clipe continua no Gemini (Veo) |
| Midjourney e outros | não testados | Passar pelo checklist abaixo antes do primeiro uso. Não afirmar recurso que não foi conferido |

## Checklist para qualquer gerador novo (antes do 1º uso)
Responder as 8 perguntas, com fonte, e anotar no `FONTE.md`:
1. **Referências:** aceita imagem anexada? Quantas? As extras são ignoradas ou dão erro?
2. **Proporção:** escolhida no prompt ou num seletor? Qual é o padrão?
3. **Licença comercial do resultado:** ler os termos na fonte. Um modelo de parceiro dentro da ferramenta pode ter outra licença (Firefly × Kling).
4. **Marca d'água:** visível? Invisível (SynthID e afins)? Ela não pode ser apagada.
5. **Cota e custo:** quanto rende por dia ou por real; o que acontece quando acaba.
6. **Download em resolução cheia:** qual botão, qual formato, para onde vai o arquivo.
7. **Histórico:** a conversa fica salva? Guardar o link na ficha, para retomar.
8. **Modelos:** qual usar para realismo e qual para rapidez.

Depois, um teste curto: gerar a folha de personagem de uma persona que já existe e conferir o rosto contra a imagem-base. Se a ferramenta não segura o rosto com a folha anexada, ela não serve para o método.

## Adaptador Gemini (app web), operado pelo Claude no Chrome
Ferramentas da extensão Claude in Chrome: `tabs_context_mcp`, `navigate`, `find`, `file_upload`, `javascript_tool`, `computer`.

### Antes de começar
- **Conferir QUAL Chrome está conectado** (`list_connected_browsers`). Em 31/10 havia 2 navegadores conectados, e eu operava o de outro computador: as imagens vinham 0×0, e concluí errado que "não baixa pela extensão".
- A aba da extensão pode abrir em outra janela, que o dono não vê. Mandar sempre o **link da conversa**.
- **Com um render pesado rodando, a extensão não responde** (navigate, find e JS dão timeout). Gerar com a CPU livre.
- Liberar no Chrome "vários downloads automáticos" para `gemini.google.com` (`chrome://settings/content/automaticDownloads` → "Permitido…" → Adicionar). Sem isso, só o 1º download de cada aba chega. Esse ajuste é do dono.
  - **Conferir se ficou gravado** antes de contar com ele. No `Preferences` do perfil (`%LOCALAPPDATA%\Google\Chrome\User Data\<perfil>\Preferences`), o Gemini tem de aparecer em `profile.content_settings.exceptions.automatic_downloads`.
  - O perfil da extensão é aquele cujo `Preferences` é gravado na hora em que a extensão abre uma aba (1 caso, 02/11).
  - Em 02/11, essa chave estava vazia no perfil da extensão, embora o dono tivesse liberado na véspera. O mesmo bloco tinha outras 6 permissões preenchidas, então a leitura estava certa.
  - Sem a permissão gravada, baixar 1 imagem por aba nova. **Ainda não testado**; ver `FONTE.md`, "Por conferir".

### Gerar imagem
1. "+" → **Create image**. Para realismo, escolher o modelo **Pro**.
   - **Proporção:** o modo imagem tem seletor "Aspect ratio" abaixo da caixa, com 1:1, 9:16, 3:4, 4:3 e 16:9 (conferido em 02/11). As opções são `div`s: clicar por script no texto "9:16".
   - **Cuidado com a galeria de estilos:** ao entrar no modo imagem, a tela troca de layout e mostra estilos ("Enamel pin", "Monochrome"…). Um clique ali **adiciona o estilo à fileira de anexos** e muda a imagem inteira.
   - **Antes de enviar, conferir a fileira de anexos:** só os arquivos do pacote. Estilo intruso sai pelo "x". Em 02/11 apareceram 3 "attachment" para 2 arquivos.
2. **Anexar sem a janela nativa:** abrir o "+" e usar o `file_upload` no elemento de arquivo do menu. O `find` acha esse elemento: "Upload photos" ou um botão sem nome do tipo `file`.
   - até 10 MB por chamada;
   - 2 imagens de uma vez funcionaram;
   - **não clicar em "Upload files":** abre a janela nativa, que a extensão não opera.
3. **Escrever o prompt pelo DOM** e mandar com o clique em "Send message":
   ```
   document.querySelector('.ql-editor').focus(); document.execCommand('insertText', false, PROMPT)
   ```
4. A captura de tela trava com frequência ("Page.captureScreenshot timed out"). Dá para operar só pelo DOM, com `javascript_tool`.
5. Uma aba travada não volta: abrir aba nova.

### Gerar vídeo (Veo)
1. "+" → **Create video** → **Aspect ratio: Portrait (9:16)**.
   - O botão fica abaixo da caixa de texto, fora do quadro da captura.
   - Com o menu aberto, a captura trava ("renderer frozen"): escolher a opção por script dentro de `.cdk-overlay-container`.
2. Anexar a imagem aprovada (como acima) e mandar o prompt. Leva ~1–2 min.
3. **Cota:** esgotou no 3º clipe em ~12 h (plano pago do teste). O aviso diz a hora da volta ("Videos will be available again on…").

### Corrigir um defeito sem refazer tudo
- **Pedir a edição na mesma conversa** funcionou em 02/11 (1 caso): "Keep everything in this image exactly the same: <persona, roupa, produto>. Change only <a parte>: <como deve ficar>."
- A placa de texto sumiu e o produto e a persona continuaram fiéis.
- A composição muda um pouco. Conferir de novo pelas portas, como uma geração nova.

### Baixar
- Botões com `aria-label` **"Download full size image"** e **"Download video"**.
- **Para esperar a imagem gerada,** procurar `img` **dentro do último `model-response`**. Os anexos enviados também são `blob:` e enganam um laço que olha a página inteira (02/11).
- **1º download chega em segundos** (02/11). **O 2º não chegou em ~5 min**: o Chrome segura downloads seguidos até o dono liberar na barra de endereço. É o mesmo de 31/10. A liberação de 01/11 não estava gravada no perfil (ver "Antes de começar").
  - Pedir ao dono para liberar antes de uma rodada com várias imagens.
  - Ou baixar 1 por conversa nova.
- **Achar o arquivo pela diferença da listagem** da pasta Downloads antes e depois do clique. Filtrar por horário pegou uma imagem do dia anterior.
- O 1º download levou ~40 min para chegar (31/10). Os seguintes não chegaram até o dono liberar "vários downloads".
- Alternativa para vídeo: `fetch(video.src)` dentro da página funciona (5,4 MB, `video/mp4`). A extensão bloqueia devolver URL com token ("[BLOCKED: Cookie/query string data]"), então `curl` por fora não dá.
- **Não funcionaram:**
  - `Clipboard.SetImage` do PowerShell (o shell não acessa a área de transferência da sessão);
  - ler o canvas da imagem gerada (fica "tainted").

## Adaptador ChatGPT (chatgpt.com), operado pelo Claude no Chrome
Testado em 10/12/2026, plano Plus, com 1 geração: a folha de personagem da persona do caso real, a partir da imagem-base.
O rosto, as sardas, o sorriso e os cachos bateram com a base. É 1 amostra: refazer a conferência a cada cena.

Checklist:
1. **Referências:** "+" → "Criar imagem" e depois `file_upload` no input **"Anexar fotos"** (o `find` acha; não clicar em
   "Adicionar fotos e arquivos", que abre a janela nativa). 1 anexo testado; mais de 1 **não testado**. O anexo é
   **reduzido no envio** (1536×2752 virou 1143×2048).
2. **Proporção:** pelo prompt. "16:9" no texto deu 1672×941. Não apareceu seletor. 9:16 **não testado**.
3. **Licença:** `plataformas.md`, "Licença comercial".
4. **Marca d'água:** nenhuma visível. O PNG traz **manifesto C2PA** da OpenAI (`c2pa`, `jumb` e `OpenAI` nos bytes do
   arquivo). Não remover; o rótulo de IA continua obrigatório.
5. **Cota:** não medida. O dono já viu "Limite de gerações atingido" numa conversa antiga.
6. **Download:** clicar na imagem → botão **"Baixar"**. O PNG chega em segundos na pasta Downloads, com o título que
   o ChatGPT dá à imagem (ex.: "Retrato triplo em estúdio com cachos.png"). Achar pela diferença da listagem.
7. **Histórico:** a conversa ganha link (`chatgpt.com/c/<id>`) logo depois do envio. Guardar na ficha.
8. **Modelos:** o seletor mostrava "GPT-6.2"; não houve escolha de modelo de imagem.

Operação:
- **Galeria de estilos:** ao entrar em "Criar imagem" aparece uma galeria ("Em alta", "Modelos"). Não clicar: no Gemini,
  um estilo clicado entrava na imagem. **Não testado** no ChatGPT.
- **Prompt:** clicar na caixa e usar `type`. Mandar pelo botão de enviar.
- **Esperar a imagem:** procurar `main img` com `alt` diferente de "Anexo do usuário" (o anexo também é `img`).
- Na imagem gerada há o botão **"Editar"**, para corrigir um defeito na mesma conversa. **Não testado.**
- **Vídeo: não existe** (o Sora foi descontinuado; ver a tabela).

### Sem o Chrome
O dono cola o pacote no Gemini, na ordem de anexos do pacote, e devolve o arquivo. O Claude confere (`conferir.py`) e registra. O método não muda.

## Adaptador API (opcional, não testado)
Para gerar sem navegador, em lote ou de madrugada: `kingbootoshi/nano-banana-2-skill` (MIT). Antes de usar:
- conferir o custo por imagem;
- conferir a licença do resultado nos termos da API do Gemini;
- conferir quantas referências ele aceita;
- passar o checklist acima.

O pacote de geração é o mesmo; só muda a entrega.
