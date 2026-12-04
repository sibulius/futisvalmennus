"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio, YELLOW_LINE  # noqa: E402

# Heitolle oma nuolityyli (keltainen pisteviiva), jotta se erottuu syötöstä.
kaavio.ARROW["throw"] = (YELLOW_LINE, "3,5", 2.5)
# Yksittäinen kierrettävä kartio (ei kartiomaali).
kaavio.CONE["gate"] = kaavio.CONE["gate"][:2] + ("kartio",)

# Alue 26 × 12 m; iso maali (7 m) yläreunan keskellä, joukkueiden jonot päätyviivalta
# maalin molemmin puolin ja kummallekin joukkueelle oma kartio noin 9 m maalista.
# Kaavio numeroi yhden vuoron vasemmalta joukkueelta.


def nro(x, y, n):
    """Järjestysnumero nuolen viereen."""
    cx, cy = k.X(x), k.Y(y)
    k.el.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#111111" stroke="#ffffff" stroke-width="1.5"/>')
    k.el.append(f'<text x="{cx}" y="{cy+4.5}" font-size="13" font-weight="700" text-anchor="middle" fill="#ffffff" font-family="Arial">{n}</text>')


def runline(pts):
    """Monivaiheinen juoksu: viivat ja nuolenkärki viimeiseen osaan."""
    for (x1, y1), (x2, y2) in zip(pts, pts[1:-1]):
        k.line(x1, y1, x2, y2, color="#111111", width=2.5)
    k.arrow(*pts[-2], *pts[-1], "run")


k = Kaavio(26, 12, "Pusku maaliin kartion kierrosta")
# Jonot jatkuvat päätyviivan taakse, joten kentän yläpuolelle tehdään lisää tilaa.
LISA = 2.4
k.MT += LISA * k.S
k.el[0] = (f'<rect x="{k.X(0)}" y="{k.Y(0)}" width="{k.w*k.S}" height="{k.h*k.S}" '
           f'fill="{kaavio.PITCH}" stroke="{kaavio.WHITE}" stroke-width="2"/>')
k.goal(9.5, 0, 7, vertical=False, big=True)
k.p(13, 0.9, "V", "MV")
k.cone(9, 9, "gate")
k.cone(17, 9, "gate")

# Jonot lähtevät päätyviivalta ja jatkuvat sen taakse: vasen joukkue punainen,
# oikea sininen. Jonon ensimmäinen heittää.
k.queue(5.5, 0, "A", 3, dx=0, dy=-1.6)
k.ball(6.6, 0.6)
k.queue(20.5, 0, "B", 3, dx=0, dy=-1.6)

# Vuoro: puskija on lähtenyt jonosta ja kiertää oman kartionsa.
k.p(11.0, 6.0, "A")
runline([(6.0, 1.0), (8.4, 9.6), (9.7, 9.6), (10.7, 6.9)])    # 1. kartion kierto
k.arrow(6.2, 1.2, 10.3, 5.6, "throw")                         # 2. heitto omasta jonosta
k.arrow(11.0, 5.2, 12.0, 0.3, "shot")                         # 3. pusku maaliin
k.arrow(11.9, 6.4, 13.4, 1.9, "run")                          # 4. puskija maalivahdiksi
runline([(14.0, 1.4), (19.1, 1.4), (19.1, -3.4)])            # 5. maalivahti oman jonon perälle
nro(6.4, 6.0, 1)
nro(8.6, 2.6, 2)
nro(10.6, 2.8, 3)
nro(13.9, 4.4, 4)
nro(17.0, 2.3, 5)

# Leveyden mittanuoli jonojen yläpuolelle, pituuden mittanuoli tavalliseen paikkaan.
n = len(k.el)
k.MT -= LISA * k.S
k.dim()
k.MT += LISA * k.S
ylä = k.el[n:n + 3]
del k.el[n:]
k.dim()
k.el[n:n + 3] = ylä
k.save(str(TAMA / "kaavio.svg"),
       [("A", "joukkue 1"), ("B", "joukkue 2"), ("V", "maalivahti"),
        ("throw", "heitto"), ("shot", "pusku"), ("run", "juoksu")],
       png="--png" in sys.argv)
