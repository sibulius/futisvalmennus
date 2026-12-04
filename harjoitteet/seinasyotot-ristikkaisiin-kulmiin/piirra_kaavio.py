"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio, YELLOW_LINE  # noqa: E402

# Alue 27 × 21 m; keskellä 15 × 15 m:n neliö, kahden pelaajan jono jokaisessa kulmassa.
# Jokaisesta kulmasta lähtee yksi kuljettaja yhtä aikaa; kaavio näyttää yhden kierron.
O = 6  # neliön vasemman reunan x


def X(x):
    return O + x


def nro(x, y, n):
    """Järjestysnumero nuolen viereen."""
    cx, cy = k.X(X(x)), k.Y(y)
    k.el.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#111111" stroke="#ffffff" stroke-width="1.5"/>')
    k.el.append(f'<text x="{cx}" y="{cy+4.5}" font-size="13" font-weight="700" text-anchor="middle" fill="#ffffff" font-family="Arial">{n}</text>')



k = Kaavio(27, 21, "Seinäsyötöt ristikkäisiin kulmiin")
k.line(X(0), 18, X(15), 3, dashed=True, color=YELLOW_LINE, width=2)   # lävistäjä
k.text(X(3.4), 13.4, "lävistäjä", size=10, color=YELLOW_LINE, anchor="end")
for x, y in [(0, 3), (15, 3), (0, 18), (15, 18)]:
    k.cone(X(x), y, "corner")
k.text(X(7.5), 2.2, "15 m")
k.text(X(16.2), 10.9, "15 m", anchor="start")
# odottajat jokaisessa kulmassa
for cx, cy, sx, sy in [(0, 18, 1, -1), (15, 18, -1, -1), (0, 3, 1, 1), (15, 3, -1, 1)]:
    k.p(X(cx - 1.1 * sx), cy - 1.1 * sy, "A")
# Kuljetukset kulkevat hieman lävistäjän oikealla puolella (kulkusuuntaan), jotta
# vastakkaisista kulmista lähtevät eivät kulje samaa linjaa.
OFS = 1.0


def piste(cx, cy, sx, sy, t):
    """Kohta t m (kumpaakin akselia) kulmasta lävistäjällä, siirrettynä oikealle."""
    return X(cx + t * sx - sy * OFS), cy + t * sy + sx * OFS


# Yksi kierto vasemmasta alakulmasta: A = kuljettaja, B = oikean yläkulman odottaja.
# (Muista kulmista lähtevät kuljettajat jätetään pois selkeyden vuoksi.)
c = (0, 18, 1, -1)
k.p(*piste(*c, 1.6), "A")
k.ball(*piste(*c, 2.4))
k.arrow(*piste(*c, 3.0), X(9.0), 9.6, "drib")       # kuljetus lähelle ristikkäistä kulmaa
k.arrow(X(9.4), 9.0, X(14.8), 3.2, "pass")          # 1. syöttö kulmaan
k.arrow(X(9.8), 9.8, X(12.6), 9.8, "run")           # 2. A liikkuu viistosti sivummalle
k.arrow(X(15.4), 3.8, X(13.0), 9.0, "pass")         # 3. B palauttaa yhdellä kosketuksella
k.arrow(X(15.0), 2.4, X(10.8), 3.9, "run")          # 4. B siirtyy lävistäjän toiselle puolelle
k.arrow(X(12.8), 8.6, X(10.8), 4.6, "pass")         # 5. A syöttää yhdellä kosketuksella
k.arrow(X(10.2), 5.2, X(7.0), 7.4, "drib")          # 6. B jatkaa kohti vasenta alakulmaa
nro(10.2, 7.2, 1)
nro(11.2, 11.0, 2)
nro(15.2, 6.8, 3)
nro(12.6, 2.0, 4)
nro(11.9, 8.5, 5)
nro(7.6, 5.6, 6)
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaajat"), ("pass", "syöttö"), ("run", "juoksu"), ("drib", "kuljetus")],
       png="--png" in sys.argv)
