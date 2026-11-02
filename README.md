# identidade-visual-ia

Skill do [Claude Code](https://claude.com/claude-code) para gerar imagens e clipes de IA com a **mesma identidade visual** (mesmo rosto, roupa, cenário e estilo) e o **produto fiel ao anúncio**, em qualquer gerador.

> O gerador não lembra a geração anterior. O Claude lembra.

O Claude guarda a identidade da persona num arquivo, a *ficha de identidade*. Para cada cena, monta um **pacote de geração**: o que anexar, o prompt com os blocos fixos, os ajustes da ferramenta e o que reprova. Depois confere o resultado lado a lado com a referência e registra a geração.

- **Testado de ponta a ponta no Gemini** (Create image e Veo), de 31/10 a 02/11/2026. Outro gerador passa por um checklist antes do 1º uso (`referencias/ferramentas.md`).
- **Feita para vídeo de produto com persona de IA** (afiliados). Regras de fidelidade da Shopee e do TikTok, rótulo de IA e licença comercial estão em `referencias/plataformas.md`. Regra de plataforma muda: reconfira a fonte antes de confiar.
- Em português.

## Instalar

```
git clone https://github.com/ooshimakenji/identidade-visual-ia.git ~/.claude/skills/identidade-visual-ia
```

No Windows, a pasta é `%USERPROFILE%\.claude\skills\identidade-visual-ia`. Para um projeto só, clone em `.claude/skills/` dentro dele.

O conferidor de cor usa Python com OpenCV, rodado pelo [uv](https://docs.astral.sh/uv/):

```
uv run -q --with opencv-python-headless --with numpy python -I scripts/conferir.py --autoteste
```

## Por onde começar

- `SKILL.md`: os 6 passos e o mapa dos arquivos.
- `exemplos/caso-completo.md`: um caso real, com os prompts que funcionaram e os números.

## Licença e créditos

Texto e código sob **CC BY 4.0** ([LICENSE](LICENSE)): pode usar, adaptar e redistribuir, inclusive comercialmente, dando crédito ("identidade-visual-ia, de ooshimakenji, CC BY 4.0", com o link deste repositório).

A skill reescreve, sem copiar texto, ideias de [`raphaelbgr/ai-video-prompting`](https://github.com/raphaelbgr/ai-video-prompting) (MIT) e [`wuwangzhang1216/DirectorSKILL`](https://github.com/wuwangzhang1216/DirectorSKILL) (MIT), e o método de folhas de referência de Sergey Kotov. Detalhes em `FONTE.md`.
