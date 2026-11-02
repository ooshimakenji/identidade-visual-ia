"""Confere uma imagem gerada por IA contra a referência real: lado a lado (para o Claude olhar) + cor do produto.

Uso:
  uv run -q --with opencv-python-headless --with numpy python -I conferir.py REAL GERADA \
      [--caixa-real x,y,w,h --caixa-gerada x,y,w,h | --mesma-cena] [--outra-real REAL2 [--caixa-outra x,y,w,h]] [--saida ARQ]
  uv run -q --with opencv-python-headless --with numpy python -I conferir.py --autoteste

- Sempre grava o lado a lado (real à esquerda, gerada à direita, caixas em amarelo): `<GERADA>-conferir.jpg`.
  Rosto, estampa, forma e número de peças se conferem NO OLHO nesse arquivo; nenhum número substitui isso.
- Cor só com caixa em volta do produto nas duas imagens: sem caixa, a média mediria o cenário inteiro. Sem caixa, só
  com --mesma-cena (as duas imagens mostram o mesmo enquadramento, ex.: foto real x foto com filtro).
- Matiz pelo ângulo atan2(b*, a*) da MÉDIA em Lab. Média de matiz HSV não serve: o vermelho fica na emenda 0/180 do
  HSV, e a média de dois vermelhos (2 e 178) dá 90, que é ciano. O autoteste prova isso.
- Luz (ΔL) muda com a iluminação da cena e não é defeito por si: só avisa acima do limite, e a régua --outra-real (2ª
  foto real do mesmo produto) abre o limite na medida da variação que o próprio vendedor já tem.
- Sai com código 1 quando avisa, para entrar em script.
ponytail: limiares de 1 caso medido (camisola, 01/11). Recalibrar a cada caso e anotar em FONTE.md. Semelhança de rosto
fica no olho; medir por embedding exigiria baixar modelo, só se a deriva de rosto virar problema.
"""
import argparse
import math
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

LIM_MATIZ = 8.0   # graus; provisório (FONTE.md)
COR_MAX = 6.0     # a*/b* (0–255) para produto neutro: herdado do medidor de fidelidade do projeto de origem
LUZ_MIN = 12.0    # L (0–255): a camisola noturna deu −11,9 e foi aprovada no olho
CROMA_MIN = 8.0   # abaixo disso (branco, cinza, preto) a matiz não tem sentido: compara a*/b*


def ler(p):
    img = cv2.imdecode(np.fromfile(str(p), dtype=np.uint8), cv2.IMREAD_COLOR)  # imread falha com acento no caminho (Windows)
    if img is None:
        sys.exit(f"não abriu a imagem: {p}")
    return img


def caixa(txt, img):
    x, y, w, h = map(int, txt.split(","))
    H, W = img.shape[:2]
    if w <= 0 or h <= 0 or x < 0 or y < 0 or x + w > W or y + h > H:
        sys.exit(f"caixa {txt} fora da imagem {W}x{H}")
    return x, y, w, h


def recorte(img, cx):
    if not cx:
        return img
    x, y, w, h = cx
    return img[y:y + h, x:x + w]


def media_lab(img):
    L, a, b = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float64).mean(axis=0)
    return L, a - 128, b - 128


def diferenca(real, gerada):
    """ΔL, Δa, Δb (escala 0–255 do OpenCV), Δcroma e Δmatiz em graus (None se o produto for neutro)."""
    L1, a1, b1 = media_lab(real)
    L2, a2, b2 = media_lab(gerada)
    c1, c2 = math.hypot(a1, b1), math.hypot(a2, b2)
    dm = None
    if min(c1, c2) > CROMA_MIN:
        dm = (math.degrees(math.atan2(b2, a2)) - math.degrees(math.atan2(b1, a1)) + 180) % 360 - 180
    return {"dL": L2 - L1, "da": a2 - a1, "db": b2 - b1, "dcroma": c2 - c1, "dmatiz": dm}


def regua_suspeita(regua):
    """Régua grande demais quase sempre é caixa errada (sombra, outra parte do produto), e ela abriria o limite em
    silêncio. No teste real de 02/11, a caixa da 2ª foto caiu na sombra e deu ΔL −48: com a régua, o limite de luz
    iria a 72. Régua suspeita é ignorada, e o script diz por quê."""
    return abs(regua["dL"]) > 2 * LUZ_MIN or (regua["dmatiz"] is not None and abs(regua["dmatiz"]) > LIM_MATIZ)


