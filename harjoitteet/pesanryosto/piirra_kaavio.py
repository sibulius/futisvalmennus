"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
from kaavio import Kaavio  # noqa: E402

# Alue 30 × 20 m, keskiviiva 15 m kohdalla; punaisten puolisko vasemmalla, sinisten oikealla.
k = Kaavio(30, 20, "Pesänryöstö")
for x, y in [(0, 0), (30, 0), (0, 20), (30, 20), (15, 0), (15, 20)]:
    k.cone(x, y, "corner")
k.line(15, 0, 15, 20, dashed=True)
# pesät 5 × 5 m päädyissä
k.zone(0, 7.5, 5, 5)
k.zone(25, 7.5, 5, 5)
for x, y in [(0, 7.5), (5, 7.5), (0, 12.5), (5, 12.5), (25, 7.5), (30, 7.5), (25, 12.5), (30, 12.5)]:
    k.cone(x, y, "line")
k.balls(1.5, 9.0, 3); k.balls(1.5, 11.0, 3)          # punaisten pesä
k.balls(26.5, 9.0, 3); k.balls(26.5, 11.0, 3)        # sinisten pesä
# punainen ryöstäjä juoksee sinisten pesään, sininen vartija jahtaa
k.p(17.0, 4.0, "A"); k.arrow(17.8, 4.6, 24.6, 8.0, "run")
k.p(21.5, 1.8, "B"); k.arrow(21.0, 2.6, 20.6, 4.6, "run")
# punainen kuljettaa ryöstetyn pallon omaan pesäänsä (ei voi hipata)
k.p(19.0, 15.0, "A"); k.ball(18.0, 15.0)
k.arrow(17.4, 15.0, 5.6, 12.0, "drib")
# punainen vanki istuu sinisten alueella, toinen punainen tulee pelastamaan
k.p(23.0, 17.5, "A", "V")
k.p(12.0, 18.0, "A"); k.arrow(12.8, 18.0, 21.8, 17.6, "run")
k.p(26.0, 15.5, "B")
# sininen ryöstäjä punaisten alueella, punainen vartija
k.p(13.0, 6.0, "B"); k.arrow(12.2, 6.6, 5.6, 8.6, "run")
k.p(8.0, 4.0, "A"); k.arrow(8.4, 4.8, 9.2, 6.6, "run")
k.p(6.5, 17.0, "A")
k.p(20.0, 10.5, "B")
k.dim("30 m", "20 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "punainen joukkue (V = vanki)"), ("B", "sininen joukkue"),
        ("run", "juoksu"), ("drib", "kuljetus")],
       png="--png" in sys.argv)
