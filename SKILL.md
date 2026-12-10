---
name: identidade-visual-ia
description: Gera imagens e clipes de IA mantendo a MESMA identidade visual (mesmo rosto, roupa, cenário e estilo) e o produto fiel ao anúncio, em qualquer gerador (Gemini testado em imagem e vídeo; ChatGPT testado em imagem; Firefly, Midjourney e API pelo checklist). Use quando pedirem "gerar a persona", "mesmo rosto", "personagem consistente", "folha de personagem", "character sheet", "cena com o produto", "criar persona nova", "animar a imagem" ou "clipe a partir da imagem", ou ao montar qualquer prompt de imagem ou vídeo para conteúdo com persona de IA.
---

# identidade-visual-ia

**O gerador não lembra a geração anterior. O Claude lembra.**

A skill faz o Claude guardar a identidade de uma persona (ou marca) num arquivo, a **ficha de identidade**, e transformar cada pedido num **pacote de geração** que funciona em qualquer ferramenta. O pacote diz:
- o que anexar;
- o prompt, com os blocos fixos colados;
- os ajustes da ferramenta;
- o que reprova.

Depois de gerar, o Claude confere o resultado e registra a geração.

Serve para imagem parada e para o clipe animado feito a partir dela. O método é o mesmo em qualquer gerador. O **Gemini** é o único testado de ponta a ponta (31/10 e 01/11/2026). O **ChatGPT** foi testado só em imagem (10/12/2026, 1 folha de personagem); o vídeo da OpenAI (Sora) foi descontinuado. Os demais passam pelo checklist de `referencias/ferramentas.md` antes do primeiro uso.

## Os 6 passos
1. **Ficha.** Abrir a ficha de identidade da persona (`IDENTIDADE.md` no projeto).
   - Se não existir, criar a partir de `modelos/IDENTIDADE.md` e gerar as folhas de referência **antes** de qualquer cena (`referencias/identidade.md`).
2. **Objetivo.** Qual frase do roteiro, ou qual uso, a imagem ilustra? Sem resposta, não gera.
3. **Pacote.** Montar no formato abaixo, com os blocos fixos colados **iguais**.
   - Prompt: `referencias/prompt-imagem.md`.
   - Cena com produto real: `referencias/produto-fiel.md`.
4. **Gerar** na ferramenta (`referencias/ferramentas.md`).
   - Com a extensão do Chrome, o Claude opera o Gemini ou o ChatGPT (só imagem).
   - Sem ela, o dono cola o pacote e devolve o arquivo.
5. **Conferir antes de usar.**
   - Lado a lado com a referência: `scripts/conferir.py`.
   - Bloqueadores: `referencias/produto-fiel.md`.
   - **Bloqueador manda refazer, mesmo com o resto bom.**
6. **Registrar** no `registro.md` do projeto (`modelos/registro.md`).
   - O que funcionou vira bloco fixo.
   - O que falhou vira regra.

**Clipe:** só a partir de uma imagem que passou no passo 5 (`referencias/clipe.md`).

**Antes de postar:** `referencias/plataformas.md` (rótulo de IA e o que cada plataforma proíbe).

## Regras de ouro
- **Anexar, não descrever.**
  - Rosto e cenário vão como imagem de referência, no máximo 3 por geração.
  - Descrever o rosto em texto briga com a referência.
- **Bloco fixo colado igual em todo prompt.** "A mesma mulher de antes" não funciona.
- **O defeito vai no ambiente e na foto, nunca no rosto nem no produto.**
- **Produto fiel ao anúncio:** cor, estampa, formato, material, tamanho e número de peças iguais aos da foto real.
  - Ângulo só com foto real daquele ângulo anexada.
- **Frase positiva:** "exactly 4 placemats". Nunca "não mude o número de peças".
- **Ao refazer, mudar uma coisa por vez.** Senão não dá para saber o que resolveu.
- **Rótulo de IA sempre.** Quanto mais real a imagem, mais obrigatório.

## Formato do pacote de geração
Entregar sempre assim, mesmo quando o próprio Claude vai gerar. O pacote fica salvo em `pacotes/NNN-<cena>.md`, ao lado da ficha, com o mesmo número da linha do registro.

```
PACOTE: <persona> / <cena> / <data>
Objetivo:   <frase do roteiro ou uso>
Ferramenta: <ex.: app Gemini, Create image, modelo Pro> · Proporção: 9:16 (folhas: 16:9) · <outros ajustes>
Anexos, nesta ordem (máx. 3; só os que a cena usa):
  1) <folha de personagem>   (só se a persona aparece)
  2) <foto real do produto, na variação e no ângulo que a cena mostra>
  3) <folha de cenário>      (só se a cena é no lugar fixo)
Prompt (inglês):
  <bloco fixo da persona>     (só se a persona aparece)
  <bloco fixo do produto>
  <cena: uma ação, enquadramento, lente, luz, película, imperfeição do ambiente>
  The product matches the reference exactly. No text, no logos.
Reprova se: <bloqueadores desta cena>
```

Pacote de **clipe**: mesmo cabeçalho, com ação, câmera e estado final no lugar dos blocos (`referencias/clipe.md`).

## Mapa
| arquivo | quando abrir |
|---|---|
| `referencias/identidade.md` | persona nova; ficha; folhas de personagem e de cenário |
| `referencias/prompt-imagem.md` | montar o prompt de qualquer imagem |
| `referencias/produto-fiel.md` | cena com produto real; conferência e bloqueadores |
| `referencias/clipe.md` | animar uma imagem aprovada |
| `referencias/ferramentas.md` | operar o Gemini pelo Chrome; avaliar outro gerador |
| `referencias/plataformas.md` | regras de IA da Shopee e do TikTok; licença comercial |
| `referencias/formatos.md` | catálogo de formatos de cena (unboxing, satellite zoom, antes/depois, telão…), com status de teste e o que não serve |
| `modelos/IDENTIDADE.md` e `modelos/registro.md` | copiar para o projeto |
| `exemplos/caso-completo.md` | exemplo completo de um caso real, com os prompts que funcionaram |
| `scripts/conferir.py` | lado a lado + diferença de cor do produto |
| `FONTE.md` | de onde veio cada regra e como recalibrar |
