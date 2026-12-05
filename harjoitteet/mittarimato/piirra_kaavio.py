"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import math
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import BG, PITCH, TEAM, ARROW  # noqa: E402

PUNAINEN, TUMMA = TEAM["A"]
MUSTA = ARROW["run"][0]
S = 1.0                       # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 260, 260, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva, katse oikealle, liike oikealle: x eteen, y ylös maasta.
def asento(jalka, lantio, olka, paa, kasi):
    return dict(jalka=jalka, lantio=lantio, olka=olka, paa=paa, kasi=kasi)
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Seiso suorana,", "kädet vartalon vieressä."],
         asento=asento([(0, 2), (10, 0)], (0, 90), (0, 150), (3, 167), [(0, 150), (10, 94)]), nuoli=None),
    dict(nimi="Kädet maahan",
         ohje=["Taivu eteen ja aseta", "kädet maahan jalkojen", "eteen. Jalat pysyvät suorina."],
         asento=asento([(0, 2), (10, 0)], (-4, 90), (24, 34), (36, 22), [(24, 34), (30, 2)]), nuoli=None),
    dict(nimi="Kädet ääriasentoon",
         ohje=["Kävele käsillä eteen niin", "pitkälle kuin pystyt. Pidä", "keskivartalo tiukkana."],
         asento=asento([(0, 3), (8, 0)], (88, 22), (148, 34), (164, 42), [(148, 34), (192, 2)]), nuoli=(36, 186)),
    dict(nimi="Jalat käsien luo",
         ohje=["Kävele jaloilla käsien luo", "jalat mahdollisimman", "suorina. Toista."],
         asento=asento([(122, 2), (132, 0)], (150, 82), (180, 36), (190, 22), [(180, 36), (192, 2)]), nuoli=(6, 120)),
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
    maa = Y0 + PH - 30
    cx = px + PW / 2
    x0 = px + 45
    T = lambda p: (x0 + p[0] * S, maa - p[1] * S)
    a = v["asento"]
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    jalka0 = a["jalka"][0]
    el.append(viiva([T(a["jalka"][1]), T(jalka0), T(a["lantio"])], TUMMA, 7))
    el.append(viiva([T(a["lantio"]), T(a["olka"])], PUNAINEN, 7))
    el.append(viiva([T(p) for p in a["kasi"]], MUSTA, 5))
    hx, hy = T(a["paa"])
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{11*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["nuoli"]:
        x1, x2 = x0 + v["nuoli"][0] * S, x0 + v["nuoli"][1] * S
        y = maa + 12
        el.append(f'<line x1="{x1:.1f}" y1="{y}" x2="{x2-2:.1f}" y2="{y}" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y, 1, 0, 10, 4))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "keskivartalo (työskentelee)"), (TUMMA, "jalat")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Mittarimato", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
