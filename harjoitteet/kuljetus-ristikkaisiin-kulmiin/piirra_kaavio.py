"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

# Alue 27 × 21 m; keskellä 15 × 15 m:n neliö, kahden pelaajan jono jokaisessa kulmassa.
# Jokaisesta kulmasta lähtee yksi pelaaja yhtä aikaa, ja kuljetukset risteävät keskellä.
O = 6  # neliön vasemman reunan x


def X(x):
    return O + x


k = Kaavio(27, 21, "Kuljetus ristikkäisiin kulmiin")
for x, y in [(0, 3), (15, 3), (0, 18), (15, 18)]:
    k.cone(X(x), y, "corner")
k.text(X(7.5), 2.2, "15 m")
k.text(X(16.2), 10.9, "15 m", anchor="start")
# jokaisesta kulmasta yksi kuljettaa ristikkäiseen kulmaan, toinen odottaa kulmassa.
# Saman lävistäjän kuljetukset piirretään hieman sivuun toisistaan (oikealle kulkusuunnasta).
for cx, cy, sx, sy in [(0, 18, 1, -1), (15, 18, -1, -1), (0, 3, 1, 1), (15, 3, -1, 1)]:
    ox, oy = -sy * 0.55, sx * 0.55                                               # sivusiirto
    k.p(X(cx - 1.1 * sx), cy - 1.1 * sy, "A")                                    # odottaja
    k.p(X(cx + 2.2 * sx + ox), cy + 2.2 * sy + oy, "A")                          # kuljettaja
    k.ball(X(cx + 3.0 * sx + ox), cy + 3.0 * sy + oy)
    k.arrow(X(cx + 3.6 * sx + ox), cy + 3.6 * sy + oy,
            X(cx + 12.4 * sx + ox), cy + 12.4 * sy + oy, "drib")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaajat"), ("drib", "kuljetus")],
       png="--png" in sys.argv)
