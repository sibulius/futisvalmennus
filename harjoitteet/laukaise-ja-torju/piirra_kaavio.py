"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio  # noqa: E402

kaavio.CONE["gate"] = kaavio.CONE["gate"][:2] + ("keskiviivan kartio",)

# Alue 20 × 15 m, isot maalit vastakkain. Punaiset puolustavat vasenta maalia,
# keltaiset oikeaa. Jonot oman maalin vieressä päätyrajan takana, jokaisella
# pallo. Kumpikin joukkue laukoo omalta puoliskoltaan.
k = Kaavio(20, 15, "Laukaise ja torju", scale=1.2)
k.goal(0, 5, 5, big=True)
k.goal(20, 5, 5, big=True)
k.cone(10, 0); k.cone(10, 15)                          # keskiviivan kartiot
k.line(10, 0, 10, 15, dashed=True)
k.p(0.9, 7.5, "A", "MV")                               # punaisten maalivahti
k.p(19.1, 7.5, "C", "MV")                              # keltaisten maalivahti
k.queue(-1.8, 14.6, "A", n=3, dy=-1.6, dx=0.0)  # jonon kärki kauimpana maalista                   # punaisten jono oman maalin vieressä
for y in (14.6, 13.0, 11.4): k.ball(-0.6, y + 0.4)        # jokaisella pallo
k.queue(21.8, 0.4, "C", n=3, dy=1.6, dx=0.0)                 # keltaisten jono oman maalin vieressä
for y in (0.4, 2.0, 3.6): k.ball(20.6, y - 0.4)
k.p(6.6, 10.2, "A", "L")                               # punainen laukoja
k.ball(7.4, 10.0)
k.arrow(-0.6, 14.4, 5.9, 10.8, "drib")                  # kuljetus kasalta kentälle
k.arrow(7.8, 9.8, 19.0, 6.0, "shot")                   # laukaus keltaisten maaliin
k.arrow(6.2, 9.4, 1.6, 7.9, "run")                     # laukoja omaan maaliin
k.arrow(0.5, 8.5, -1.3, 10.4, "run")                    # maalivahti jonon perälle
k.dim("n. 20 m", "n. 15 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "punaiset"), ("C", "keltaiset"), ("drib", "kuljetus"),
        ("run", "juoksu"), ("shot", "laukaus")],
       png="--png" in sys.argv)
