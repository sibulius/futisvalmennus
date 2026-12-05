"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import math
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import BG, PITCH, TEAM, ARROW  # noqa: E402

PUNAINEN, TUMMA = TEAM["A"]
MUSTA = ARROW["run"][0]
S = 1.1                       # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 260, 150, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva, katse ylös, liike oikealle (jalat edellä): x eteen, y ylös maasta.
# Raajat värjätään puolen mukaan: oikea punainen, vasen tumma.
def asento(dx=0, oik_kasi=(0, 0), vas_jalka=(0, 0), vas_kasi=(0, 0), oik_jalka=(0, 0)):
    P = lambda x, y, d=(0, 0): (x + dx + d[0], y + d[1])
    return dict(
        olka=P(-44, 44), lantio=P(10, 42), paa=P(-58, 56),
        oik_kasi=[P(-44, 44), P(-50, 2, oik_kasi)], vas_kasi=[P(-42, 44), P(-46, 2, vas_kasi)],
        oik_jalka=[P(10, 42), P(40, 54, (oik_jalka[0] / 2, oik_jalka[1] / 2)), P(54, 2, oik_jalka)],
        vas_jalka=[P(12, 42), P(42, 54, (vas_jalka[0] / 2, vas_jalka[1] / 2)), P(58, 2, vas_jalka)])
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Kädet ja jalat maassa,", "lantio ylhäällä, napa", "osoittaa ylöspäin."],
         asento=asento(dx=-6), nuolet=[]),
    dict(nimi="Askel",
         ohje=["Siirrä oikea käsi ja", "vasen jalka eteen", "yhtä aikaa."],
         asento=asento(dx=-6, oik_kasi=(12, 8), vas_jalka=(12, 8)),
         nuolet=[((-62, 12), (-46, 22)), ((54, 14), (70, 22))]),
    dict(nimi="Toinen askel",
         ohje=["Siirrä vasen käsi ja", "oikea jalka. Lantio pysyy", "ylhäällä koko matkan."],
         asento=asento(dx=6, vas_kasi=(12, 8), oik_jalka=(12, 8)),
         nuolet=[((-46, 12), (-30, 22)), ((62, 14), (78, 22))]),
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
    T = lambda p: (cx + p[0] * S, maa - p[1] * S)
    a = v["asento"]
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    el.append(viiva([T(p) for p in a["vas_kasi"]], TUMMA, 6))
    el.append(viiva([T(p) for p in a["vas_jalka"]], TUMMA, 7))
    el.append(viiva([T(a["olka"]), T(a["lantio"])], MUSTA, 7))
    el.append(viiva([T(p) for p in a["oik_jalka"]], PUNAINEN, 7))
    el.append(viiva([T(p) for p in a["oik_kasi"]], PUNAINEN, 6))
    hx, hy = T(a["paa"])
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{10*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    for (p1, p2) in v["nuolet"]:
        (x1, y1), (x2, y2) = T(p1), T(p2)
        xc, yc = (x1 + x2) / 2 - 2, min(y1, y2) - 14
        el.append(f'<path d="M{x1:.1f},{y1:.1f} Q{xc:.1f},{yc:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, x2 - xc, y2 - yc, 10, 4))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "oikea käsi ja jalka"), (TUMMA, "vasen käsi ja jalka")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Rapukävely", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
