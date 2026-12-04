"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio, YELLOW_LINE  # noqa: E402

# Heitolle oma nuolityyli (keltainen pisteviiva), jotta se erottuu syötöstä.
kaavio.ARROW["throw"] = (YELLOW_LINE, "3,5", 2.5)

# Alue 24 × 18 m; keskellä 12 × 12 m:n neliö, kahden pelaajan jono jokaisessa kulmassa.
# Pallo on vasemmassa ala- ja oikeassa alakulmassa (toisessa kummastakin ristikkäisestä
# parista). Kaavio numeroi yhden kierron vasemman alakulman ja oikean yläkulman välillä.
O = 6   # neliön vasemman reunan x
T = 3   # neliön yläreunan y
S = 12  # neliön sivu


def X(x):
    return O + x


def nro(x, y, n):
    """Järjestysnumero nuolen viereen."""
    cx, cy = k.X(X(x)), k.Y(y)
    k.el.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#111111" stroke="#ffffff" stroke-width="1.5"/>')
    k.el.append(f'<text x="{cx}" y="{cy+4.5}" font-size="13" font-weight="700" text-anchor="middle" fill="#ffffff" font-family="Arial">{n}</text>')


k = Kaavio(24, 18, "Heiton haltuunotto ristikkäisistä kulmista")
B = T + S  # alareunan y
for x, y in [(0, T), (S, T), (0, B), (S, B)]:
    k.cone(X(x), y, "corner")
k.text(X(S / 2), T - 0.8, f"{S} m")
k.text(X(S + 1.2), T + S / 2, f"{S} m", anchor="start")

# Jonot kulman takana lävistäjän jatkeella. Palloton kulma on jo lähettänyt
# pelaajansa alueelle, joten siellä odottaa yksi.
JONOT = {(0, B): (-1, 1, 2), (S, B): (1, 1, 2), (0, T): (-1, -1, 1), (S, T): (1, -1, 1)}
for (cx, cy), (sx, sy, n) in JONOT.items():
    for t in (1.1, 2.4)[:n]:
        k.p(X(cx + t * sx), cy + t * sy, "A")
# Heittäjät pitävät palloa käsissään (pallo pelaajan vieressä).
k.ball(X(-1.8), B + 0.3)
k.ball(X(S + 1.8), B + 0.3)

# Kierto (numeroitu): oikean yläkulman pelaaja liikkuu alueelle, saa heiton
# vasemmasta alakulmasta, ottaa pallon haltuun, syöttää omaan kulmaansa ja juoksee
# ristikkäiseen kulmaan (heittäjän kulmaan).
R = (8.0, 7.6)  # vastaanottajan paikka
k.arrow(X(10.8), 3.6, X(8.3), 6.6, "run")           # 1. liike alueelle
k.p(X(R[0]), R[1], "A")
k.arrow(X(0.6), B - 0.9, X(7.2), 8.3, "throw")      # 2. heitto ilmassa
k.arrow(X(8.7), 7.0, X(S + 0.3), T + 0.7, "pass")   # 3. haltuunotto ja syöttö omaan kulmaan
k.arrow(X(8.3), 8.8, X(1.3), B + 0.4, "run")        # 4. juoksu ristikkäiseen kulmaan
nro(8.7, 4.4, 1)
nro(3.0, 10.6, 2)
nro(11.6, 6.4, 3)
nro(5.4, 13.4, 4)

# Toinen ristikkäinen pari (pallo oikeassa alakulmassa) toimii samaan aikaan.
k.arrow(X(1.2), 3.6, X(3.7), 6.6, "run")
k.p(X(S - R[0]), R[1], "A")
k.arrow(X(S - 0.6), B - 0.9, X(S - 7.2), 8.3, "throw")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaajat"), ("throw", "heitto"), ("pass", "syöttö"), ("run", "juoksu")],
       png="--png" in sys.argv)
