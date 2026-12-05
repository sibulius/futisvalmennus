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
PW, PH, GAP = 260, 240, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva, katse oikealle: x eteen, y ylös maasta. Jalat yhdessä (tasajalka).
KYYKKY_TAAKSE = dict(jalka=[(-4, 3), (16, 45), (-6, 78)], jalkatera=[(-4, 3), (-8, 0), (10, 0)],
                     olka=(14, 136), paa=(24, 152), kasi=[(14, 136), (0, 108), (-22, 100)])
ILMA = dict(jalka=[(6, 58), (20, 86), (0, 112)], jalkatera=[(6, 58), (2, 56), (18, 54)],
            olka=(18, 170), paa=(28, 186), kasi=[(18, 170), (40, 166), (62, 164)])
KYYKKY_ETEEN = dict(KYYKKY_TAAKSE, kasi=[(14, 136), (36, 128), (58, 124)])
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Jalat lantion levyisesti,", "polvet koukussa, kädet", "heilautetaan taakse."],
         asento=KYYKKY_TAAKSE, x=-70, nuoli=None),
    dict(nimi="Loikka",
         ohje=["Ponnista tasajalkaa ja", "heilauta kädet eteen.", "Loikkaa eteenpäin."],
         asento=ILMA, x=-5, nuoli=(-70, 62)),
    dict(nimi="Alastulo pidolla",
         ohje=["Laskeudu tasajalkaa pehmeästi", "polvet koukussa. Pidä asento", "hallitusti 2 s."],
         asento=KYYKKY_ETEEN, x=62, nuoli=None),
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
    ox = v["x"]
    T = lambda p: (cx + (ox + p[0]) * S, maa - p[1] * S)
    a = v["asento"]
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    for xm in (-70, 62):   # lähtö- ja alastulopaikka
        mx = cx + xm * S
        el.append(f'<line x1="{mx-10}" y1="{maa+6}" x2="{mx+10}" y2="{maa+6}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="3,3"/>')
    el.append(viiva([T(p) for p in a["jalkatera"]], TUMMA, 6))
    el.append(viiva([T(p) for p in a["jalka"]], PUNAINEN, 7))
    el.append(viiva([T(a["jalka"][-1]), T(a["olka"])], MUSTA, 7))
    el.append(viiva([T(p) for p in a["kasi"]], MUSTA, 5))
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
for col, txt in [(PUNAINEN, "jalat (työskentelevät)"), (TUMMA, "jalkaterät")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "lähtö / alastulo", 12, anchor="start")); lx += 40 + 14 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Loikka eteen", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
