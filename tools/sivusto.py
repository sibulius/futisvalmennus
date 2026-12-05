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

    # Etusivu: vaiheet kortteina ryhmittäin (pelin vaiheet, oheisharjoitteet),
    # ryhmän sisällä sanaston järjestyksessä, myös tyhjät.
    vaiheryhmat = []
    for rk, r in sn.ryhmat.items():
        vaihekortit = []
        for vk, v in sn.vaiheet.items():
            if sn.ryhma(vk) != rk:
                continue
            omat = [h for h in harjoitteet if vk in h["kaikki_vaiheet"]]
            vaihekortit.append({
                "avain": vk, "nimi": v["nimi"], "maara": len(omat),
                "alavaiheet": [(a, at["nimi"], sum(a in h["kaikki_alavaiheet"] for h in omat))
                               for a, at in v["alavaiheet"].items()],
            })
        if vaihekortit:
            vaiheryhmat.append({"avain": rk, "nimi": r["nimi"], "vaihekortit": vaihekortit,
                                "maara": len({h["tunniste"] for h in harjoitteet if any(
                                    sn.ryhma(v) == rk for v in h["kaikki_vaiheet"])})})
    (KOHDE / "index.html").write_text(env.get_template("etusivu.html").render(
        **yhteiset, juuri="", vaiheryhmat=vaiheryhmat, maara=len(harjoitteet),
        alavaihe_vaihe={a: va for a, (va, _) in sn.alavaiheet.items()},
        otsikko="Harjoitepankki"), encoding="utf-8")

    # Kaikki harjoitteet: kaikki suodattimet vaiheiden yli.
    listaus = env.get_template("listaus.html")
    (KOHDE / "harjoitteet").mkdir()
    (KOHDE / "harjoitteet" / "index.html").write_text(listaus.render(
        **yhteiset, juuri="../", harjoitteet=harjoitteet, ryhmat=[(None, None, harjoitteet)],
        suodattimet=suodatinvalinnat(s, sn, harjoitteet), vaihe=None,
        otsikko="Kaikki harjoitteet"), encoding="utf-8")

    # Vaihesivut: alavaihenapit ja lista ryhmiteltynä alavaiheittain.
    for vk in kaytetyt_vaiheet(harjoitteet):
        omat = [h for h in harjoitteet if vk in h["kaikki_vaiheet"]]
        ryhmat = [(a, at["nimi"], [h for h in omat if a in h["kaikki_alavaiheet"]])
                  for a, at in sn.vaiheet[vk]["alavaiheet"].items()]
        ryhmat = [r for r in ryhmat if r[2]]
        kohde = KOHDE / "vaiheet" / vk
        kohde.mkdir(parents=True)
        (kohde / "index.html").write_text(listaus.render(
            **yhteiset, juuri="../../", harjoitteet=omat, ryhmat=ryhmat,
            suodattimet=suodatinvalinnat(s, sn, omat), vaihe=vk,
            alavaiheen_nimi=sn.alavaiheen_nimi(vk), ylataso=sn.ryhmat[sn.ryhma(vk)]
            if sn.ryhma(vk) != "pelin_vaiheet" else None, ylataso_avain=sn.ryhma(vk),
            otsikko=sn.vaihe(vk)), encoding="utf-8")

    # Ryhmäsivut (muut kuin pelin vaiheet, esim. /oheisharjoitteet/): kaikki ryhmän
    # harjoitteet, aiheet (alavaiheet) suodatusnappeina vaiheiden yli.
    for rk, r in sn.ryhmat.items():
        if rk == "pelin_vaiheet":
            continue
        vaiheet = [vk for vk in sn.vaiheet if sn.ryhma(vk) == rk]
        omat = [h for h in harjoitteet if any(v in vaiheet for v in h["kaikki_vaiheet"])]
        if not omat:
            continue
        ryhmat = [(a, at["nimi"], [h for h in omat if a in h["kaikki_alavaiheet"]])
                  for vk in vaiheet for a, at in sn.vaiheet[vk]["alavaiheet"].items()]
        ryhmat = [x for x in ryhmat if x[2]]
        kohde = KOHDE / rk
        kohde.mkdir(parents=True)
        (kohde / "index.html").write_text(listaus.render(
            **yhteiset, juuri="../", harjoitteet=omat, ryhmat=ryhmat,
            suodattimet=suodatinvalinnat(s, sn, omat), vaihe=rk,
            alavaiheen_nimi=r.get("alavaiheen_nimi", "Alavaihe"),
            napit_vaiheittain=[(sn.vaihe(vk), [x for x in ryhmat if sn.alavaiheet[x[0]][0] == vk])
                               for vk in vaiheet],
            otsikko=r["nimi"]), encoding="utf-8")

    # Sanasto
    (KOHDE / "sanasto").mkdir()
    (KOHDE / "sanasto" / "index.html").write_text(env.get_template("sanasto.html").render(
        **yhteiset, juuri="../", s=s, kaytetyt_vaiheet=kaytetyt_vaiheet(harjoitteet),
        otsikko="Sanasto"), encoding="utf-8")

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
            otsikko=h["nimi"]), encoding="utf-8")

    # Koneluettava hakemisto muille työkaluille.
    hakemisto = [{k: v for k, v in h.items() if k not in ("kansio", "runko_html", "variaatiot_html",
                                                          "kaikki_alavaiheet", "kaikki_vaiheet")}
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
