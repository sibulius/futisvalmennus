"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

# Alue 27 × 21 m; keskellä 15 × 15 m:n neliö, kahden pelaajan jono jokaisessa kulmassa.
# Pallo on vasemmassa ala- ja oikeassa yläkulmassa (toisessa kummastakin ristikkäisestä
# parista). Kaavio numeroi yhden kierron vasemman alakulman ja oikean yläkulman välillä.
O = 6  # neliön vasemman reunan x


def X(x):
    return O + x


def nro(x, y, n):
    """Järjestysnumero nuolen viereen."""
    cx, cy = k.X(X(x)), k.Y(y)
    k.el.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#111111" stroke="#ffffff" stroke-width="1.5"/>')
    k.el.append(f'<text x="{cx}" y="{cy+4.5}" font-size="13" font-weight="700" text-anchor="middle" fill="#ffffff" font-family="Arial">{n}</text>')


k = Kaavio(27, 21, "Avoin vastaanotto ristikkäisistä kulmista")
for x, y in [(0, 3), (15, 3), (0, 18), (15, 18)]:
    k.cone(X(x), y, "corner")
k.text(X(7.5), 2.2, "15 m")
k.text(X(16.2), 10.9, "15 m", anchor="start")

# Jonot kulman takana lävistäjän jatkeella. Palloton kulma on jo lähettänyt
# pelaajansa alueelle, joten siellä odottaa yksi.
JONOT = {(0, 18): (-1, 1, 2), (15, 18): (1, 1, 2), (0, 3): (-1, -1, 1), (15, 3): (1, -1, 1)}
for (cx, cy), (sx, sy, n) in JONOT.items():
    for t in (1.1, 2.4)[:n]:
        k.p(X(cx + t * sx), cy + t * sy, "A")
# pallot kulmissa, joista syötetään
k.ball(X(0.9), 18.6)
k.ball(X(14.1), 18.6)

# Kierto (numeroitu): oikean yläkulman pelaaja liikkuu alueelle, saa syötön
# vasemmasta alakulmasta, syöttää omaan kulmaansa ja juoksee vasempaan alakulmaan.
k.arrow(X(13.6), 3.6, X(11.4), 8.0, "run")          # 1. liike alueelle ja pyyntö
k.p(X(11.2), 9.0, "A")
k.arrow(X(1.0), 17.4, X(10.3), 9.6, "pass")         # 2. syöttö jalkaan
k.arrow(X(11.9), 8.4, X(15.3), 3.9, "pass")         # 3. syöttö omaan kulmaan
k.arrow(X(11.4), 10.2, X(1.8), 18.4, "run")         # 4. juoksu kulmaan, josta pallo tuli
nro(11.6, 5.2, 1)
nro(5.0, 12.2, 2)
nro(14.6, 6.4, 3)
nro(6.0, 15.6, 4)

# Toinen ristikkäinen pari (pallo oikeassa alakulmassa) toimii samaan aikaan.
k.arrow(X(1.4), 3.6, X(3.6), 8.0, "run")
k.p(X(3.8), 9.0, "A")
k.arrow(X(14.0), 17.4, X(4.7), 9.6, "pass")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaajat"), ("pass", "syöttö"), ("run", "juoksu")],
       png="--png" in sys.argv)
