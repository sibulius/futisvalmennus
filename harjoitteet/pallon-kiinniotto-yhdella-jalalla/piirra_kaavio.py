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
S = 0.95                       # px per yksikkö (keho n. 180 yksikköä)
PW, PH, GAP = 340, 250, 16
X0, Y0 = 30, 50
ETAISYYS = 105                 # pelaajan etäisyys keskeltä (yksikköä)

# Sivukuva: pelaaja seisoo yhdellä jalalla, vapaa jalka polvi koukussa edessä.
# Pisteet katsesuuntaan (x eteen); oikean puolen pelaaja peilataan.
JALAT = dict(tuki=[(0, 92), (3, 48), (0, 2)], vapaa=[(0, 92), (28, 96), (24, 56)],
             potku=[(0, 92), (30, 104), (60, 100)], kaksi=[(0, 92), (-6, 48), (-10, 2)])
KADET = dict(heitto=[(2, 150), (22, 138), (44, 144)],
             kiinni=[(2, 150), (16, 134), (32, 152)],
             valmis=[(2, 150), (-14, 128), (-26, 110)])
VAIHEET = [
    dict(nimi="Heitto parille",
         ohje=["Seiso yhdellä jalalla ja heitä", "pallo kahdella kädellä parille.", "Vapaa jalka ei kosketa maata."],
         pun="heitto", sin="kiinni", suunta=1),
    dict(nimi="Kiinniotto ja heitto takaisin",
         ohje=["Pari ottaa pallon kiinni", "tasapainon pitäen ja heittää", "sen takaisin. Jalan vaihto jaksoittain."],
         pun="kiinni", sin="heitto", suunta=-1),
    dict(nimi="Vaikeutus: palautus jalalla",
         ohje=["Pari seisoo kahdella jalalla ja heittää.", "Palauta pallo vapaalla jalalla", "parin käsiin. Roolit vaihtuvat."],
         pun="valmis", sin="kiinni", suunta=1, pun_jalka="potku", sin_jalka="kaksi",
         rata=((-40, 106), (70, 154), 190), pallo=(-34, 118)),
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
        T = lambda q: (cx + puoli * ETAISYYS * S - puoli * q[0] * S, maa - q[1] * S)
        vj = v.get(avain + "_jalka", "vapaa")
        el.append(viiva([T(q) for q in JALAT[vj]], vari if vj == "kaksi" else tumma, 7))
        el.append(viiva([T(q) for q in JALAT["tuki"]], vari, 7))
        el.append(viiva([T((0, 92)), T((2, 150))], vari, 7))
        el.append(viiva([T(q) for q in KADET[v[avain]]], tumma, 5))
        hx, hy = T((4, 168))
        el.append(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{12*S:.1f}" fill="{vari}" stroke="{tumma}" stroke-width="2"/>')
    # pallon lentorata heittäjän käsistä kiinniottajan käsiin
    s = v["suunta"]
    xa = cx - s * (ETAISYYS - 50) * S; xb = cx + s * (ETAISYYS - 38) * S
    ya = maa - 146 * S; yb = maa - 154 * S; yc = maa - 215 * S
    el.append(f'<path d="M{xa:.1f},{ya:.1f} Q{cx:.1f},{yc:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{MUSTA}" stroke-width="2.5" stroke-dasharray="6,5"/>')
    el.append(karki(xb, yb, xb - cx, yb - yc, 11, 5))
    bx, by = cx - s * 8, maa - 182 * S
    if "rata" in v:
        el.pop(); el.pop()
        (ax, ay), (bx2, by2), yh = v["rata"]
        xa, ya, xb, yb = cx + ax * S, maa - ay * S, cx + bx2 * S, maa - by2 * S
        qx, qy = (xa + xb) / 2, maa - yh * S
        el.append(f'<path d="M{xa:.1f},{ya:.1f} Q{qx:.1f},{qy:.1f} {xb:.1f},{yb:.1f}" fill="none" stroke="{MUSTA}" stroke-width="2.5" stroke-dasharray="6,5"/>')
        el.append(karki(xb, yb, xb - qx, yb - qy, 11, 5))
        bx, by = cx + v["pallo"][0] * S, maa - v["pallo"][1] * S
    el.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="8" fill="#fff" stroke="#111" stroke-width="2"/>')
    for j, rivi in enumerate(v["ohje"]):
        el.append(svg_teksti(px + PW / 2, Y0 + PH + 22 + j * 16, rivi, 12))

W = X0 * 2 + len(VAIHEET) * PW + (len(VAIHEET) - 1) * GAP
ly = Y0 + PH + 22 + 3 * 16 + 22
leg = []
lx = 30
for col, txt in [(PUNAINEN, "tukijalka ja vartalo"), (TUMMA, "vapaa jalka ja kädet")]:
    leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+22}" y2="{ly}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
    leg.append(svg_teksti(lx + 30, ly + 4, txt, 12, anchor="start")); lx += 40 + len(txt) * 6.4
leg.append(f'<circle cx="{lx+8}" cy="{ly}" r="7" fill="#fff" stroke="#111" stroke-width="2"/>')
leg.append(svg_teksti(lx + 22, ly + 4, "pallo", 12, anchor="start")); lx += 70
leg.append(f'<line x1="{lx}" y1="{ly}" x2="{lx+18}" y2="{ly}" stroke="{MUSTA}" stroke-width="2.5" stroke-dasharray="6,5"/>')
leg.append(karki(lx + 26, ly, 1, 0, 10, 4))
leg.append(svg_teksti(lx + 34, ly + 4, "pallon lento", 12, anchor="start"))
H = ly + 22

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="100%" height="100%" fill="{BG}"/>'
       + svg_teksti(30, 32, "Pallon kiinniotto yhdellä jalalla", 16, True, anchor="start") + "".join(el) + "".join(leg) + "</svg>")
out = TAMA / "kaavio.svg"
out.write_text(svg, encoding="utf-8")
if "--png" in sys.argv:
    import cairosvg
    cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
