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

# Sivukuva, katse oikealle: x eteen, y ylös maasta.
# tuki = ponnistus- ja alastulojalka (punainen), vapaa = taakse viety ja ylös tuotava jalka (tumma).
SEISOO = dict(tuki=[(0, 90), (1, 46), (0, 3), (12, 0)], vapaa=[(-3, 90), (-3, 46), (-3, 3), (9, 0)],
              olka=(0, 150), paa=(3, 167), kadet=[[(0, 150), (6, 92)], [(0, 150), (-4, 92)]])
LATAUS = dict(tuki=[(0, 82), (12, 44), (0, 3), (12, 0)], vapaa=[(0, 82), (-16, 48), (-40, 32), (-46, 27)],
              olka=(32, 132), paa=(41, 147), kadet=[[(32, 132), (50, 102)], [(32, 132), (10, 104)]])
ILMA = dict(tuki=[(0, 112), (-6, 72), (-16, 38), (-8, 33)], vapaa=[(0, 112), (32, 116), (30, 78), (40, 75)],
            olka=(8, 170), paa=(12, 186), kadet=[[(8, 170), (-14, 140)], [(8, 170), (34, 158)]])
ALASTULO = dict(tuki=[(-4, 80), (12, 44), (0, 3), (12, 0)], vapaa=[(-4, 80), (28, 86), (26, 50), (36, 47)],
                olka=(12, 138), paa=(18, 154), kadet=[[(12, 138), (34, 116)], [(12, 138), (-8, 114)]])
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Seiso suorana jalat", "lantion levyisesti."],
         asento=SEISOO, x=-62, nuoli=None),
    dict(nimi="Loikan lataaminen",
         ohje=["Siirrä paino tukijalalle, vie", "toinen jalka koukussa taakse", "ja kallistu eteen."],
         asento=LATAUS, x=-62, nuoli=None),
    dict(nimi="Loikka",
         ohje=["Tuo takajalka nopeasti", "ylös eteen ja loikkaa", "samalla tukijalalla eteen."],
         asento=ILMA, x=-2, nuoli=(-62, 58)),
    dict(nimi="Alastulo pidolla",
         ohje=["Laskeudu tukijalalle", "polvi joustaen. Pidä toinen", "jalka ylhäällä 2 s."],
         asento=ALASTULO, x=58, nuoli=None),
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
    for xm in (-62, 58):   # lähtö- ja alastulopaikka
        mx = cx + xm * S
        el.append(f'<line x1="{mx-10}" y1="{maa+6}" x2="{mx+10}" y2="{maa+6}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="3,3"/>')
    el.append(viiva([T(p) for p in a["vapaa"]], TUMMA, 7))
    el.append(viiva([T(p) for p in a["tuki"]], PUNAINEN, 7))
    el.append(viiva([T(a["tuki"][0]), T(a["olka"])], MUSTA, 7))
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
for col, txt in [(PUNAINEN, "tukijalka"), (TUMMA, "ylös tuotava jalka")]:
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
       + svg_teksti(30, 32, "Yhden jalan loikka eteen", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
