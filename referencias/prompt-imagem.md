# Prompt de imagem

## Ordem dos blocos
1. **Persona:** bloco fixo da bíblia, colado igual.
2. **Produto,** se houver: bloco fixo do produto, colado igual (ver abaixo).
3. **Cena:** uma ação, o lugar e o enquadramento.
4. **Câmera:** lente, luz e película.
5. **Realismo:** pele, imperfeição do ambiente, ruído de celular.
6. **Fecho:** o que tem que bater com a referência + "No text, no logos."

**Idioma:**
- os prompts de cena testados estão em **inglês**;
- o de realismo da persona foi testado em português e funcionou (31/10);
- na dúvida, inglês.

## A persona entra ou não?
- **Só se o objetivo pedir.**
- **Cena só de produto:** sem o anexo da folha de personagem e sem o bloco da persona.
- **Persona com o produto** (vestindo ou segurando): **no TikTok não entra** (`plataformas.md`).
- **Plataforma não informada:** perguntar ao dono. Sem resposta, seguir a mais restrita: produto só pela foto real ou em cena sem a persona.

## Bloco da persona: pouco rosto, sempre a roupa
Com a folha de personagem anexada, o texto descreve **pouco** o rosto: texto sobre o rosto briga com a referência. A roupa, ao contrário, entra **sempre e exata**, porque é ela que muda entre as cenas.
```
Woman from the reference images, <idade aproximada, ex.: late 20s>, <cabelo: cor, comprimento, textura>. Wearing <roupa exata da cena>. No accessories.
```
- **"Pouco rosto"** = idade aproximada + cabelo (cor, comprimento, textura), e mais nada.
- Nada de olhos, nariz, boca, formato do rosto ou "bonita".
- O resto vem da folha.

## Bloco do produto: forma → material → escala → estado → quantidade
```
Exactly 4 round scalloped fabric placemats and 1 matching table runner, <estampa> in <cores>,
flat on the table, new and clean.
```
- **Quantidade dita de forma positiva e exata:** "exactly 4… and 1…".
- **Frase negativa sobre objeto é fraca** e muitas vezes invoca o objeto. "Não mude o número de peças" falhou.
- Escala com referência humana ou de mesa ("on a dining table", "in her hands").
- Estado: novo, limpo, dobrado, pendurado.
- Detalhes de fidelidade e quantidade: `produto-fiel.md`.

## Câmera: dirigir o plano
- **Lente:** selfie de celular ≈ 26 mm; retrato, 50 mm. São os 2 valores usados. Para outros planos não há medida: escolher, registrar e, se funcionar, gravar na "câmera padrão" da bíblia.
- **Luz:** luz do dia pela janela; abajur amarelo à noite.
- **Película:** "smartphone photo, natural HDR" (celular) ou "Kodak Portra 400" (mais cinema).
- **Enquadramento:** dizer o plano (close, meio corpo, corpo inteiro) e onde está a câmera.
  - Prompt pedindo "closer framing" foi ignorado 1 vez em 01/11. Se o enquadramento não vier, recortar depois.

## Realismo de foto de celular
Modelo testado em 31/10 (Gemini, modelo Pro). As 3 prévias saíram com pele real e cara de foto de celular:
```
Foto tirada com iPhone, vertical 9:16, totalmente fotorrealista, sem cara de IA: {visual da persona}.
{imperfeições do ambiente}. Ela olha para a câmera do celular na altura dos olhos, {expressão}.
Pele real com poros e pequenas imperfeições, sem retoque, sem filtro, {luz do ambiente},
leve ruído de câmera de celular. Sem texto.
```

**Regras do realismo:**
- **O defeito vai no ambiente e na foto, nunca no rosto.** O rosto é sempre o da referência.
  - Textura natural da pele (poros, as "pequenas imperfeições" do prompt, linhas de expressão compatíveis com a idade) **não é defeito**: é o que tira a cara de IA.
  - Defeito é mancha, acne, cicatriz, machucado, olheira forçada ou sujeira. Isso não entra.
- **Defeito nunca vai no produto.**
- **Nada de mofo, umidade ou sujeira:** passa a ideia de descuido e contradiz uma persona aspiracional ("casa bonita").
- **O nível de imperfeição é da persona**, definido na bíblia:
  - mínimo: cabo do carregador na cama, cama meio desfeita, selfie levemente torta;
  - médio: tomada e interruptor aparentes, almofada amassada, controle no sofá;
  - alto: ímãs na geladeira, louça, pano de prato pendurado.
- **Quanto mais real a imagem, mais obrigatório o rótulo de IA** (`plataformas.md`).

## Referências anexadas
- **No máximo 3 por geração.** As extras são ignoradas sem aviso (lição de campo do Veo; ver `../FONTE.md`).
- Anexar só as que a cena usa, nesta ordem: folha da persona → foto real do produto (no ângulo mostrado) → folha de cenário.
- **Duas referências numa imagem funcionaram** (31/10 e 01/11): a persona + a foto do anúncio deram a persona vestindo o produto, fiel à estampa.
- **A foto do anúncio tem modelo humano?** Escrever: "do not use the face of the model in image 2".
- **Foto com logo ou © de terceiro não serve de referência.** E nunca se apaga o aviso (ver `plataformas.md`).

## Proporção
- **Cena:** 9:16. **Folhas de referência:** 16:9 (são a exceção).
- **Imagem no Gemini:** "vertical 9:16" no prompt bastou em 31/10 (saída 1536×2752). O Create image também tem seletor "Aspect ratio" (conferido em 02/11): usar os dois.
- **Vídeo no Gemini:** o prompt **não** basta. Saiu 1280×720 até trocar o seletor para Portrait (`ferramentas.md`).
- **Em outro gerador:** pedir no prompt e, se houver seletor, nele também.

## Sem texto, marca ou logo
- Descrever objetos de forma genérica ("a smartphone", não a marca).
- Terminar com "No text, no logos."
- **Produto com letras impressas** (capa de almofada com uma frase impressa, por exemplo): o fecho vira "No added text or logos; the product keeps its own printed lettering". Em 02/11, as letras das 4 capas saíram certas com esse fecho.
- **A decoração da foto do vendedor vaza para a cena,** mesmo com "use image 2 only as the product reference". Em 02/11, um quadro com "FELIZ NATAL" na foto do anúncio virou uma placa grande "Feliz Natal" na parede: texto desenhado, bloqueador.
  - **O que resolveu:** edição na mesma conversa, pedindo a parede lisa em frase positiva (`ferramentas.md`, "Corrigir um defeito").
  - **Para evitar:** descrever as paredes no prompt ("plain bare walls"). Ainda não testado na 1ª geração.
- Texto, legenda ou marca d'água desenhados na imagem são bloqueadores (`produto-fiel.md`).

## Ao refazer
- **Mudar uma coisa por vez** e anotar no registro o que mudou.
- Quantidade que não sai em 2 tentativas → recortar (`produto-fiel.md`), não insistir.
