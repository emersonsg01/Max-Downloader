"""Gera assets/icon.ico e assets/icon.png — ícone do Tesseract Downloader.

Um tesseract (projeção do hipercubo: quadrado externo, quadrado interno e as
arestas que ligam os cantos) com a seta de download no centro, na paleta
Dusty Blue Suede. O mesmo desenho existe em SVG na interface (ui/index.html).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
S = 1024

# Paleta Dusty Blue Suede
MIST = (238, 242, 246, 255)      # #EEF2F6
FOG = (201, 214, 229, 255)       # #C9D6E5
STOPS = [(0.0, (122, 150, 184)), (0.52, (66, 92, 122)), (1.0, (28, 39, 51))]  # #7A96B8 → #425C7A → #1C2733


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def background() -> Image.Image:
    grad = Image.new("RGB", (S, S))
    px = grad.load()
    for y in range(S):
        for x in range(S):
            t = (x * 0.55 + y * 0.45) / S
            for (t0, c0), (t1, c1) in zip(STOPS, STOPS[1:]):
                if t0 <= t <= t1:
                    px[x, y] = lerp(c0, c1, (t - t0) / (t1 - t0))
                    break
    gloss = Image.new("L", (S, S), 0)
    ImageDraw.Draw(gloss).ellipse((-S * 0.3, -S * 0.75, S * 1.0, S * 0.45), fill=60)
    gloss = gloss.filter(ImageFilter.GaussianBlur(S * 0.08))
    grad = Image.composite(Image.new("RGB", (S, S), (255, 255, 255)), grad, gloss)

    pad = int(S * 0.06)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((pad, pad, S - pad, S - pad), radius=int(S * 0.23), fill=255)
    icon = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    icon.paste(grad, (0, 0), mask)
    return icon


def line(d: ImageDraw.ImageDraw, a, b, w, color) -> None:
    d.line((*a, *b), fill=color, width=w)
    r = w / 2
    for x, y in (a, b):
        d.ellipse((x - r, y - r, x + r, y + r), fill=color)


def glyph(icon: Image.Image) -> None:
    # coordenadas no mesmo grid 24×24 do SVG da interface
    u = S / 24
    P = lambda x, y: (x * u, y * u)  # noqa: E731
    d = ImageDraw.Draw(icon)

    # sombra suave do desenho
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.rounded_rectangle((*P(4.6, 5.0), *P(19.4, 19.8)), radius=2.0 * u, outline=(0, 0, 0, 90), width=int(1.3 * u))
    shadow = shadow.filter(ImageFilter.GaussianBlur(S * 0.02))
    icon.alpha_composite(shadow)

    # arestas entre o cubo externo e o interno (saem da curva de cada canto)
    w_edge = int(0.85 * u)
    for (ox, oy), (ix, iy) in [((5.9, 5.9), (8.6, 8.6)), ((18.1, 5.9), (15.4, 8.6)),
                               ((5.9, 18.1), (8.6, 15.4)), ((18.1, 18.1), (15.4, 15.4))]:
        line(d, P(ox, oy), P(ix, iy), w_edge, FOG)

    # cubo externo e interno
    d.rounded_rectangle((*P(4.6, 4.6), *P(19.4, 19.4)), radius=2.2 * u, outline=MIST, width=int(1.25 * u))
    d.rounded_rectangle((*P(8.4, 8.4), *P(15.6, 15.6)), radius=1.0 * u, outline=FOG, width=int(0.95 * u))

    # seta de download atravessando o cubo interno
    w_arrow = int(1.35 * u)
    line(d, P(12, 6.6), P(12, 13.9), w_arrow, MIST)
    line(d, P(9.6, 11.6), P(12, 14.0), w_arrow, MIST)
    line(d, P(14.4, 11.6), P(12, 14.0), w_arrow, MIST)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    big = background()
    glyph(big)
    big.resize((512, 512), Image.LANCZOS).save(OUT / "icon.png")
    big.save(OUT / "icon.ico", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
    print("ícones gerados em", OUT)


if __name__ == "__main__":
    main()
