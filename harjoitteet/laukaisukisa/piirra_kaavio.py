"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio  # noqa: E402

kaavio.CONE["gate"] = kaavio.CONE["gate"][:2] + ("keskiviivan kartio",)

# Alue 20 × 15 m, isot maalit vastakkain, maalivahdit maaleissa. Jonot alkavat
# tolpan vierestä päätyrajan takaa maalien eri puolilla, jokaisella pallo.
# Valmentajan merkistä kummankin jonon ensimmäinen kuljettaa vastakkaiseen
# maaliin ja laukoo keskiviivan jälkeen.
k = Kaavio(20, 15, "Laukaisukisa", scale=1.2)
k.goal(0, 5, 5, big=True)
k.goal(20, 5, 5, big=True)
k.cone(10, 0); k.cone(10, 15)                          # keskiviivan kartiot
k.line(10, 0, 10, 15, dashed=True)
k.p(0.9, 7.5, "V", "MV")
k.p(19.1, 7.5, "V", "MV")
k.p(12.0, 16.6, "K")                                   # valmentaja antaa merkin
k.queue(-1.2, 11.0, "A", n=3, dy=1.6, dx=0.0)          # punainen jono, kärki tolpan vieressä
for y in (11.0, 12.6, 14.2): k.ball(-0.1, y + 0.4)     # jokaisella pallo
k.queue(21.2, 4.0, "C", n=3, dy=-1.6, dx=0.0)           # keltainen jono
for y in (4.0, 2.4, 0.8): k.ball(20.1, y - 0.4)
k.p(12.6, 10.8, "A"); k.ball(13.4, 10.4)               # punainen kuljettaja
k.p(7.4, 4.2, "C"); k.ball(6.6, 4.6)                   # keltainen kuljettaja
k.arrow(0.4, 11.6, 11.8, 11.0, "drib")                # kuljetus vauhdilla
k.arrow(19.6, 3.4, 8.2, 4.0, "drib")
k.arrow(13.9, 10.1, 19.0, 8.6, "shot")                 # laukaus keskiviivan jälkeen
k.arrow(6.1, 5.0, 1.0, 6.2, "shot")
k.dim("n. 20 m", "n. 15 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "jono 1"), ("C", "jono 2"), ("V", "maalivahdit"), ("K", "valmentaja"),
        ("drib", "kuljetus"), ("shot", "laukaus")],
       png="--png" in sys.argv)
