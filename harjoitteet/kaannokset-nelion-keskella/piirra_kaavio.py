"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

# Alue 27 × 21 m; keskellä 15 × 15 m:n neliö ja sen keskellä 4 × 4 m:n kääntöruutu.
# Jokaisesta kulmasta lähtee yksi pelaaja yhtä aikaa kääntöruudun läpi sen kauempaan kulmaan,
# kääntyy siellä ja palaa omaan kulmaansa.
O = 6  # neliön vasemman reunan x


def X(x):
    return O + x


k = Kaavio(27, 21, "Käännökset neliön keskellä")
for x, y in [(0, 3), (15, 3), (0, 18), (15, 18)]:
    k.cone(X(x), y, "corner")
for x, y in [(5.5, 8.5), (9.5, 8.5), (5.5, 12.5), (9.5, 12.5)]:
    k.cone(X(x), y, "line")
k.text(X(7.5), 2.2, "15 m")
k.text(X(16.2), 10.9, "15 m", anchor="start")
# Kulku piirretään vain vasemmasta alakulmasta, jotta keskusta pysyy selkeänä.
# kuljetus kääntöruudun kauempaan kulmaan (oikealla puolella kulkusuuntaa), paluu toista puolta pitkin
for cx, cy, sx, sy in [(0, 18, 1, -1), (15, 18, -1, -1), (0, 3, 1, 1), (15, 3, -1, 1)]:
    ox, oy = -sy * 0.75, sx * 0.75                                                 # sivusiirto
    k.p(X(cx - 1.1 * sx), cy - 1.1 * sy, "A")                                    # odottaja
    k.p(X(cx + 1.6 * sx + ox), cy + 1.6 * sy + oy, "A")                          # kuljettaja
    k.ball(X(cx + 2.4 * sx + ox), cy + 2.4 * sy + oy)
    if (cx, cy) != (0, 18):
        continue                                                                 # nuolet vain yhdestä kulmasta
    k.arrow(X(cx + 3.0 * sx + ox), cy + 3.0 * sy + oy,
            X(cx + 9.1 * sx + ox), cy + 9.1 * sy + oy, "drib")                   # kuljetus kauemmalle kartiolle
    k.arrow(X(cx + 9.1 * sx - ox), cy + 9.1 * sy - oy,
            X(cx + 1.4 * sx - ox), cy + 1.4 * sy - oy, "drib")                   # käännöksen jälkeen takaisin
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaajat"), ("drib", "kuljetus")],
       png="--png" in sys.argv)
