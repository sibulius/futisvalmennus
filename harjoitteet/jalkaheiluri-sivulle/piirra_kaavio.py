"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import math
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import BG, PITCH, TEAM, ARROW  # noqa: E402

PUNAINEN, TUMMA = TEAM["A"]
MUSTA = ARROW["run"][0]
S = 1.15                       # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 200, 270, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Nivelet edestä katsottuna: x sivulle (kuvan oikealle), y ylös maasta.
# etu = heilutettava jalka (kuvan oikealla), taka = tukijalka
# kaaret: kaari heilutettavan jalan lonkan ympäri (säde, alkukulma, loppukulma);
# kulma 0 = suoraan alas, + = sivulle ulos, - = ristiin tukijalan eteen
LONKKA = (9, 95)
SEISOVA_KADET = dict(kadet=[[(-17, 142), (-30, 118), (-11, 99)], [(17, 142), (30, 118), (11, 99)]])
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Seiso suorana, paino", "tukijalalla, kädet", "lanteilla."],
         paa=(0, 161), kaula=(0, 144), **SEISOVA_KADET,
         etu=[(9, 95), (9, 51), (9, 7), (16, 2)], taka=[(-9, 95), (-9, 51), (-9, 7), (-16, 2)],
         kaaret=[]),
    dict(nimi="Ristiin eteen",
         ohje=["Vie jalka kevyesti", "tukijalan etupuolelta", "toiselle puolelle."],
         paa=(2, 161), kaula=(1, 144), kadet=[[(-16, 142), (-29, 118), (-10, 99)], [(18, 142), (31, 118), (12, 99)]],
         etu=[(9, 95), (-10, 55), (-28, 15), (-35, 10)], taka=[(-9, 95), (-9, 51), (-9, 7), (-16, 2)],
         kaaret=[(80, 8, -22)]),
    dict(nimi="Heilautus sivulle",
         ohje=["Nosta jalka sivulle", "mahdollisimman korkealle,", "vyötärön korkeudelle."],
         paa=(-9, 159), kaula=(-6, 143), kadet=[[(-23, 140), (-36, 116), (-17, 98)], [(11, 144), (24, 120), (7, 99)]],
         etu=[(9, 95), (51, 84), (93, 73), (99, 79)], taka=[(-9, 95), (-9, 51), (-9, 7), (-16, 2)],
         kaaret=[(70, -24, 68)]),
    dict(nimi="Uudelleen ristiin",
         ohje=["Anna jalan heilahtaa", "takaisin tukijalan eteen", "ja jatka heiluriliikettä."],
         paa=(2, 161), kaula=(1, 144), kadet=[[(-16, 142), (-29, 118), (-10, 99)], [(18, 142), (31, 118), (12, 99)]],
         etu=[(9, 95), (-10, 55), (-28, 15), (-35, 10)], taka=[(-9, 95), (-9, 51), (-9, 7), (-16, 2)],
         kaaret=[(72, 70, -22)]),
]


def svg_teksti(x, y, t, size=12, bold=False, anchor="middle", fill="#fff"):
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}"{b} text-anchor="{anchor}" fill="{fill}" font-family="Arial">{t}</text>'


def viiva(pts, col, w):
    d = " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="M{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def karki(x, y, dx, dy, pit=12, lev=5):
    """Nuolenkärki pisteeseen (x, y) suuntaan (dx, dy); piirretään itse, koska marker-orient kääntyy kaarissa väärin."""
    import math
    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    bx, by = x - ux * pit, y - uy * pit
    return (f'<path d="M{x+ux*2:.1f},{y+uy*2:.1f} L{bx-uy*lev:.1f},{by+ux*lev:.1f} L{bx+uy*lev:.1f},{by-ux*lev:.1f} z" fill="{MUSTA}"/>')


el = []
for i, v in enumerate(VAIHEET):
    px = X0 + i * (PW + GAP)
    maa = Y0 + PH - 22
    cx = px + PW / 2 - 30 * S              # kuvion keskitys paneeliin
    T = lambda p: (cx + p[0] * S, maa - p[1] * S)
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    # numero ja nimi
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    # tukijalka ensin, sitten vartalo ja kädet, heilutettava jalka päällimmäisenä
    el.append(viiva([T(p) for p in v["taka"]], TUMMA, 7))
    el.append(viiva([T((-9, 95)), T((9, 95))], MUSTA, 7))                    # lantio
    el.append(viiva([T(((v["kaula"][0]) * 0.2, 95)), T(v["kaula"])], MUSTA, 7))  # vartalo
    el.append(viiva([T(v["kadet"][0][0]), T(v["kadet"][1][0])], MUSTA, 7))       # hartiat
    for kasi in v["kadet"]:
        el.append(viiva([T(p) for p in kasi], MUSTA, 5))
    el.append(viiva([T(p) for p in v["etu"]], PUNAINEN, 7))
    hx, hy = T(v["paa"])
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    # liikenuolet: kaari lantion ympäri
    for (r, a1, a2) in v["kaaret"]:
        lx, ly = LONKKA
        P = lambda a: T((lx + r * math.sin(math.radians(a)), ly - r * math.cos(math.radians(a))))
        (x1, y1), (x2, y2) = P(a1), P(a2)
        rp = r * S
        sweep = 0 if a2 > a1 else 1
        el.append(f'<path d="M{x1:.1f},{y1:.1f} A{rp:.1f},{rp:.1f} 0 0 {sweep} {x2:.1f},{y2:.1f}" fill="none" '
                  f'stroke="{MUSTA}" stroke-width="2.5"/>')
        d = 1 if a2 > a1 else -1
        b = math.radians(a2)
        el.append(karki(x2, y2, d * math.cos(b), -d * math.sin(b)))
    # ohje paneelin alle
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + 4 * PW + 3 * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "heilutettava jalka"), (TUMMA, "tukijalka")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Jalkaheiluri sivulle", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
