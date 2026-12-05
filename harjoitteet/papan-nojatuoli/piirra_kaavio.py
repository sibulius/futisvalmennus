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
PW, PH, GAP = 200, 230, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Sivukuva, katse oikealle: x eteen, y ylös maasta.
# Pelaaja polvillaan; polvi-lantio-olka-linja kiertyy polven ympäri (kulma 0 = pystyssä, - = taakse).
POLVI = (0, 6)
SAARI = [POLVI, (-44, 5), (-52, 2)]        # sääret ja jalkapöydät maassa
def kierra(p, kulma):
    a = math.radians(kulma); x, y = p[0], p[1] - POLVI[1]
    return (POLVI[0] + x * math.cos(a) + y * math.sin(a), POLVI[1] - x * math.sin(a) + y * math.cos(a))
# pystyasennon pisteet suhteessa polveen (kädet ristissä rinnan päällä)
LANTIO, OLKA, PAA = (0, 50), (0, 100), (0, 116)
KASI = [(0, 98), (10, 86), (-2, 91)]
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Polvet maassa lantion", "levyisesti, ylävartalo", "suorana, kädet rinnalla."],
         kulma=0, kaari=None),
    dict(nimi="Kallistus taakse",
         ohje=["Kallistu taaksepäin", "vartalo suorana polvista", "hartioihin. Pidä 2–3 s."],
         kulma=-30, kaari=(132, 4, -26)),
    dict(nimi="Paluu",
         ohje=["Palaa etureisien", "voimalla hallitusti", "lähtöasentoon."],
         kulma=-12, kaari=(132, -28, -4)),
]


def kaarinuoli(r, a1, a2):
    """Neliöllinen kaari polven ympäri kulmasta a1 kulmaan a2."""
    P = lambda a: kierra((0, POLVI[1] + r), a)
    s, m, e = P(a1), P((a1 + a2) / 2), P(a2)
    c = (2 * m[0] - (s[0] + e[0]) / 2, 2 * m[1] - (s[1] + e[1]) / 2)
    return s, c, e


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
    cx = px + PW / 2 + 15 * S
    T = lambda p: (cx + p[0] * S, maa - p[1] * S)
    k = v["kulma"]
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    if k:   # lähtöasennon vartalolinja ohuena katkoviivana
        (x1, y1), (x2, y2) = T(POLVI), T(OLKA)
        el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffffff" stroke-opacity="0.6" '
                  f'stroke-width="2" stroke-dasharray="5,4"/>')
    lantio, olka, paa = kierra(LANTIO, k), kierra(OLKA, k), kierra(PAA, k)
    el.append(viiva([T(p) for p in SAARI], TUMMA, 7))
    el.append(viiva([T(lantio), T(POLVI)], PUNAINEN, 7))
    el.append(viiva([T(lantio), T(olka)], MUSTA, 7))
    el.append(viiva([T(kierra(p, k)) for p in KASI], MUSTA, 5))
    hx, hy = T(paa)
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["kaari"]:
        (x1, y1), (xc, yc), (x2, y2) = (T(p) for p in kaarinuoli(*v["kaari"]))
        el.append(f'<path d="M{x1:.1f},{y1:.1f} Q{xc:.1f},{yc:.1f} {x2:.1f},{y2:.1f}" fill="none" '
                  f'stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, x2 - xc, y2 - yc))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "reisi (työskentelee)"), (TUMMA, "sääri maassa")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "lähtöasento", 12, anchor="start")); lx += 40 + 11 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Papan nojatuoli", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
