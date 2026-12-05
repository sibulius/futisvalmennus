"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import math
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import BG, PITCH, TEAM, ARROW  # noqa: E402

PUNAINEN, TUMMA = TEAM["A"]
MUSTA = ARROW["run"][0]
S = 0.85                       # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 250, 230, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Etukuva, pelaaja kasvot katsojaan päin: x vaakasuunta, y ylös maasta.
# Asennot tukijalka vasemmalla (s = -1); s = +1 peilaa.
ALASTULO = dict(lantio=(-2, 78), tuki=[(-11, 78), (-20, 42), (-10, 2)], vapaa=[(7, 78), (16, 46), (0, 22)],
                olat=((-28, 136), (12, 140)), paa=(-10, 157),
                kadet=([(-28, 136), (-54, 104)], [(12, 140), (40, 104)]))
ILMA = dict(lantio=(0, 104), tuki=[(9, 104), (20, 66), (26, 30)], vapaa=[(-9, 104), (-18, 68), (-30, 40)],
            olat=((-20, 164), (20, 164)), paa=(0, 182),
            kadet=([(-20, 164), (-44, 136)], [(20, 164), (46, 184)]))
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Seiso yhdellä jalalla polvi", "hieman koukussa, toinen", "jalka irti maasta."],
         asento=ALASTULO, s=-1, x=-60, nuoli=None),
    dict(nimi="Loikka sivulle",
         ohje=["Ponnista tukijalalla", "ja loikkaa kylki edellä", "sivulle."],
         asento=ILMA, s=-1, x=0, nuoli=(-75, 75)),
    dict(nimi="Alastulo",
         ohje=["Laskeudu toiselle jalalle", "hallitusti, polvi koukussa.", "Pidä tasapaino 2 s."],
         asento=ALASTULO, s=1, x=60, nuoli=None),
    dict(nimi="Loikka takaisin",
         ohje=["Rentouta hetki ja loikkaa", "takaisin toisen kyljen", "suuntaan. Alastulo 2 s pidolla."],
         asento=ILMA, s=1, x=0, nuoli=(75, -75)),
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
    cx = px + PW / 2
    s, ox = v["s"], v["x"]
    M = lambda p: (ox + (p[0] if s == -1 else -p[0]), p[1])
    T = lambda p: (cx + M(p)[0] * S, maa - M(p)[1] * S)
    a = v["asento"]
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    for xm in (-60, 60):   # alastulopaikat
        mx = cx + xm * S
        el.append(f'<line x1="{mx-8}" y1="{maa+6}" x2="{mx+8}" y2="{maa+6}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="3,3"/>')
    el.append(viiva([T(p) for p in a["vapaa"]], TUMMA, 7))
    el.append(viiva([T(p) for p in a["tuki"]], PUNAINEN, 7))
    lv, lo = a["tuki"][0], a["vapaa"][0]
    el.append(viiva([T(lv), T(lo)], MUSTA, 7))
    ol = a["olat"]; okesk = ((ol[0][0] + ol[1][0]) / 2, ol[0][1])
    el.append(viiva([T(a["lantio"]), T(okesk)], MUSTA, 7))
    el.append(viiva([T(ol[0]), T(ol[1])], MUSTA, 7))
    for k in a["kadet"]:
        el.append(viiva([T(p) for p in k], MUSTA, 5))
    hx, hy = T(a["paa"])
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["nuoli"]:
        x1, x2 = cx + v["nuoli"][0] * S, cx + v["nuoli"][1] * S
        yb = maa - 6 * S; yc = maa - 30 * S
        el.append(f'<path d="M{x1:.1f},{yb:.1f} Q{(x1+x2)/2:.1f},{yc:.1f} {x2:.1f},{yb:.1f}" fill="none" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, yb, x2 - (x1 + x2) / 2, yb - yc))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "tukijalka (alastulo)"), (TUMMA, "vapaa jalka")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "alastulopaikka", 12, anchor="start")); lx += 40 + 14 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Loikka sivulle", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