def veredito(d, regua=None):
    """Lista de avisos (vazia = dentro do limite). A régua (2 fotos reais) só abre o limite, nunca fecha."""
    if regua and regua_suspeita(regua):
        regua = None
    lim_m = max(LIM_MATIZ, 1.5 * abs(regua["dmatiz"])) if regua and regua["dmatiz"] is not None else LIM_MATIZ
    lim_c = max(COR_MAX, 1.5 * max(abs(regua["da"]), abs(regua["db"]))) if regua else COR_MAX
    lim_l = max(LUZ_MIN, 1.5 * abs(regua["dL"])) if regua else LUZ_MIN
    av = []
    if d["dmatiz"] is not None and abs(d["dmatiz"]) > lim_m:
        av.append(f"COR: a matiz mudou {d['dmatiz']:+.1f}° (limite {lim_m:.1f}°)")
    if d["dmatiz"] is None and max(abs(d["da"]), abs(d["db"])) > lim_c:
        av.append(f"COR: produto neutro ganhou cor (Δa {d['da']:+.1f}, Δb {d['db']:+.1f}; limite {lim_c:.1f})")
    if abs(d["dL"]) > lim_l:
        av.append(f"LUZ: ΔL {d['dL']:+.1f} (limite {lim_l:.1f}). Pode ser a luz da cena: olhar no lado a lado")
    return av


def fmt(d):
    m = "—" if d["dmatiz"] is None else f"{d['dmatiz']:+.1f}°"
    return f"ΔL {d['dL']:+.1f} | Δmatiz {m} | Δcroma {d['dcroma']:+.1f} | Δa {d['da']:+.1f} Δb {d['db']:+.1f}"


