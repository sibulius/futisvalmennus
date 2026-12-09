"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

# Pituus 14 m (iso maali vasemmalla, sivurajojen kartiomaalit oikealla), leveys 12 m.
k = Kaavio(14, 12, "Kahden maalin puolustaminen 1v1")
for x, y in [(0, 0), (14, 0), (0, 12), (14, 12)]:
    k.cone(x, y, "corner")
k.goal(0, 3.5, 5, big=True)                           # iso maali
k.cone_gate(11.5, 0, 3, vertical=False)               # kartiomaali ylärajalla
k.cone_gate(11.5, 12, 3, vertical=False)              # kartiomaali alarajalla
k.p(1.2, 2.6, "A", "H"); k.ball(2.3, 3.0)             # hyökkääjä pallon kanssa
k.p(-1.4, 2.2, "A"); k.ball(-1.4, 1.0)                # hyökkääjien jono palloineen
k.p(13.0, 6.0, "B", "P")                              # puolustaja päädyn keskellä
k.p(16.0, 5.1, "B"); k.p(16.0, 6.9, "B")              # puolustajien jono päädyn takana
k.arrow(2.8, 3.4, 6.4, 5.4, "drib")                   # hyökkäys kohti maaleja
k.arrow(12.4, 6.0, 9.0, 6.0, "run")                   # puolustaja vastaan
k.arrow(7.2, 6.0, 11.5, 11.6, "drib")                 # auki jäävän kartiomaalin läpi
k.text(11.5, -0.8, "kartiomaali", 10)
k.text(11.5, 13.4, "kartiomaali", 10)
k.p(5.5, 13.4, "K"); k.balls(6.9, 13.4, 2)            # valmentaja sivurajalla palloineen
k.dim("14 m", "12 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "hyökkääjät"), ("B", "puolustajat"), ("K", "valmentaja"),
        ("drib", "kuljetus"), ("run", "juoksu")],
       png="--png" in sys.argv)
