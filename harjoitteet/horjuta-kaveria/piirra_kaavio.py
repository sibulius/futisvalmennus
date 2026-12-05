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
S = 1.0                        # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 300, 250, 16
X0, Y0 = 30, 50
ETAISYYS = 30                  # pelaajan etäisyys keskeltä (yksikköä)

# Sivukuva: pelaajat vastakkain yhdellä jalalla, vapaa jalka hieman koukussa, jalkapohja vartalolinjan takana.
# Pisteet katsesuuntaan (x eteen); oikean puolen pelaaja peilataan.
TUKI = [(0, 92), (3, 48), (0, 2)]
VAPAA = [(0, 92), (12, 54), (-14, 30)]
ASENNOT = dict(
    valmis=dict(kadet=[(2, 150), (12, 128), (22, 146)], kallistus=0),
    tyonto=dict(kadet=[(2, 150), (30, 150), (58, 150)], kallistus=6),
    horjuu=dict(kadet=[(2, 150), (-12, 132), (-26, 116)], kallistus=-10),
)
VAIHEET = [
    dict(nimi="Aloitusasento",
         ohje=["Parit vastakkain yhdellä jalalla", "käsivarren mitan päässä.", "Toinen käsi selän takana."],
         pun="valmis", sin="valmis", nuoli=None),
    dict(nimi="Tönäisy",
         ohje=["Tönäise kämmenellä parin", "olkapäätä. Pari yrittää pitää", "tasapainon yhdellä jalalla."],
         pun="tyonto", sin="horjuu", nuoli=1),
    dict(nimi="Vuoro vaihtuu",
         ohje=["Nyt pari tönäisee.", "Piste, jos parin vapaa", "jalka koskettaa maata."],
         pun="horjuu", sin="tyonto", nuoli=-1),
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
    el.append(f'<rect x="{px}" y="{Y0}" width="{PW}" height="{PH}" fill="{PITCH}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<line x1="{px+12}" y1="{maa}" x2="{px+PW-12}" y2="{maa}" stroke="#fff" stroke-width="2"/>')
    el.append(f'<circle cx="{px+20}" cy="{Y0+20}" r="12" fill="#fff"/>')
    el.append(svg_teksti(px + 20, Y0 + 25, str(i + 1), 14, True, fill="#111"))
    el.append(svg_teksti(px + 40, Y0 + 25, v["nimi"], 14, True, anchor="start"))
    for avain, puoli, vari, tumma in (("pun", -1, PUNAINEN, TUMMA), ("sin", 1, SININEN, SININEN_T)):
        a = ASENNOT[v[avain]]
        k = a["kallistus"]
        # ylävartalo kallistuu lantion ympäri (k = olkapään siirtymä eteenpäin)
        def Y(q, k=k):
            return (q[0] + k * (q[1] - 92) / 58, q[1]) if q[1] > 92 else q
        T = lambda q: (cx + puoli * ETAISYYS * S - puoli * q[0] * S, maa - q[1] * S)
        el.append(viiva([T(q) for q in VAPAA], tumma, 7))
        el.append(viiva([T(q) for q in TUKI], vari, 7))
        el.append(viiva([T((0, 92)), T(Y((2, 150)))], vari, 7))
        olka = Y((2, 150))
        kadet = [olka] + [(q[0] + olka[0] - 2, q[1]) for q in a["kadet"][1:]]
        selka = [olka, (olka[0] - 18, 128), (olka[0] * 0.2 - 1, 104)]
        el.append(viiva([T(q) for q in selka], tumma, 5))
        el.append(viiva([T(q) for q in kadet], tumma, 5))
        hx, hy = T(Y((4, 168)))
        el.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{12*S:.1f}" fill="{vari}" stroke="{tumma}" stroke-width="2"/>')
    if v["nuoli"]:
        s = v["nuoli"]
        y = maa - 188 * S
        x1, x2 = cx - s * 30 * S, cx + s * 30 * S
        el.append(viiva([(x1, y), (x2 - s * 4, y)], MUSTA, 2.5))
        el.append(karki(x2, y, s, 0, 11, 5))
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "tukijalka ja vartalo"), (TUMMA, "vapaa jalka ja kädet")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(viiva([(lx, ly), (lx + 18, ly)], MUSTA, 2.5)); leg.append(karki(lx + 26, ly, 1, 0, 11, 5))
leg.append(svg_teksti(lx + 34, ly + 4, "tönäisyn suunta", 12, anchor="start"))
H = ly + 22

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>'
       + svg_teksti(30, 32, "Horjuta kaveria", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