def lado_a_lado(imgs, caixas, saida, altura=900):
    partes = []
    for img, cx in zip(imgs, caixas):
        img = img.copy()
        if cx:
            x, y, w, h = cx
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 255), max(2, img.shape[0] // 300))
        s = altura / img.shape[0]
        partes += [cv2.resize(img, (round(img.shape[1] * s), altura), interpolation=cv2.INTER_AREA),
                   np.full((altura, 12, 3), 255, np.uint8)]
    out = np.hstack(partes[:-1])
    ok, buf = cv2.imencode(".jpg", out, [cv2.IMWRITE_JPEG_QUALITY, 90])
    if not ok:
        sys.exit("não gravou o lado a lado")
    buf.tofile(str(saida))
    return out.shape


def main(argv=None):
    ap = argparse.ArgumentParser(description="lado a lado + cor do produto: imagem gerada x referência real")
    ap.add_argument("real", nargs="?")
    ap.add_argument("gerada", nargs="?")
    ap.add_argument("--caixa-real")
    ap.add_argument("--caixa-gerada")
    ap.add_argument("--mesma-cena", action="store_true")
    ap.add_argument("--outra-real")
    ap.add_argument("--caixa-outra")
    ap.add_argument("--saida")
    ap.add_argument("--autoteste", action="store_true")
    a = ap.parse_args(argv)
    if a.autoteste:
        return autoteste()
    if not (a.real and a.gerada):
        ap.error("passe REAL e GERADA (ou --autoteste)")
    if bool(a.caixa_real) != bool(a.caixa_gerada):
        ap.error("passe as duas caixas (--caixa-real e --caixa-gerada) ou nenhuma")
    real, ger = ler(a.real), ler(a.gerada)
    cr = caixa(a.caixa_real, real) if a.caixa_real else None
    cg = caixa(a.caixa_gerada, ger) if a.caixa_gerada else None
    saida = Path(a.saida) if a.saida else Path(a.gerada).with_name(Path(a.gerada).stem + "-conferir.jpg")
    lado_a_lado([real, ger], [cr, cg], saida)
    print(f"lado a lado (esquerda = real, direita = gerada): {saida}")
    if not cr and not a.mesma_cena:
        print("cor NÃO medida: sem caixa, a média seria do cenário inteiro. Passe --caixa-real e --caixa-gerada "
              "em volta do produto (ou --mesma-cena se as duas mostram o mesmo enquadramento).")
        return 0
    regua = None
    if a.outra_real:
        o = ler(a.outra_real)
        regua = diferenca(recorte(real, cr), recorte(o, caixa(a.caixa_outra, o) if a.caixa_outra else None))
        print("régua (real x outra real): " + fmt(regua))
        if regua_suspeita(regua):
            print(f"RÉGUA IGNORADA: grande demais (|ΔL| > {2 * LUZ_MIN:.0f} ou |Δmatiz| > {LIM_MATIZ:.0f}°). Quase sempre "
                  "é caixa em sombra ou em outra parte do produto: refaça a --caixa-outra. Valem os limites-base.")
    d = diferenca(recorte(real, cr), recorte(ger, cg))
    print("gerada x real:             " + fmt(d))
    av = veredito(d, regua)
    print("\n".join(f"ATENÇÃO {x}" for x in av) or
          "cor dentro do limite. O olho ainda confere estampa, forma e peças no lado a lado.")
    return 1 if av else 0


def autoteste():
    def hsv(h, s=200, v=200, n=40):
        img = np.zeros((n, n, 3), np.uint8)
        img[:] = (h, s, v)
        return cv2.cvtColor(img, cv2.COLOR_HSV2BGR)

    vermelho = np.vstack([hsv(0), hsv(0)])
    emenda = np.vstack([hsv(2), hsv(178)])  # dois vermelhos dos dois lados da emenda 0/180 do HSV
    d = diferenca(vermelho, emenda)
    assert d["dmatiz"] is not None and abs(d["dmatiz"]) < 6, d     # média de matiz HSV daria 90° (ciano) e falharia aqui
    assert not veredito(d), veredito(d)
    assert abs(diferenca(vermelho, vermelho)["dL"]) < 1e-9
    escuro = (vermelho * 0.85).astype(np.uint8)                     # só a luz da cena caiu: não é mudança de cor
    av = veredito(diferenca(vermelho, escuro))
    assert not any(x.startswith("COR") for x in av), av
    assert any(x.startswith("COR") for x in veredito(diferenca(vermelho, np.vstack([hsv(60), hsv(60)])))), "verde passou"
    d = diferenca(vermelho, (vermelho * 0.85).astype(np.uint8))      # ΔL ≈ −18: passa do limite-base de 12
    assert any(x.startswith("LUZ") for x in veredito(d)), d
    regua = diferenca(vermelho, (vermelho * 0.87).astype(np.uint8))  # as 2 fotos reais já variam ~−16 de luz
    assert not regua_suspeita(regua) and not any(x.startswith("LUZ") for x in veredito(d, regua)), (d, regua)
    sombra = diferenca(vermelho, (vermelho * 0.6).astype(np.uint8))   # caixa da 2ª foto na sombra (02/11: ΔL −48)
    assert regua_suspeita(sombra) and any(x.startswith("LUZ") for x in veredito(d, sombra)), sombra
    cinza = np.full((40, 40, 3), 128, np.uint8)
    azulado = cinza.copy()
    azulado[:, :, 0] = 160                                           # BGR: cinza puxado para o azul
    d = diferenca(cinza, azulado)
    assert d["dmatiz"] is None and any(x.startswith("COR") for x in veredito(d)), d
    with tempfile.TemporaryDirectory() as t:
        a, b = Path(t) / "réal.jpg", Path(t) / "gerada.jpg"           # acento no caminho, como no Windows do dono
        cv2.imencode(".jpg", np.vstack([vermelho] * 5))[1].tofile(str(a))
        cv2.imencode(".jpg", np.vstack([emenda] * 5))[1].tofile(str(b))
        assert main([str(a), str(b)]) == 0                            # sem caixa: só o lado a lado, cor não medida
        assert (Path(t) / "gerada-conferir.jpg").exists()
        assert main([str(a), str(b), "--caixa-real", "0,0,40,40", "--caixa-gerada", "0,0,40,40"]) == 0
        assert lado_a_lado([ler(a), ler(b)], [None, (0, 0, 10, 10)], Path(t) / "x.jpg", altura=100)[0] == 100
    print("autoteste ok")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
