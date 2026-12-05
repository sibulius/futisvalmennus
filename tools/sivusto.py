#!/usr/bin/env python3
"""Generoi harjoitepankin verkkosivun (GitHub Pages) kansioon _site/.

Käyttö:
    python tools/sivusto.py            # build → _site/
    python tools/sivusto.py --serve    # build ja paikallinen palvelin (http://localhost:8000)

Riippuvuudet: pip install pyyaml markdown jinja2

Tietosuoja: sivulle julkaistaan VAIN sallitut tiedostot (SALLITUT) kansioista
harjoitteet/<tunniste>/ sekä sanasto.yml:n sisältö. Kansiot, joiden nimi alkaa
alaviivalla (esim. _malli), ohitetaan.
"""
import json
import os
import re
import shutil
import sys
from pathlib import Path

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

JUURI = Path(__file__).resolve().parent.parent
LAHDE = JUURI / "sivusto"
KOHDE = JUURI / "_site"
REPO = os.environ.get("GITHUB_REPOSITORY", "sibulius/futisvalmennus")
HAARA = "main"

# Ainoat harjoitekansioista julkaistavat tiedostot.
SALLITUT = ("harjoite.md", "variaatiot.md", "kaavio.svg")


# --- Lukeminen -------------------------------------------------------------
def jaa_frontmatter(teksti: str) -> tuple[dict, str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", teksti, re.S)
    if not m:
        raise ValueError("frontmatter puuttuu")
    return yaml.safe_load(m.group(1)) or {}, teksti[m.end():]


def md_html(teksti: str) -> str:
    # GitHub hyväksyy listan heti kappaleen perään ilman tyhjää riviä,
    # Python-Markdown ei: lisätään tyhjä rivi, jotta tulos vastaa GitHubia.
    teksti = re.sub(r"^([^\s\-*\d#>|][^\n]*)\n(?=(?:[-*] |\d+\. ))", r"\1\n\n", teksti, flags=re.M)
    return markdown.markdown(teksti, extensions=["extra", "sane_lists"])


def poista_h1(teksti: str) -> str:
    """Poistaa ensimmäisen # -otsikon (otsikko näytetään pohjassa)."""
    return re.sub(r"^\s*# [^\n]*\n", "", teksti, count=1)


def lue_harjoitteet(s: dict) -> list[dict]:
    harjoitteet = []
    for kansio in sorted((JUURI / "harjoitteet").iterdir()):
        if not kansio.is_dir() or kansio.name.startswith("_"):
            continue
        polku = kansio / "harjoite.md"
        if not polku.exists():
            continue
        fm, runko = jaa_frontmatter(polku.read_text(encoding="utf-8"))
        if fm.get("tunniste") != kansio.name:
            raise ValueError(f"{polku}: tunniste ei vastaa kansion nimeä")
        variaatiot = ""
        vp = kansio / "variaatiot.md"
        if vp.exists():
            # Variaatiot sivun alaosioksi: h1 pois, otsikot tasoa alemmas.
            v = poista_h1(vp.read_text(encoding="utf-8"))
            v = re.sub(r"^(#{2,5}) ", r"#\1 ", v, flags=re.M)
            variaatiot = md_html(v)
        harjoitteet.append({
            **fm,
            "kansio": kansio,
            "runko_html": md_html(poista_h1(runko)),
            "variaatiot_html": variaatiot,
            "kaavio": (kansio / "kaavio.svg").exists(),
        })
    return harjoitteet


# --- Sanaston nimet --------------------------------------------------------
class Sanasto:
    def __init__(self, s: dict):
        self.s = s
        self.vaiheet = s["vaiheet"]
        self.alavaiheet = {}            # avain -> (vaihe, tiedot)
        for va, vt in self.vaiheet.items():
            for aa, at in vt["alavaiheet"].items():
                self.alavaiheet[aa] = (va, at)
        self.ryhmat = s.get("vaiheryhmat") or {"pelin_vaiheet": {"nimi": "Pelin vaiheet"}}
        r = s["pelin_keskus"]["roolit"]
        self.roolit = {**r["hyokkaaminen"], **r["puolustaminen"]}
        self.peliteot = {tk: tt for ryhma in (s.get("peliteot") or {}).values()
                         for tk, tt in ryhma["teot"].items()}

    def peliteot_alavaiheista(self, alavaiheet):
        """Harjoitteen peliteot: alavaiheet, jotka ovat myös pelitekoja (tai niille merkitty peliteko)."""
        teot = [self.alavaiheet[a][1].get("peliteko", a) for a in alavaiheet]
        return list(dict.fromkeys(x for x in teot if x in self.peliteot))

    def ryhmasivu(self, ryhma):
        """Vaiheryhmän sivun polku: pelin vaiheet → vaiheet/, muut ryhmän avaimella."""
        return "vaiheet" if ryhma == "pelin_vaiheet" else ryhma

    def vaihe(self, k):
        return self.vaiheet[k]["nimi"]

    def ryhma(self, vaihe):
        return self.vaiheet[vaihe].get("ryhma", "pelin_vaiheet")

    def alavaiheen_nimi(self, vaihe):
        """Alavaiheen näkyvä nimi vaiheen ryhmässä (esim. oheisharjoitteissa "Aihe")."""
        return self.ryhmat[self.ryhma(vaihe)].get("alavaiheen_nimi", "Alavaihe")

    def alavaihe(self, k):
        return self.alavaiheet[k][1]["nimi"]

    def alue(self, k):
        return self.s["alueet"][k]

    def kaista(self, k):
        return self.s["kaistat"][k]["nimi"]

    def kaista_lyh(self, k):
        return self.s["kaistat"][k]["lyhenne"]

    def paine(self, k):
        return k.capitalize() if k != "ei" else "Ei paineistusta"

    def vastinpari(self, alavaihe):
        return self.alavaiheet[alavaihe][1].get("vastinpari")


def ika_jarjestys(ika: str) -> int:
    return int(ika[1:])


def kaytetyt_vaiheet(harjoitteet: list[dict]) -> list[str]:
    return list(dict.fromkeys(v for h in harjoitteet for v in h["kaikki_vaiheet"]))


def suodatinvalinnat(s: dict, sn: "Sanasto", harjoitteet: list[dict]) -> dict:
    """Suodattimien valinnat: vain arvot, joita annetuissa harjoitteissa on, sanaston järjestyksessä."""
    def kaytetyt(kentta):
        return {x for h in harjoitteet for x in (
            h.get(kentta) if isinstance(h.get(kentta), list) else [h.get(kentta)]) if x}
    pk = [h["pelin_keskus"] for h in harjoitteet if h.get("pelin_keskus")]
    tilanteet = {p["tilanne"] for p in pk}
    roolit = {r for p in pk for r in p["roolit"] + (p.get("vastaroolit") or [])}
    return {
        "vaiheet": [(k, v["nimi"], [(a, at["nimi"]) for a, at in v["alavaiheet"].items()
                                     if a in kaytetyt("kaikki_alavaiheet")])
                    for k, v in sn.vaiheet.items() if k in kaytetyt("kaikki_vaiheet")],
        "alueet": [(k, v) for k, v in s["alueet"].items() if k in kaytetyt("alue")],
        "tilanteet": [t for t in s["pelin_keskus"]["tilanteet"] if t in tilanteet],
        "roolit": [r for r in sn.roolit if r in roolit],
        "paineet": [(k, sn.paine(k)) for k in s["paineistaminen"] if k in kaytetyt("paineistaminen")],
        "iat": sorted(kaytetyt("ika"), key=ika_jarjestys),
        "kaistat": [(k, v["nimi"]) for k, v in s["kaistat"].items() if k in kaytetyt("kaistat")],
        "puolet": [p for p in s["vaiheet"].get("vakiotilanne", {}).get("puolet", []) if p in kaytetyt("puoli")],
    }


# --- Generointi ------------------------------------------------------------
def rakenna() -> int:
    with open(JUURI / "sanasto.yml", encoding="utf-8") as f:
        s = yaml.safe_load(f)
    sn = Sanasto(s)
    harjoitteet = lue_harjoitteet(s)
    # Pää- ja toissijaiset alavaiheet (myos_alavaiheet) sekä niiden vaiheet.
    for h in harjoitteet:
        h["kaikki_alavaiheet"] = [h["alavaihe"]] + list(h.get("myos_alavaiheet") or [])
        h["kaikki_vaiheet"] = list(dict.fromkeys(sn.alavaiheet[a][0] for a in h["kaikki_alavaiheet"]))
        # Peliteot: alavaiheista (esim. tekniikka) sekä harjoiteltavien roolien peliteoista
        # (pelin_keskus.roolit → sanaston roolien_peliteot; vastaroolit eivät tuo tekoja).
        roolien = [x for r in (h.get("pelin_keskus") or {}).get("roolit", [])
                   for x in s["pelin_keskus"].get("roolien_peliteot", {}).get(r, [])]
        loydetyt = set(sn.peliteot_alavaiheista(h["kaikki_alavaiheet"])) | set(roolien)
        h["peliteot"] = [tk for tk in sn.peliteot if tk in loydetyt]

    if KOHDE.exists():
        shutil.rmtree(KOHDE)
    KOHDE.mkdir()
    shutil.copytree(LAHDE / "staattinen", KOHDE / "staattinen")
    (KOHDE / ".nojekyll").write_text("")

    env = Environment(
        loader=FileSystemLoader(LAHDE / "pohjat"),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.tests["ryhmassa"] = lambda vk, rk: sn.ryhma(vk) == rk
    yhteiset = {"sn": sn, "repo": REPO, "haara": HAARA}

    listaus = env.get_template("listaus.html")
    alue = env.get_template("alue.html")

    def kirjoita(polku, pohja, **arvot):
        kohde = KOHDE / polku
        kohde.mkdir(parents=True, exist_ok=True)
        syvyys = len(Path(polku).parts)
        (kohde / "index.html").write_text(pohja.render(
            **yhteiset, juuri="../" * syvyys, **arvot), encoding="utf-8")

    def lkm(ehto):
        return sum(1 for h in harjoitteet if ehto(h))

    # Vaiheryhmien vaihekortit (sanaston järjestyksessä, myös tyhjät).
    def vaihekortit(rk):
        kortit = []
        for vk, v in sn.vaiheet.items():
            if sn.ryhma(vk) != rk:
                continue
            omat = [h for h in harjoitteet if vk in h["kaikki_vaiheet"]]
            kortit.append({
                "avain": vk, "nimi": v["nimi"], "maara": len(omat),
                "alavaiheet": [(a, at["nimi"], sum(a in h["kaikki_alavaiheet"] for h in omat))
                               for a, at in v["alavaiheet"].items()],
            })
        return kortit

    def ryhman_harjoitteet(rk):
        return [h for h in harjoitteet if any(sn.ryhma(v) == rk for v in h["kaikki_vaiheet"])]

    pk_harjoitteet = [h for h in harjoitteet if h.get("pelin_keskus")]
    pt_harjoitteet = [h for h in harjoitteet if h["peliteot"]]
    tilanteet = [t for t in s["pelin_keskus"]["tilanteet"]
                 if any(h["pelin_keskus"]["tilanne"] == t for h in pk_harjoitteet)]

    def roolin_harjoitteet(r):
        return [h for h in pk_harjoitteet
                if r in h["pelin_keskus"]["roolit"] + (h["pelin_keskus"].get("vastaroolit") or [])]

    # Päävalikon osiot (etusivun kortit). Linkit ovat juuren suhteen.
    osiot = [
        {"avain": "vaiheet", "nimi": sn.ryhmat["pelin_vaiheet"]["nimi"],
         "kuvaus": "Hyökkääminen, siirtymät, puolustaminen ja vakiotilanteet.",
         "maara": len(ryhman_harjoitteet("pelin_vaiheet")),
         "linkit": [(f"vaiheet/{v['avain']}/", v["nimi"], v["maara"]) for v in vaihekortit("pelin_vaiheet")]},
        {"avain": "pelin-keskus", "nimi": "Pelin keskus",
         "kuvaus": "Harjoitteet pelitilanteen (1v1, 2v1 …) ja pelin keskuksen roolin mukaan.",
         "maara": len(pk_harjoitteet),
         "linkit": [(f"pelin-keskus/?tilanne={t}", t,
                     sum(h["pelin_keskus"]["tilanne"] == t for h in pk_harjoitteet)) for t in tilanteet]},
        {"avain": "peliteot", "nimi": "Peliteot",
         "kuvaus": "Harjoitteet pelaajan kentällä suorittaman teon mukaan.",
         "maara": len(pt_harjoitteet),
         "linkit": [(f"peliteot/?peliteko={tk}", tt["nimi"], n) for tk, tt in sn.peliteot.items()
                    if (n := sum(tk in h["peliteot"] for h in pt_harjoitteet))]},
        {"avain": "oheisharjoittelu", "nimi": sn.ryhmat["oheisharjoittelu"]["nimi"],
         "kuvaus": "Alkulämmittely, fysiikka ja loppufysiikka aiheittain.",
         "maara": len(ryhman_harjoitteet("oheisharjoittelu")),
         "linkit": [(f"vaiheet/{v['avain']}/", v["nimi"], v["maara"]) for v in vaihekortit("oheisharjoittelu")]},
        {"avain": "muut", "nimi": sn.ryhmat["muut"]["nimi"],
         "kuvaus": "Tekniikka, kaikki harjoitteet yhdessä listassa ja sanasto.",
         "maara": None,
         "linkit": [(f"vaiheet/{v['avain']}/", v["nimi"], v["maara"]) for v in vaihekortit("muut")]
                   + [("harjoitteet/", "Kaikki harjoitteet", len(harjoitteet)), ("sanasto/", "Sanasto", None)]},
    ]
    yhteiset["osiot"] = osiot
    (KOHDE / "index.html").write_text(env.get_template("etusivu.html").render(
        **yhteiset, juuri="", maara=len(harjoitteet),
        alavaihe_vaihe={a: va for a, (va, _) in sn.alavaiheet.items()},
        otsikko="Harjoitepankki"), encoding="utf-8")

    # Kaikki harjoitteet: kaikki suodattimet vaiheiden yli.
    kirjoita("harjoitteet", listaus, harjoitteet=harjoitteet, ryhmat=[(None, None, harjoitteet)],
             suodattimet=suodatinvalinnat(s, sn, harjoitteet), vaihe=None, osio="muut",
             otsikko="Kaikki harjoitteet")

    # Vaiheryhmien sivut: pelin vaiheet ja muut vaihekortteina.
    for rk in ("pelin_vaiheet", "muut"):
        kirjoita(sn.ryhmasivu(rk), alue, osio=sn.ryhmasivu(rk), vaihekortit=vaihekortit(rk),
                 lisalinkit=[l for l in osiot[-1]["linkit"] if not l[0].startswith("vaiheet/")]
                 if rk == "muut" else [], otsikko=sn.ryhmat[rk]["nimi"])

    # Vaihesivut: alavaihenapit ja lista ryhmiteltynä alavaiheittain.
    for vk in kaytetyt_vaiheet(harjoitteet):
        omat = [h for h in harjoitteet if vk in h["kaikki_vaiheet"]]
        ryhmat = [(a, at["nimi"], [h for h in omat if a in h["kaikki_alavaiheet"]])
                  for a, at in sn.vaiheet[vk]["alavaiheet"].items()]
        ryhmat = [r for r in ryhmat if r[2]]
        rk = sn.ryhma(vk)
        kirjoita(f"vaiheet/{vk}", listaus, harjoitteet=omat, ryhmat=ryhmat, ryhma_kentta="alavaiheet",
                 napit=[{"kentta": "alavaihe", "otsikko": sn.alavaiheen_nimi(vk),
                         "rivit": [(None, [(a, n, len(l)) for a, n, l in ryhmat])]}],
                 suodattimet=suodatinvalinnat(s, sn, omat), vaihe=vk, osio=sn.ryhmasivu(rk),
                 ylataso=(sn.ryhmasivu(rk), sn.ryhmat[rk]["nimi"]), otsikko=sn.vaihe(vk))

    # Oheisharjoittelu: kaikki ryhmän harjoitteet, aiheet napeiksi vaiheittain.
    rk = "oheisharjoittelu"
    vaiheet = [vk for vk in sn.vaiheet if sn.ryhma(vk) == rk]
    omat = ryhman_harjoitteet(rk)
    ryhmat = [(a, at["nimi"], [h for h in omat if a in h["kaikki_alavaiheet"]])
              for vk in vaiheet for a, at in sn.vaiheet[vk]["alavaiheet"].items()]
    ryhmat = [x for x in ryhmat if x[2]]
    kirjoita(rk, listaus, harjoitteet=omat, ryhmat=ryhmat, ryhma_kentta="alavaiheet", vaihe=rk, osio=rk,
             napit=[{"kentta": "alavaihe", "otsikko": sn.ryhmat[rk]["alavaiheen_nimi"],
                     "rivit": [(sn.vaihe(vk), [(a, n, len(l)) for a, n, l in ryhmat
                                               if sn.alavaiheet[a][0] == vk]) for vk in vaiheet]}],
             suodattimet=suodatinvalinnat(s, sn, omat), otsikko=sn.ryhmat[rk]["nimi"])

    # Pelin keskus: tilanne- ja roolinapit, lista ryhmiteltynä tilanteittain.
    r = s["pelin_keskus"]["roolit"]
    kirjoita("pelin-keskus", listaus, harjoitteet=pk_harjoitteet, vaihe="pelin-keskus", osio="pelin-keskus",
             ryhmat=[(t, t, [h for h in pk_harjoitteet if h["pelin_keskus"]["tilanne"] == t]) for t in tilanteet],
             napit=[{"kentta": "tilanne", "otsikko": "Tilanne",
                     "rivit": [(None, [(t, t, sum(h["pelin_keskus"]["tilanne"] == t for h in pk_harjoitteet))
                                       for t in tilanteet])]},
                    {"kentta": "rooli", "otsikko": "Rooli",
                     "rivit": [(nimi, [(k, f"{k} – {v}", len(roolin_harjoitteet(k))) for k, v in r[ryhma].items()
                                       if roolin_harjoitteet(k)])
                               for ryhma, nimi in (("hyokkaaminen", "Hyökätessä"), ("puolustaminen", "Puolustaessa"))]}],
             piilota={"tilanne", "rooli"},
             suodattimet=suodatinvalinnat(s, sn, pk_harjoitteet), otsikko="Pelin keskus")

    # Peliteot: tekonapit ryhmittäin, harjoitteet yhtenä listana.
    teko_lkm = {tk: sum(tk in h["peliteot"] for h in pt_harjoitteet) for tk in sn.peliteot}
    kirjoita("peliteot", listaus, harjoitteet=pt_harjoitteet, vaihe="peliteot", osio="peliteot",
             ryhmat=[(None, None, pt_harjoitteet)],  # yksi lista: harjoitteella on useita tekoja
             napit=[{"kentta": "peliteko", "otsikko": "Peliteko",
                     "rivit": [(ryhma["nimi"], [(tk, tt["nimi"], teko_lkm[tk]) for tk, tt in ryhma["teot"].items()])
                               for ryhma in s["peliteot"].values()]}],
             suodattimet=suodatinvalinnat(s, sn, pt_harjoitteet), otsikko="Peliteot")

    # Sanasto
    kirjoita("sanasto", env.get_template("sanasto.html"), s=s, osio="muut",
             kaytetyt_vaiheet=kaytetyt_vaiheet(harjoitteet), otsikko="Sanasto")

    # Harjoitesivut
    pohja = env.get_template("harjoite.html")
    for h in harjoitteet:
        kohde = KOHDE / "harjoitteet" / h["tunniste"]
        kohde.mkdir()
        if h["kaavio"]:
            shutil.copy2(h["kansio"] / "kaavio.svg", kohde / "kaavio.svg")
        vp = sn.vastinpari(h["alavaihe"])
        vastinparin = [x for x in harjoitteet if vp and vp in x["kaikki_alavaiheet"]]
        (kohde / "index.html").write_text(pohja.render(
            **yhteiset, juuri="../../", h=h, vastinpari=vp, vastinparin=vastinparin,
            osio=sn.ryhmasivu(sn.ryhma(h["vaihe"])),
            otsikko=h["nimi"]), encoding="utf-8")

    # Koneluettava hakemisto muille työkaluille.
    hakemisto = [{k: v for k, v in h.items() if k not in ("kansio", "runko_html", "variaatiot_html",
                                                          "kaikki_alavaiheet", "kaikki_vaiheet",
                                                          "peliteot")}
                 | {"osoite": f"harjoitteet/{h['tunniste']}/"} for h in harjoitteet]
    (KOHDE / "harjoitteet.json").write_text(
        json.dumps(hakemisto, ensure_ascii=False, indent=1), encoding="utf-8")

    # Tietosuojavarmistus: sivustolle ei saa päätyä muita tiedostoja harjoitekansioista.
    for p in (KOHDE / "harjoitteet").rglob("*"):
        if p.is_file() and p.name not in ("index.html", "kaavio.svg"):
            raise RuntimeError(f"Odottamaton tiedosto sivustolla: {p}")

    print(f"✅ Sivusto rakennettu: {KOHDE.relative_to(JUURI)}/ ({len(harjoitteet)} harjoitetta)")
    return 0


def palvele() -> None:
    import functools
    import http.server
    kasittelija = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(KOHDE))
    with http.server.ThreadingHTTPServer(("127.0.0.1", 8000), kasittelija) as srv:
        print("Palvelin: http://localhost:8000 (Ctrl+C lopettaa)")
        srv.serve_forever()


if __name__ == "__main__":
    tulos = rakenna()
    if "--serve" in sys.argv:
        palvele()
    sys.exit(tulos)
