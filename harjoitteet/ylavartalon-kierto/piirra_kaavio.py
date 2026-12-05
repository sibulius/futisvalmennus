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
PW, PH, GAP = 200, 300, 16     # paneelin koko ja väli
X0, Y0 = 30, 50                # ensimmäisen paneelin vasen yläkulma

# Edestä katsottuna: x sivulle (kuvan oikealle = pelaajan vasen), y ylös maasta.
# Oikea käsi punainen (kuvan vasemmalla), vasen käsi tummanpunainen.
# kulma = ylävartalon kierto asteina; + = kierto pelaajan oikealle (oikea käsi taakse).
OLKA_Y, OLKA_LEV, KASI = 142, 17, 73
JALAT = [[(-9, 95), (-11, 51), (-12, 7), (-19, 2)], [(9, 95), (11, 51), (12, 7), (19, 2)]]
VAIHEET = [
    dict(nimi="Lähtöasento",
         ohje=["Seiso suorana, jalat", "hartioiden levyisesti, kädet", "suorina sivuilla."],
         kulma=0, nuoli=None),
    dict(nimi="Kierto oikealle",
         ohje=["Heilauta kädet suorina", "oikealle: oikea käsi taakse,", "vasen eteen."],
         kulma=60, nuoli=((34, 186), (0, 202), (-34, 186))),
    dict(nimi="Kierto vasemmalle",
         ohje=["Heilauta kädet vasemmalle:", "vasen käsi taakse, oikea", "eteen. Jatka rytmikkäästi."],
         kulma=-60, nuoli=((-34, 186), (0, 202), (34, 186))),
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
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    k = math.cos(math.radians(v["kulma"]))
    olka_o, olka_v = (-OLKA_LEV * k, OLKA_Y), (OLKA_LEV * k, OLKA_Y)
    # syvyysvaikutelma: eteen tuleva käsi paksumpi ja nyrkki isompi, taakse menevä ohuempi
    def kasi(olka, xk, col, lev, r):
        hx, hy = T((xk, OLKA_Y))
        return viiva([T(olka), (hx, hy)], col, lev) + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{r}" fill="{col}"/>'
    paks = {"eteen": (9, 7), "taakse": (4, 3), "sivu": (6, 4)}
    ro = "taakse" if v["kulma"] > 0 else "eteen" if v["kulma"] < 0 else "sivu"
    rv = "eteen" if v["kulma"] > 0 else "taakse" if v["kulma"] < 0 else "sivu"
    oikea = kasi(olka_o, -KASI * k, PUNAINEN, *paks[ro])
    vasen = kasi(olka_v, KASI * k, TUMMA, *paks[rv])
    if v["kulma"]:   # lähtöasennon kädet ohuena katkoviivana
        el.append(f'<line x1="{T((-KASI, OLKA_Y))[0]}" y1="{T((0, OLKA_Y))[1]}" x2="{T((KASI, OLKA_Y))[0]}" '
                  f'y2="{T((0, OLKA_Y))[1]}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
    taakse, eteen = (oikea, vasen) if v["kulma"] > 0 else (vasen, oikea)
    if v["kulma"]: el.append(taakse)
    for j in JALAT:
        el.append(viiva([T(p) for p in j], MUSTA, 7))
    el.append(viiva([T((-9, 95)), T((9, 95))], MUSTA, 7))
    el.append(viiva([T((0, 95)), T((0, 146))], MUSTA, 7))
    el.append(viiva([T(olka_o), T(olka_v)], MUSTA, 7))
    if v["kulma"]: el.append(eteen)
    else: el.append(oikea); el.append(vasen)
    hx, hy = T((0, 161))
    el.append(f'<circle cx="{hx}" cy="{hy}" r="{12*S:.1f}" fill="{PUNAINEN}" stroke="{TUMMA}" stroke-width="2"/>')
    if v["nuoli"]:
        (x1, y1), (xc, yc), (x2, y2) = (T(p) for p in v["nuoli"])
        el.append(f'<path d="M{x1:.1f},{y1:.1f} Q{xc:.1f},{yc:.1f} {x2:.1f},{y2:.1f}" fill="none" '
                  f'stroke="{MUSTA}" stroke-width="2.5"/>')
        el.append(karki(x2, y2, x2 - xc, y2 - yc))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "oikea käsi"), (TUMMA, "vasen käsi")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="#ffffff" stroke-opacity="0.6" stroke-width="2" stroke-dasharray="5,4"/>')
leg.append(svg_teksti(lx + 30, ly + 4, "kädet lähtöasennossa", 12, anchor="start")); lx += 40 + 20 * 6.4
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" marker-end="url(#ah)"/>')
leg.append(svg_teksti(lx + 32, ly + 4, "kierron suunta", 12, anchor="start"))
H = ly + 22

defs = ('<defs><marker id="ah" markerUnits="userSpaceOnUse" markerWidth="12" markerHeight="12" refX="10" refY="5" '
        f'orient="auto"><path d="M0,0 L12,5 L0,10 z" fill="{MUSTA}"/></marker></defs>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>{defs}'
       + svg_teksti(30, 32, "Ylävartalon kierto", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
