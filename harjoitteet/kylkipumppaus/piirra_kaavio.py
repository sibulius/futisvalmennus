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
PW, PH, GAP = 260, 170, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Etukuva, pelaaja kyljellään katse katsojaan päin: x vaakasuunta, y ylös maasta.
JALKA = (-95, 5)
KYYNAR = (72, 4)
OLKA = (72, 42)
SUORA_LANTIO = (-8, 24)          # suoralla linjalla nilkoista hartioihin
ALA_LANTIO = (-8, 8)             # lantio maassa
VAIHEET = [
    dict(nimi="Sivulankku",
         ohje=["Kyynärpää olkapään alla,", "vartalo suorana nilkoista", "hartioihin."],
         lantio=SUORA_LANTIO, nuoli=None),
    dict(nimi="Lantio alas",
         ohje=["Laske lantio hallitusti", "kevyesti maahan."],
         lantio=ALA_LANTIO, nuoli=((-30, 64), (-30, 30))),
    dict(nimi="Lantio ylös",
         ohje=["Nosta lantio takaisin suoraan", "linjaan. Toista, ja vaihda", "sitten toiselle kyljelle."],
         lantio=SUORA_LANTIO, nuoli=((-30, 46), (-30, 74))),
]


def pois(p, q, d):
    """Piste d yksikköä p:stä poispäin q:sta (q→p-suuntaan)."""
    dx, dy = p[0] - q[0], p[1] - q[1]; L = math.hypot(dx, dy)
    return (p[0] + dx / L * d, p[1] + dy / L * d)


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
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    lantio = v["lantio"]
    if lantio != SUORA_LANTIO:   # lankkulinja ohuena katkoviivana
        (x1, y1), (x2, y2) = T(JALKA), T(OLKA)
        el.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffffff" stroke-opacity="0.6" '
                  f'stroke-width="2" stroke-dasharray="5,4"/>')
    # rintakehä katsojaan päin: alempi ja ylempi puoli päällekkäin
    olka_y, lantio_y = (OLKA[0], OLKA[1] + 20), (lantio[0], lantio[1] + 16)
    jalka_y = (JALKA[0], JALKA[1] + 6)
    el.append(viiva([T(JALKA), T(lantio)], TUMMA, 7))
    el.append(viiva([T(jalka_y), T(lantio_y)], TUMMA, 7))
    runko = " L".join(f"{x:.1f},{y:.1f}" for x, y in (T(p) for p in (lantio, OLKA, olka_y, lantio_y)))
    el.append(f'<path d="M{runko} z" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2" stroke-linejoin="round"/>')
    el.append(viiva([T(OLKA), T(KYYNAR), T((KYYNAR[0] + 10, KYYNAR[1]))], MUSTA, 5))
    kyy = ((olka_y[0] + lantio_y[0]) / 2 + 4, (olka_y[1] + lantio_y[1]) / 2 + 18)
    el.append(viiva([T(olka_y), T(kyy), T((lantio_y[0] + 6, lantio_y[1] - 2))], MUSTA, 5))   # ylempi käsi lantiolla
    kaula = ((OLKA[0] + olka_y[0]) / 2, (OLKA[1] + olka_y[1]) / 2)
    lkesk = ((lantio[0] + lantio_y[0]) / 2, (lantio[1] + lantio_y[1]) / 2)
    pa = pois(kaula, lkesk, 16)
    hx, hy = T(pa)
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["nuoli"]:
        (x1, y1), (x2, y2) = T(v["nuoli"][0]), T(v["nuoli"][1])
        el.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, 0, y2 - y1))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "kylki (työskentelee)"), (TUMMA, "jalat")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "lankkulinja", 12, anchor="start")); lx += 40 + 11 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "liike", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Kylkipumppaus", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
