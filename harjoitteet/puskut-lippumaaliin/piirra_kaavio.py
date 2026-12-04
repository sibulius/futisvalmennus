"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio, YELLOW_LINE  # noqa: E402

# Heitolle oma nuolityyli (keltainen pisteviiva), jotta se erottuu syötöstä.
kaavio.ARROW["throw"] = (YELLOW_LINE, "3,5", 2.5)

# Alue 24 × 10 m; lippumaali (4 m) keskellä, jonot vastakkaisilla puolilla
# 5–6 m:n päässä maalista; heittopaikat maalin vieressä. Kaavio numeroi yhden vuoron vasemmasta jonosta.
GX, GY, GW = 12, 5, 4   # maalin keskikohta ja leveys


def nro(x, y, n):
    """Järjestysnumero nuolen viereen."""
    cx, cy = k.X(x), k.Y(y)
    k.el.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#111111" stroke="#ffffff" stroke-width="1.5"/>')
    k.el.append(f'<text x="{cx}" y="{cy+4.5}" font-size="13" font-weight="700" text-anchor="middle" fill="#ffffff" font-family="Arial">{n}</text>')


k = Kaavio(24, 10, "Puskut lippumaaliin")
k.cone_gate(GX, GY, GW)
k.p(GX, GY, "V", "MV")
k.queue(6.5, GY, "A", 3, dx=-2.2)
k.queue(17.5, GY, "A", 3, dx=2.2)

# Heittopaikat maalin vieressä palloineen, yksi kummallekin jonolle. Vasemmalla
# heittää edellinen maalivahti; oikea heittopaikka odottaa nykyistä maalivahtia.
k.p(10.3, 1.4, "C")
k.balls(11.6, 0.9, 2)
k.balls(12.9, 9.1, 2)

k.arrow(9.8, 1.9, 7.2, 4.2, "throw")             # 1. heitto jonon ensimmäiselle
k.arrow(7.1, 5.2, 11.2, 5.6, "shot")               # 2. pusku maalia kohti
k.arrow(6.6, 6.0, 11.2, 6.6, "run")                # 3. puskija maalivahdiksi
k.arrow(12.6, 5.9, 13.7, 8.3, "run")              # 4. maalivahti heittäjäksi omalle joukkueelle
k.arrow(9.6, 1.0, 0.9, 4.3, "run")                # 5. heittäjä heiton jälkeen oman jonon perälle
nro(7.8, 2.6, 1)
nro(9.2, 4.4, 2)
nro(8.6, 7.2, 3)
nro(14.6, 6.6, 4)
nro(5.0, 1.9, 5)

k.dim()
k.save(str(TAMA / "kaavio.svg"),
       [("A", "pelaajat"), ("V", "maalivahti"), ("C", "heittäjä"),
        ("throw", "heitto"), ("shot", "pusku"), ("run", "juoksu")],
       png="--png" in sys.argv)
