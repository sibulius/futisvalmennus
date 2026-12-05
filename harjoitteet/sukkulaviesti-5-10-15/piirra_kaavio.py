"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

W, L, H = 15, 4, 11                            # kaksi rinnakkaista 15 × 4 m kaistaa, väli 3 m
KAISTAT = [(0, "A"), (7, "B")]                 # kaistan yläreuna ja joukkue

k = Kaavio(W, H, "Sukkulaviesti 5–10–15")
k.gap(-0.15, L, W + 0.3, H - 2 * L)            # kaistojen väli
for y in (L, H - L):
    k.line(0, y, W, y)
for y0, _ in KAISTAT:
    for x in (0, 5, 10, 15):                   # viivat merkitään kartiopareilla
        k.line(x, y0, x, y0 + L, dashed=True)
        k.cone(x, y0, "line")
        k.cone(x, y0 + L, "line")
for x in (5, 10, 15):
    k.text(x, H + 1.1, f"{x} m", size=12)

# punainen joukkue: pelaaja vie pallot yksi kerrallaan viivojen taakse
y0 = 0
k.queue(-1.0, y0 + L / 2, "A", 3, dx=-1.7)
for y, x in [(0.9, 5), (2.0, 10), (3.1, 15)]:
    k.arrow(0.4, y, x + 0.2, y, "drib")
    k.ball(x + 0.8, y)

# sininen joukkue: seuraava pelaaja hakee pallot takaisin lähtöpaikkaan
y0 = 7
k.queue(-1.0, y0 + L / 2, "B", 3, dx=-1.7)
for y, x in [(0.9, 5), (2.0, 10), (3.1, 15)]:
    k.ball(x + 0.8, y0 + y)
    k.arrow(x + 0.2, y0 + y, 0.4, y0 + y, "drib")
k.dim(label_h="4 + 3 + 4 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "joukkue 1 (vie pallot)"), ("B", "joukkue 2 (hakee pallot)"), ("drib", "kuljetus")],
       png="--png" in sys.argv)
