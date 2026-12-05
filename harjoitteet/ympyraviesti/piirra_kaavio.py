"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

W, H = 55, 5                                   # kapea alue, kierros kulmakartioiden ulkopuolelta 120 m
LX = 10                                        # lähtö- ja vaihtoviiva

k = Kaavio(W, H, "Ympyräviesti", scale=1.0)
for x, y in [(0, 0), (W, 0), (0, H), (W, H)]:  # kierretään kulmakartioiden ulkopuolelta
    k.cone(x, y, "corner")
k.line(LX, 0.5, LX, H + 2.5, color="#fde047", width=3)   # lähtö- ja vaihtoviiva
k.queue(LX - 1.6, 1.2, "A", 3, dx=-2.7)        # joukkueet jonoissa vaihtoviivan takana alueen sisällä
k.queue(LX - 1.6, 3.8, "B", 3, dx=-2.7)

# kierros vastapäivään kulmien ulkopuolelta
k.p(LX + 14, H + 1.3, "A")
k.arrow(LX + 15.8, H + 1.3, W - 1.0, H + 1.3, "run")
k.arrow(W + 1.3, H - 0.6, W + 1.3, 0.6, "run")
k.arrow(W - 1.0, -1.3, 1.0, -1.3, "run")
k.p(42, -1.3, "B")
k.arrow(-1.3, 0.6, -1.3, H - 0.6, "run")
k.arrow(1.0, H + 1.3, LX - 0.6, H + 1.3, "run")
k.dim()
k.save(str(TAMA / "kaavio.svg"),
       [("A", "joukkue 1"), ("B", "joukkue 2"), ("run", "juoksu")],
       png="--png" in sys.argv)
