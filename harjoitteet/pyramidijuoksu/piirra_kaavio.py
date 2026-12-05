"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

W, H = 15, 8                                   # kaksi rajaa 15 m:n päässä toisistaan

k = Kaavio(W, H, "Pyramidijuoksu")
for x in (0, W):                               # rajat merkitään kartioilla
    k.line(x, 0, x, H, dashed=True)
    for y in (0, H):
        k.cone(x, y, "line")

for i, y in enumerate((1.0, 3.0, 5.0, 7.0)):   # pelaajat rinnakkain, jokainen omalla linjallaan
    k.p(-1.4, y, "A")
    k.arrow(0.4, y - 0.3, W - 0.4, y - 0.3, "run")
    k.arrow(W - 0.4, y + 0.3, 0.4, y + 0.3, "run")
k.dim()
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaaja"), ("run", "juoksu rajalta rajalle")],
       png="--png" in sys.argv)
