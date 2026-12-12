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
k.p(1.6, 4.2, "A", "H")                               # hyökkääjä ison maalin edessä
k.p(-1.4, 2.2, "A"); k.p(-1.4, 0.4, "A")              # hyökkääjien jono maalin vieressä
k.p(13.0, 6.0, "B", "P"); k.ball(12.2, 6.9)           # puolustaja pallon kanssa päädyn keskellä
k.p(16.0, 5.1, "B"); k.ball(16.9, 5.1)                # puolustajien jono palloineen
k.p(16.0, 6.9, "B"); k.ball(16.9, 6.9)
k.arrow(11.8, 6.7, 2.6, 4.5, "pass")                  # 1. syöttö hyökkääjälle
k.arrow(12.6, 5.3, 8.6, 5.0, "run")                   # 2. spurtti prässäämään
k.arrow(2.6, 3.6, 6.4, 2.6, "drib")                   # 3. hyökkäys kohti kartiomaalia
k.text(11.5, -0.8, "kartiomaali", 10)
k.text(11.5, 13.4, "kartiomaali", 10)
k.p(5.5, 13.4, "K"); k.balls(6.9, 13.4, 2)            # valmentaja sivurajalla palloineen
k.dim("14 m", "12 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "hyökkääjät"), ("B", "puolustajat"), ("K", "valmentaja"),
        ("pass", "syöttö"), ("drib", "kuljetus"), ("run", "juoksu")],
       png="--png" in sys.argv)
