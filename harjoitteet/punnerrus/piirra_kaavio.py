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
PW, PH, GAP = 260, 150, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva, katse oikealle: x eteen, y ylös maasta.
JALKA = (0, 4)
VARPAAT = (-4, 0)
YLA = dict(olka=(116, 50), kyynar=(117, 26), kasi=(118, 2))
ALA = dict(olka=(122, 16), kyynar=(104, 28), kasi=(120, 2))
def piste(olka, t):
    return (JALKA[0] + (olka[0] - JALKA[0]) * t, JALKA[1] + (olka[1] - JALKA[1]) * t)
def pois(olka, d):
    dx, dy = olka[0] - JALKA[0], olka[1] - JALKA[1]; L = math.hypot(dx, dy)
    return (olka[0] + dx / L * d, olka[1] + dy / L * d)
VAIHEET = [
    dict(nimi="Yläasento",
         ohje=["Kädet hartioiden alla,", "vartalo suorana päästä", "kantapäihin."],
         asento=YLA, viiva=None, nuoli=None),
    dict(nimi="Ala-asento",
         ohje=["Koukista kyynärpäät ja laske", "vartalo suorana lähelle", "maata."],
         asento=ALA, viiva=YLA, nuoli=((150, 60), (150, 22))),
    dict(nimi="Punnerrus ylös",
         ohje=["Työnnä käsillä takaisin", "yläasentoon vartalo", "suorana."],
         asento=YLA, viiva=ALA, nuoli=((150, 22), (150, 60))),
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
    x0 = px + 40
    T = lambda p: (x0 + p[0] * S, maa - p[1] * S)
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    a = v["asento"]
    if v["viiva"]:
        (x1, y1), (x2, y2) = T(JALKA), T(v["viiva"]["olka"])
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
    lantio = piste(a["olka"], 0.55)
    el.append(viiva([T(VARPAAT), T(JALKA), T(lantio)], TUMMA, 7))
    el.append(viiva([T(lantio), T(a["olka"])], MUSTA, 7))
    el.append(viiva([T(a["olka"]), T(a["kyynar"]), T(a["kasi"]), T((a["kasi"][0] + 8, a["kasi"][1]))], PUNAINEN, 6))
    hx, hy = T(pois(a["olka"], 16))
    el.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{10*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["nuoli"]:
        (x1, y1), (x2, y2) = T(v["nuoli"][0]), T(v["nuoli"][1])
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, 0, y2 - y1, 10, 4))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "kädet (työskentelevät)"), (TUMMA, "jalat")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "toinen asento", 12, anchor="start")); lx += 40 + 14 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Punnerrus", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
