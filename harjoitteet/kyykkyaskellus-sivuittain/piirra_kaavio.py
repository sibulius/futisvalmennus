"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import math
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import BG, PITCH, TEAM, ARROW  # noqa: E402

PUNAINEN, TUMMA = TEAM["A"]
MUSTA = ARROW["run"][0]
S = 0.95                       # px per yksikkö
PW, PH, GAP = 250, 200, 16
X0, Y0 = 30, 50
LANTIO_Y = 58                  # lantion korkeus pysyy samana koko liikkeen ajan


def asento(lx, jx_e, jx_t, pe, pt):
    """Etukuva. lx = lantion keskikohta, pe/pt = etu- ja takajalan jalkaterän x."""
    ye = LANTIO_Y
    return dict(
        lantio=(lx, ye),
        etu=[(lx + 10, ye), (jx_e, 30), (pe, 2)],
        taka=[(lx - 10, ye), (jx_t, 30), (pt, 2)],
        olat=((lx - 20, ye + 54), (lx + 20, ye + 54)), paa=(lx, ye + 72),
        kadet=([(lx - 20, ye + 54), (lx - 26, ye + 32), (lx - 4, ye + 38)],
               [(lx + 20, ye + 54), (lx + 26, ye + 32), (lx + 4, ye + 38)]))


VAIHEET = [
    dict(nimi="Kyykkyasento",
         ohje=["Jalat lantion levyisesti,", "polvet koukussa ja lantio", "alhaalla. Kädet rinnan edessä."],
         asento=asento(-22, 8, -52, 0, -44), nuoli=None),
    dict(nimi="Askel sivulle",
         ohje=["Ota pitkä askel sivulle", "kulkusuunnan jalalla.", "Lantio pysyy alhaalla."],
         asento=asento(-2, 52, -48, 62, -42), nuoli=(6, 58)),
    dict(nimi="Takajalka perään",
         ohje=["Tuo toinen jalka perään", "lantion levyiseen asentoon.", "Lantio ei nouse."],
         asento=asento(32, 70, 0, 62, 10), nuoli=(-38, 6)),
]

def svg_teksti(x, y, t, size=12, bold=False, anchor="middle", fill="#fff"):
    b = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}"{b} text-anchor="{anchor}" fill="{fill}" font-family="Arial">{t}</text>'


def viiva(pts, col, w):
    d = " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<path d="M{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def karki(x, y, dx, dy, pit=12, lev=5):
    """Nuolenkärki pisteeseen (x, y) suuntaan (dx, dy); piirretään itse, koska marker-orient kääntyy kaarissa väärin."""

    L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
    bx, by = x - ux * pit, y - uy * pit
    return (f'<path d="M{x+ux*2:.1f},{y+uy*2:.1f} L{bx-uy*lev:.1f},{by+ux*lev:.1f} L{bx+uy*lev:.1f},{by-ux*lev:.1f} z" fill="{MUSTA}"/>')


el = []
for i, v in enumerate(VAIHEET):
    px = X0 + i * (PW + GAP)
    maa = Y0 + PH - 22
    cx = px + PW / 2
    T = lambda p: (cx + p[0] * S, maa - p[1] * S)
    a = v["asento"]
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    yl = maa - LANTIO_Y * S
    el.append(f'<line x1="{px+12}" y1="{yl}" x2="{px+PW-12}" y2="{yl}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    el.append(viiva([T(p) for p in a["taka"]], TUMMA, 7))
    el.append(viiva([T(p) for p in a["etu"]], PUNAINEN, 7))
    el.append(viiva([T(a["etu"][0]), T(a["taka"][0])], MUSTA, 7))
    ol = a["olat"]; okesk = ((ol[0][0] + ol[1][0]) / 2, ol[0][1])
    el.append(viiva([T(a["lantio"]), T(okesk)], MUSTA, 7))
    el.append(viiva([T(ol[0]), T(ol[1])], MUSTA, 7))
    for k in a["kadet"]:
        el.append(viiva([T(p) for p in k], MUSTA, 5))
    hx, hy = T(a["paa"])
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["nuoli"]:
        x1, x2 = cx + v["nuoli"][0] * S, cx + v["nuoli"][1] * S
        yb = maa + 10
        el.append(viiva([(x1, yb), (x2 - 4, yb)], MUSTA, 2.5))
        el.append(karki(x2, yb, 1, 0))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

# kulkusuunta koko kuvan yläpuolelle
W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "kulkusuunnan jalka"), (TUMMA, "perään tuleva jalka")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "lantion korkeus", 12, anchor="start")); lx += 40 + 15 * 6.4
leg.append(viiva([(lx, ly), (lx + 18, ly)], MUSTA, 2.5)); leg.append(karki(lx + 22, ly, 1, 0))
leg.append(svg_teksti(lx + 32, ly + 4, "jalan liike", 12, anchor="start"))
H = ly + 22

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>'
       + svg_teksti(30, 32, "Kyykkyaskellus sivuittain", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
