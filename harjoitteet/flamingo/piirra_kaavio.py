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
PW, PH, GAP = 200, 270, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Nivelet sivukuvana, katse oikealle: x eteen, y ylös maasta.
# etu = venytettävä jalka, taka = tukijalka, kadet = [olka, kyynärpää, käsi] kummallekin kädelle
# nuolet: (alku, ohjauspiste, loppu) – neliöllinen kaari
SEISOO = dict(olka=(0, 145), lantio=(0, 95), taka=[(-1, 95), (-1, 51), (-1, 7), (13, 2)])
PYSTY_KIINNI = dict(paa=(0, 161), **SEISOO,
                    kadet=[[(0, 145), (-14, 120), (-21, 92)], [(0, 145), (4, 120), (6, 97)]],
                    etu=[(1, 95), (3, 51), (-20, 88), (-31, 82)])
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Seiso suorana, paino", "tukijalalla, kädet", "rennosti sivuilla."],
         paa=(0, 161), **SEISOO, kadet=[[(0, 145), (7, 121), (10, 98)]],
         etu=[(3, 95), (3, 51), (3, 7), (17, 2)],
         nuolet=[]),
    dict(nimi="Tartu nilkkaan",
         ohje=["Koukista jalka ja tartu", "saman puolen kädellä", "nilkasta. Polvet vierekkäin."],
         **PYSTY_KIINNI,
         nuolet=[((14, 18), (-24, 30), (-30, 70))]),
    dict(nimi="Kurota maata kohti",
         ohje=["Ojenna toinen käsi kohti", "maata. Koukistetun jalan", "polvi nousee ylös taakse."],
         paa=(63, 113), olka=(46, 108), lantio=(-2, 92),
         kadet=[[(46, 108), (16, 120), (-12, 136)], [(46, 108), (48, 82), (50, 56)]],
         etu=[(-2, 92), (-40, 104), (-12, 138), (-22, 146)], taka=[(-2, 92), (4, 50), (0, 7), (14, 2)],
         nuolet=[((62, 94), (64, 76), (62, 58)), ((-34, 76), (-54, 80), (-54, 102))]),
    dict(nimi="Paluu",
         ohje=["Nouse hallitusti pystyyn,", "päästä irti ja vaihda", "jalkaa."],
         **PYSTY_KIINNI,
         nuolet=[((70, 126), (62, 166), (22, 168))]),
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
    cx = px + PW / 2 - 10 * S              # kuvion keskitys paneeliin
    T = lambda p: (cx + p[0] * S, maa - p[1] * S)
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    # numero ja nimi
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    # takajalka ensin (taakse), sitten vartalo, käsi ja etujalka
    el.append(viiva([T(p) for p in v["taka"]], TUMMA, 7))
    el.append(viiva([T(v["lantio"]), T(v["olka"])], MUSTA, 7))
    for kasi in v["kadet"]:
        el.append(viiva([T(p) for p in kasi], MUSTA, 5))
    el.append(viiva([T(p) for p in v["etu"]], PUNAINEN, 7))
    hx, hy = T(v["paa"])
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    # liikenuolet: neliöllinen kaari (alku, ohjauspiste, loppu)
    for (p1, pc, p2) in v["nuolet"]:
        (x1, y1), (xc, yc), (x2, y2) = T(p1), T(pc), T(p2)
        el.append(f'<path d="M{x1:.1f},{y1:.1f} Q{xc:.1f},{yc:.1f} {x2:.1f},{y2:.1f}" fill="none" '
                  f'stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, x2 - xc, y2 - yc))
    # ohje paneelin alle
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + 4 * PW + 3 * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "venytettävä jalka"), (TUMMA, "tukijalka")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Flamingo", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
