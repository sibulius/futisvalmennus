"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import math
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import BG, PITCH, TEAM, ARROW  # noqa: E402

PUNAINEN, TUMMA = TEAM["A"]
MUSTA = ARROW["run"][0]
SININEN, SININEN_T = TEAM["B"]
S = 1.25                       # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 300, 230, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva: punainen vasemmalla katse oikealle, sininen oikealla katse vasemmalle.
# Pelaajan pisteet annetaan punaisen näkökulmasta (x eteen); sininen peilataan.
def pelaaja(sormikasi, pitokasi, kallistus=0):
    olka = (-30 + kallistus, 100)
    return dict(saari=[(-30, 6), (-70, 5), (-78, 2)], lantio=(-30, 52), olka=olka,
                paa=(olka[0] + 3, 117), sormi=[olka] + sormikasi, pito=[olka] + pitokasi)
VAIHEET = [
    dict(nimi="Aloitusasento",
         ohje=["Polvillaan vastakkain. Pidä kiinni", "parin sormikäden ranteesta,", "oma sormi pystyssä."],
         pun=pelaaja([(-16, 90), (-4, 96)], [(-16, 80), (4, 78)]),
         sin=pelaaja([(-16, 80), (-4, 78)], [(-16, 90), (4, 96)]), nuoli=None),
    dict(nimi="Tökkäys",
         ohje=["Yritä tökätä sormella parin", "rintaan ja estä toisella", "kädellä parin tökkäykset."],
         pun=pelaaja([(-6, 100), (20, 96)], [(-16, 80), (6, 78)], kallistus=6),
         sin=pelaaja([(-18, 82), (-6, 78)], [(-24, 90), (-18, 96)], kallistus=-4), nuoli=((-6, 112), (18, 108))),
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
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    for avain, suunta, vari, tumma in (("sin", -1, SININEN, SININEN_T), ("pun", 1, PUNAINEN, TUMMA)):
        p = v[avain]
        T = lambda q: (cx + suunta * q[0] * S, maa - q[1] * S)
        el.append(viiva([T(q) for q in p["saari"]], tumma, 7))
        el.append(viiva([T(p["saari"][0]), T(p["lantio"]), T(p["olka"])], vari, 7))
        el.append(viiva([T(q) for q in p["pito"]], tumma, 5))
        el.append(viiva([T(q) for q in p["sormi"]], vari, 5))
        fx, fy = T(p["sormi"][-1])
        el.append(f'<line x1="{fx:.1f}" y1="{fy:.1f}" x2="{fx+suunta*7:.1f}" y2="{fy-7:.1f}" stroke="{vari}" stroke-width="3" stroke-linecap="round"/>')
        hx, hy = T(p["paa"])
        el.append(f'<circle cx="{hx}" cy="{hy}" r="{11*S:.1f}" fill="{vari}" stroke="{tumma}" stroke-width="2"/>')
    if v["nuoli"]:
        T = lambda q: (cx + q[0] * S, maa - q[1] * S)
        (x1, y1), (x2, y2) = T(v["nuoli"][0]), T(v["nuoli"][1])
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2-2:.1f}" y2="{y2:.1f}" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, x2 - x1, y2 - y1, 10, 4))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "pelaaja A"), (SININEN, "pelaaja B")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(svg_teksti(lx, ly + 4, 'tumma käsi = pitää parin ranteesta', 12, anchor='start')); lx += 40 + 33 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Sormihippa", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
