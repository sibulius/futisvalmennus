"""Piirtää tämän harjoitteen kaavion: python harjoitteet/<tunniste>/piirra_kaavio.py [--png]"""
import sys
from pathlib import Path

TAMA = Path(__file__).resolve().parent
sys.path.insert(0, str(TAMA.parents[1] / "tools"))
import kaavio  # noqa: E402
from kaavio import Kaavio  # noqa: E402

kaavio.CONE["line"] = kaavio.CONE["line"][:2] + ("maalintekoalueen kartio",)

# Alue 20 × 15 m, iso maali oikeassa päädyssä. Joukkueiden jonot maalin
# molemmin puolin päätyrajan takana (punaiset ylhäällä, siniset alhaalla).
# Jonon ensimmäinen on seuraava laukoja ilman palloa, toinen syöttää.
# Laukoja lähtee jonosta, kiertää maalintekoalueen takaa ja tulee alueelle
# sen takareunan kautta. Punaisten suoritus nuolin; maalissa on sinisten
# edellinen laukoja.
k = Kaavio(20, 15, "Laukaisukisa syötöstä", scale=1.2)
k.goal(20, 5, 5, big=True)
for x, y in ((11, 4.5), (15, 4.5), (11, 10.5), (15, 10.5)):
    k.cone(x, y, kind="line")                          # maalintekoalue
k.p(19.1, 7.5, "B", "MV")                              # maalissa sinisten edellinen laukoja
k.p(21.4, 3.6, "A", "L"); k.p(21.4, 2.0, "A", "S")    # punainen jono maalin vieressä
k.queue(21.4, 0.4, "A", n=2, dy=-1.6, dx=0.0)
for y in (2.0, 0.4, -1.2): k.ball(20.4, y - 0.2)       # ensimmäisellä ei palloa
k.queue(21.4, 11.4, "B", n=4, dy=1.6, dx=0.0)          # sininen jono maalin toisella puolella
for y in (13.0, 14.6, 16.2): k.ball(20.4, y + 0.2)     # seuraava laukoja odottaa ilman palloa
# juoksu: jonosta maalintekoalueen taakse ja alueelle takareunan kautta
P = lambda x, y: f"{k.X(x)},{k.Y(y)}"
k.el.append(f'<path d="M{P(20.4, 3.4)} C{P(15, 2.4)} {P(9.0, 2.4)} {P(9.2, 6.4)} '
            f'Q{P(9.4, 7.8)} {P(12.0, 7.6)}" fill="none" stroke="#111111" '
            f'stroke-width="2.5" marker-end="url(#ah-run)"/>')
k.arrow(20.2, 2.4, 13.0, 7.0, "pass")                  # syöttö jonosta alueelle
k.arrow(13.4, 7.8, 19.6, 8.8, "shot")                  # suoralaukaus
k.dim("n. 20 m", "n. 15 m")
k.save(str(TAMA / "kaavio.svg"),
       [("A", "punaiset"), ("B", "siniset"), ("pass", "syöttö"),
        ("run", "juoksu"), ("shot", "laukaus")],
       png="--png" in sys.argv)
