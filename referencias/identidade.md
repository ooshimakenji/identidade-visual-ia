# Ficha de identidade e folhas de referência

## O que é a ficha de identidade
É o arquivo `IDENTIDADE.md` do projeto, ao lado das imagens da persona (por exemplo, `persona/IDENTIDADE.md`). Ela guarda tudo o que precisa sair igual em toda geração:
- quem é a persona, em poucas linhas;
- as **imagens de referência**: o que são e quando anexar cada uma;
- os **blocos fixos de texto**, em inglês, colados iguais em todo prompt;
- as roupas já aprovadas, cada uma com o seu bloco;
- a câmera padrão (lente, luz, película) e a proporção;
- as ferramentas e os links das conversas, para retomar;
- onde a persona aparece. Ela vive numa conta só (ver `plataformas.md`).

**Atualizar só com geração aprovada.** Uma imagem que passou nas portas pode virar referência nova (roupa nova, por exemplo). Uma que passou "quase" não vira.

Modelo em branco: `../modelos/IDENTIDADE.md`. Exemplo preenchido: `../exemplos/caso-completo.md`.

## Por que folha de referência, e não descrição
- O modelo não lembra a geração anterior.
- O rosto descrito em texto deriva a cada geração.
- O que segura a identidade é a **mesma imagem anexada** toda vez.
- Uma folha com 20 poses aleatórias em fundo branco também deriva: o modelo não sabe qual pose é a "verdadeira". Daí o formato fixo abaixo (método do Sergey Kotov; ver `../FONTE.md`).

## Folha de personagem (character sheet)
- **3 painéis lado a lado:** rosto de perto; corpo inteiro de frente; corpo inteiro de costas.
- **Fundo cinza neutro.** "O branco mata a luz": achata o volume e a pele.
- **A mesma roupa nos 3 painéis**, simples e sem estampa (ex.: camiseta branca, jeans claro, tênis branco). A roupa da cena entra depois, no prompt.
- Formato 16:9, luz de estúdio suave e igual nos 3.
- **Gerar a partir da imagem-base aprovada**, anexada. Nunca a partir de texto solto.

Prompt modelo (o texto exato de 31/10 não foi guardado; este é o formato que gerou a folha do caso real, em `../exemplos/caso-completo.md`):
```
Character reference sheet of the woman in the attached photo. Three panels side by side on a plain
neutral gray background: 1) close-up of her face, 2) full body from the front, 3) full body from the back.
Same person, same face, same hair in all three panels. Same outfit in all three: <roupa simples>.
Soft even studio light, photorealistic, natural skin texture. 16:9. No text, no labels.
```

**Conferir antes de adotar:**
- `scripts/conferir.py <imagem-base> <folha>` gera o lado a lado. Sem caixa ele não mede cor, e aqui não precisa: só olhar.
- O rosto do painel 1 tem que bater com o da imagem-base: formato do rosto, olhos, sobrancelhas, nariz, boca, linha do cabelo, tom de pele.
- Se não bater, gerar de novo. Uma folha errada contamina todas as cenas.

## Folha de cenário (location sheet)
- O lugar fixo da persona em **4 ângulos, sem pessoas**, com a **mesma luz** nos 4. Formato 16:9, como a folha de personagem: **as folhas são a exceção ao 9:16**.
- Exemplo (caso real): vista da porta; cama meio desfeita com o cabo do carregador; janela com cortina e planta; canto da escrivaninha com espaço vazio.
- **Deixar um canto vazio** onde um produto possa entrar depois.
- As imperfeições do nível da persona já entram aqui. Assim ficam iguais em toda cena.
- Cena no lugar da persona: anexar a folha de cenário em vez de descrever o lugar.

Prompt modelo (**não testado com este texto**; o do caso real não foi guardado). Se a imagem-base mostra o cômodo, anexá-la e pedir "the same room as the attached photo, without the person". Também não testado: registrar o resultado.
```
Location reference sheet: 4 panels in a 2x2 grid of the same <lugar>, same soft <luz> in all panels, no people:
1) view from the doorway; 2) <canto com a imperfeição do nível>; 3) <janela ou fonte de luz>; 4) <superfície com um
espaço vazio onde um produto possa ser colocado>. Photorealistic, smartphone photo look. 16:9. No text, no logos.
```

## Cena fora do lugar fixo
- O lugar vai **por texto**, no bloco da cena. Se a cena se repetir, vale gerar uma folha de cenário nova.
- **A foto do anúncio é referência do PRODUTO, não do cenário.** Escrever "use image 2 only as the product reference". Sem isso, o sofá, a parede e a decoração da foto do vendedor vazam para a cena.

## Roupa nova
- **A roupa de cena entra por texto** no bloco da persona. A folha guarda a roupa neutra.
- **Roupa que vai se repetir:** depois da 1ª geração aprovada com ela, a imagem vira a referência dessa roupa ("Roupas aprovadas" na ficha).
- **Roupa que é o produto** (persona vestindo o que se vende): a referência é a foto do anúncio, e valem as regras de `produto-fiel.md`.

## Persona nova, do zero
1. **Definir em poucas linhas:**
   - papel e tom;
   - idade aproximada;
   - estilo de roupa;
   - lugar fixo;
   - nível de imperfeição do ambiente: mínimo (aspiracional), médio (casa real) ou alto (aconchego).
2. **Conferir as proibições antes de gerar** (`plataformas.md`): nada de pessoa real, figura pública ou sósia; nada de menor de 18 anos.
   - **Nome:** buscar o nome exato no TikTok, no Instagram, no Shopee Video e na web, e anotar o resultado na ficha.
   - Em 31/10, todo "<nome> + palavra do nicho" testado já existia (4 de 4). Por isso o nome da persona não leva a palavra do nicho.
3. **Gerar a imagem-base** com o prompt de realismo (`prompt-imagem.md`): 1 pacote por geração, cada uma registrada. O dono escolhe.
   - Em 31/10, as "3 prévias" foram **uma para cada persona candidata** (A, B e C), e o dono escolheu a B.
   - Para uma persona só, gerar de novo (mudando uma coisa por vez) até o dono aprovar uma.
4. **Gerar a folha de personagem** a partir da base e conferir o rosto.
5. **Gerar a folha de cenário.**
6. **Preencher a ficha:** blocos fixos, roupas, câmera e links das conversas.
7. **Só agora começar as cenas.**

## Uma persona, uma conta
A diretriz brasileira do Shopee Video proíbe "o mesmo personagem de IA (anfitrião de IA) em várias contas". Uma conta nova exige uma persona nova, com ficha própria.
