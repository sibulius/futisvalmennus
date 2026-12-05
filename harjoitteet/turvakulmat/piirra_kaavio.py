"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

# Alue 20 × 20 m, kulmissa 3 × 3 m:n turva-alueet.
k = Kaavio(20, 20, "Turvakulmat")
for x, y in [(0, 0), (20, 0), (0, 20), (20, 20)]:
    k.cone(x, y, "corner")
for x, y in [(0, 0), (17, 0), (0, 17), (17, 17)]:
    k.zone(x, y, 3, 3, dashed=True)
    for cx, cy in [(3, 0), (0, 3), (3, 3)]:
        k.cone(x + (cx if x == 0 else 3 - cx), y + (cy if y == 0 else 3 - cy), "line")
# pallollinen pakenee turva-alueelle, prässääjä vaihtaa kohdetta
k.p(15.5, 4.0, "A"); k.ball(15.0, 5.1)
k.arrow(16.2, 3.2, 18.4, 1.6, "drib")
k.p(13.0, 6.0, "B"); k.arrow(12.6, 6.8, 9.8, 9.8, "run")
# prässääjä painostaa pallollista
k.p(9.0, 11.5, "A"); k.ball(9.9, 12.2)
k.arrow(9.4, 12.6, 12.0, 15.2, "drib")
k.p(6.8, 13.6, "B"); k.arrow(7.6, 13.6, 8.6, 13.0, "run")
# muut
k.p(4.5, 5.0, "A"); k.ball(5.5, 5.4)
k.p(2.0, 8.0, "B"); k.arrow(2.6, 7.4, 3.8, 6.0, "run")
k.p(15.5, 14.0, "A"); k.ball(16.4, 14.6)
k.p(1.5, 18.5, "A"); k.ball(2.4, 18.2)
k.p(11.0, 2.0, "A"); k.ball(11.9, 2.6)
k.p(17.5, 11.0, "B")
k.p(5.0, 15.5, "B")
k.p(9.5, 6.0, "B")
k.dim("20 m", "20 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pallolliset"), ("B", "pallottomat"),
        ("drib", "kuljetus"), ("run", "juoksu")],
       png="--png" in sys.argv)
