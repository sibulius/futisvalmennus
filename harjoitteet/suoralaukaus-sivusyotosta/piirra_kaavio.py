"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio  # noqa: E402

kaavio.CONE["gate"] = kaavio.CONE["gate"][:2] + ("lähtökartio",)

# Alue 10 × 8 m; hyökkäys oikealle, pikkumaali oikeassa päädyssä.
k = Kaavio(10, 8, "Suoralaukaus sivusyötöstä", scale=1.6)
k.goal(10, 4.0, 2)                                     # pikkumaali (2 m)
k.cone(2.6, 5.0, kind="gate")                          # laukojan lähtökartio
k.p(3.2, 5.0, "A", "L")                                # laukoja
k.queue(6.8, 0.7, "C", n=3, dx=-1.2, label="S")        # syöttäjät alueen sivulla
k.ball(7.4, 1.3); k.balls(2.6, 0.5, n=2)
k.arrow(3.7, 4.8, 5.1, 4.2, "run")                     # laukoja lähtee syötön hetkellä
k.arrow(7.2, 1.8, 5.6, 3.7, "pass")                    # syöttö juoksun eteen
k.arrow(5.7, 4.2, 9.8, 4.9, "shot")                    # suoralaukaus pikkumaaliin
k.arrow(6.3, 1.4, 3.3, 4.4, "run")                     # syöttäjä siirtyy laukojaksi
k.dim("n. 10 m", "n. 8 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "laukoja"), ("C", "syöttäjät"), ("pass", "syöttö"),
        ("run", "juoksu"), ("shot", "laukaus")],
       png="--png" in sys.argv)
