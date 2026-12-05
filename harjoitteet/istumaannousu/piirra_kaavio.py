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
PW, PH, GAP = 260, 190, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva: pelaaja selällään, pää vasemmalla, jalat oikealla. x vaakasuunta, y ylös maasta.
# Ylävartalo kiertyy lantion ympäri; kulma 0 = makuu, 90 = pystyssä.
LANTIO = (0, 7)
JALKA = [(0, 7), (32, 42), (56, 3), (68, 3)]
VARTALO, PAA_ET = 62, 80
def suunta(k):
    a = math.radians(k)
    return (-math.cos(a), math.sin(a)), (math.sin(a), math.cos(a))
def piste(k, d, n=0):
    (dx, dy), (nx, ny) = suunta(k)
    return (LANTIO[0] + dx * d + nx * n, LANTIO[1] + dy * d + ny * n)
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Selinmakuu, polvet koukussa,", "jalkapohjat maassa, kädet", "ristissä rinnalla."],
         kulma=4, viiva=None, kaari=None),
    dict(nimi="Nousu",
         ohje=["Nouse vatsalihasten", "voimalla istumaan.", "Jalat pysyvät maassa."],
         kulma=72, viiva=4, kaari=(112, 14, 64)),
    dict(nimi="Paluu",
         ohje=["Laske ylävartalo", "hallitusti takaisin", "lähtöasentoon."],
         kulma=30, viiva=72, kaari=(112, 64, 24)),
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
    cx = px + PW / 2 + 10 * S
    T = lambda p: (cx + p[0] * S, maa - p[1] * S)
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    k = v["kulma"]
    if v["viiva"] is not None:
        (x1, y1), (x2, y2) = T(LANTIO), T(piste(v["viiva"], VARTALO))
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
    el.append(viiva([T(p) for p in JALKA], TUMMA, 7))
    olka = piste(k, VARTALO)
    el.append(viiva([T(LANTIO), T(olka)], PUNAINEN, 7))
    el.append(viiva([T(olka), T(piste(k, VARTALO - 16, 10)), T(piste(k, VARTALO - 4, 5))], MUSTA, 5))
    hx, hy = T(piste(k, PAA_ET))
    el.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{10*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["kaari"]:
        r, a1, a2 = v["kaari"]
        s_, m_, e_ = (T(piste(a, r)) for a in (a1, (a1 + a2) / 2, a2))
        c_ = (2 * m_[0] - (s_[0] + e_[0]) / 2, 2 * m_[1] - (s_[1] + e_[1]) / 2)
        el.append(f'<path d="M{s_[0]:.1f},{s_[1]:.1f} Q{c_[0]:.1f},{c_[1]:.1f} {e_[0]:.1f},{e_[1]:.1f}" fill="none" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(e_[0], e_[1], e_[0] - c_[0], e_[1] - c_[1]))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "keskivartalo (työskentelee)"), (TUMMA, "jalat")]:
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
       + svg_teksti(30, 32, "Istumaannousu", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
