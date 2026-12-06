---
name: "suunnitelma-viikko-pdf"
description: "Laadi jalkapallojoukkueen harjoitusviikon suunnitelma harjoitepankista yhdeksi vaakasuuntaiseksi A4-PDF:ksi (viikon yhteenveto + jokainen harjoituspäivä omille sivuilleen). Käytä, kun pyydetään viikkosuunnitelmaa tai usean harjoituksen suunnitelmaa."
---

# Harjoitusviikon suunnitelma PDF:ksi

Tuottaa yhden vaakasuuntaisen A4-PDF:n: sivulla 1 viikon yhteenveto, sen jälkeen jokainen harjoituspäivä omilla sivuillaan samalla tavalla kuin `suunnitelma-paiva-pdf`-skill tekee (päivän koostesivu + harjoite per sivu). Harjoitteet haetaan **aina ensin harjoitepankista**.

## 1. Kysy lähtötiedot

Poimi pyynnöstä se, mikä on jo annettu. **Kysy loput yhdellä kertaa ennen suunnittelua** (esim. AskUserQuestion-työkalulla):

1. **Viikko**: ISO-viikko tai päivämäärät.
2. **Harjoitusten viikonpäivät, alkamisajat ja kestot** (esim. ti 18.00 60 min, to 17.30 90 min).
3. **Pelaajamäärä jokaiseen harjoitukseen** (ja maalivahtien määrä). Jos sama joka kerta, riittää yksi vastaus.
4. **Harjoituspaikka jokaiseen harjoitukseen** (liikuntasali, jalkapallohalli vai ulkokenttä/tekonurmi, ja tilan koko, jos tiedossa).
5. **Viikon aihe**: mitä viikon aikana harjoitellaan (pelivaihe, alavaihe tai periaate, esim. "murtautuminen" tai "1. puolustaja – hidasta ja ohjaa").

Kysy lisäksi vain, jos asia on pyynnössä mainittu tai epäselvä: ottelu viikolla, jakso, joukkueen nimi alatunnisteeseen.

**Oletukset, jos käyttäjä ei anna tietoa:**
- Pelaajat: **3 ryhmää, 6–8 pelaajaa / ryhmä**, ei erillisiä maalivahteja
- Kesto: **90 min**
- Paikka: jalkapallohalli tai ulkokenttä, käytössä n. 60 × 40 m

Kerro vastauksessa, mitä oletuksia käytettiin.

Tiedoston nimi: `YYYY-JaksoN-Viikkonn.pdf` (esim. `2026-Jakso1-Viikko50.pdf`). Viikko on ISO-viikko. Jakso seuran jaksosuunnitelman mukaan (marras–joulu = Jakso1 jne.); jos jakso ei ole tiedossa, jätä se pois (`2026-Viikko50.pdf`).

## 2. Hae harjoitteet pankista

```bash
git clone --depth 1 https://github.com/sibulius/futisvalmennus.git
```

- Lue `CLAUDE.md`, `sanasto.yml` ja `.claude/skills/harjoituspaiva-kokoaminen/SKILL.md`.
- Suodata `harjoitteet/*/harjoite.md` frontmatterin perusteella: `vaihe`, `alavaihe` (tekniikassa `peliteot`), `pelin_keskus.roolit`, `ika`. Ohita `_malli`.
- Lue valittujen harjoitteiden `harjoite.md` ja `variaatiot.md` kokonaan.
- Kaaviot: `python harjoitteet/<tunniste>/piirra_kaavio.py --png` → `kaavio.png` (vaatii `cairosvg`). Jos piirtoskriptiä ei ole, muunna `kaavio.svg` PNG:ksi cairosvg:llä.
- Jos repoa ei saa haettua, kerro siitä käyttäjälle äläkä korvaa pankkia omilla harjoitteilla kysymättä.

## 3. Suunnittele viikon eteneminen

- Viikon aihe on yhteinen; jokaiselle päivälle oma **painopiste**, joka etenee pienestä pelin keskuksesta laajempaan: esim. 1. harjoitus 1v1 (1H/1P) → 2. harjoitus 2v1/2v2 (1H–2H) → 3. harjoitus 3v2/3v3 (1H–3H). Kahdella harjoituksella: 1v1–2v1 → 2v2–3v3.
- **Sama harjoite enintään kerran viikossa.** Jos pankissa ei ole tarpeeksi sopivia, toista harjoite vaikeutuksella ja kerro siitä käyttäjälle, tai ehdota uuden harjoitteen laatimista.
- Pankissa on etenevä sarja usein samalla kentällä (esim. `lapimurto-pikkumaaleihin-1v1` → `-2v1`): käytä sarjoja peräkkäisinä päivinä.
- Sovita harjoitteet päivän paikkaan: salissa pienemmät alueet, ison maalin rastit sinne, missä maalivahdit ovat.
- Jos viikolla on ottelu, viimeinen harjoitus ennen ottelua on lyhyempi tai kevyempi.

## 4. Laadi jokainen päivä suunnitelma-paiva-pdf:n säännöillä

Lataa `suunnitelma-paiva-pdf`-skill, jos se on käytettävissä, ja noudata sen kohtia 3–6 jokaiselle päivälle. Tiivistettynä:

- **Rakenne:** Alkulämmittely (pallollinen; ilman kiinnitettyä harjoitetta paikanvaraaja "Pallollinen alkulämmittely – harjoite tarkentuu myöhemmin" ilman omaa sivua) → Orientaatio (tekniikka tai rooliin johdattava harjoite koko ryhmälle) → Rastit 1–3 (ryhmät kiertävät, rastien määrä = ryhmien määrä).
- **Aikajako:** 60 min = 10 + 10 + 3 × 12 + 2 × 2 · 75 min = 12 + 12 + 3 × 15 + 2 × 3 · 90 min = 15 + 15 + 3 × 18 + 2 × 3. Muilla kestoilla lämmittely ja orientaatio n. 1/6 kumpikin, rastit loput. Rastit päättyvät vuoron loppuun.
- Kerro alueen muutokset päivän koostesivun Alue-rivillä (esim. "Sali: 13 × 10 m (pankissa 18 × 15 m)").
- Ei valmentajien nimiä tai tehtäviä (vain määrä), ei pelaajalistoja.
- Harjoitesivu korttiasettelulla kuten suunnitelma-paiva-pdf:ssä: otsikkopalkki (osa, nimi, merkit pelin keskus ja kellonaika), vasemmalla kortit Tavoite (pankin Tavoite-osiosta), Kulku, Avainasiat (1–3, lihavoitu alku) ja Kysymykset (3), oikealla kaavio ja pankin tunniste. Pelin keskus ("1v1 · 1P") vain, jos harjoitteella on se. Ei painopistettä, perustietoja, näkökulmia eikä helpotusta ja vaikeutusta.
- Terminologia: 1. puolustaja / 1P, "Pallo takaisin", "sisempi laitakaista".

## 5. Viikon yhteenveto (sivu 1)

- Otsikko: "Harjoitusviikko nn (p.–p.k.vvvv) – aihe".
- Alaotsikko: Pelivaihe · Alavaihe/periaate · harjoitusten määrä ja yhteiskesto.
- **Viikon tavoite** 1–2 lauseella ja eteneminen päivästä toiseen.
- Taulukko: sarake per harjoituspäivä. Rivit: Aika ja paikka, Pelaajat, Painopiste (3–6 sanaa), Alkulämmittely, Orientaatio, Rasti 1, Rasti 2, Rasti 3 (harjoitteen nimi + kellonaika).
- Enintään 2–3 huomiota alle (eteneminen, puhesääntö, paikkojen erityispiirteet).
- Päivät erottuvat vuorotellen valkoisella ja vaaleanharmaalla: viikkotaulukon sarakkeet sekä joka toisen päivän kaikki sivut harmaalla pohjalla (skripti tekee tämän automaattisesti).

## 6. PDF:n tuottaminen

1. Kirjoita tiedot tiedostoon `viikko.json` (rakenne alla).
2. Kirjoita alla oleva skripti tiedostoon `viikkosuunnitelma_pdf.py` ja aja: `pip install weasyprint cairosvg --break-system-packages` ja `python viikkosuunnitelma_pdf.py viikko.json YYYY-JaksoN-Viikkonn.pdf`.
3. Tarkista: `pdfinfo` → sivumäärä = skriptin tulostama odotettu määrä (1 + jokaiselle päivälle 1 + harjoitteiden määrä). Jos sivuja on enemmän, jokin harjoitesivu ei mahdu: tiivistä sen tekstiä tai pienennä kaavion `max-height`. Renderöi sivut (`pdftoppm -r 40 -png`) ja katso ne itse.
4. Lähetä PDF käyttäjälle ja kerro lyhyesti: viikon eteneminen, tehdyt sovitukset (alueet, maalivahdit) ja mitkä kohdat ovat omia lisäyksiä tai arvauksia (esim. salin koko, kysymykset).

### viikko.json

```json
{
  "otsikko": "Harjoitusviikko 50 (7.–13.12.2026) – Murtautuminen",
  "alaotsikko": "<b>Pelivaihe:</b> Hyökkääminen · <b>Alavaihe:</b> Murtautuminen · <b>Harjoituksia:</b> 3 (ti, to, la), yhteensä 225 min",
  "alatunniste": "Harjoitusviikko 50 / 2026",
  "tavoite": "Pelaajat uskaltavat hyökätä puolustajaa kohti ... ti 1v1, to 2v1, la 2v2–3v3.",
  "huomiot": ["<b>Eteneminen:</b> ..."],
  "paivat": [
    {
      "lyhyt": "Tiistai 8.12.",
      "aika_paikka": "18.00–19.00<br>Liikuntasali (n. 30 × 18 m)",
      "pelaajat_lyhyt": "18 (3 × 6), ei MV",
      "painopiste_lyhyt": "1v1: 1H ohittaa kuljettaen",
      "otsikko": "Tiistai 8.12.2026 – Murtautuminen 1v1",
      "alaotsikko": "<b>Pelivaihe:</b> Hyökkääminen · <b>Periaate:</b> ... · <b>Paikka:</b> liikuntasali 18.00–19.00",
      "alatunniste": "Harjoitusviikko 50 · ti 8.12.2026",
      "huomiot": ["<b>Rastit:</b> kolme ryhmää kiertävät rastit 1 → 2 → 3, vaihdot ja juomatauko 2 min."],
      "osat": [
        {"osa": "Alkulämmittely", "aika": "18.00–18.10", "nimi": "Pallollinen alkulämmittely",
         "ydin": "Harjoite tarkentuu myöhemmin", "alue_lyhyt": "Koko sali", "pelaajat_lyhyt": "Kaikki"},
        {"osa": "Rasti 1", "aika": "18.20–18.32", "nimi": "Hyökkääminen alueelle 1v1", "tunniste": "hyokkaaminen-alueelle-1v1",
         "ydin": "...", "alue_lyhyt": "16 × 8 m", "pelaajat_lyhyt": "6",
         "kaavio": "/polku/futisvalmennus/harjoitteet/hyokkaaminen-alueelle-1v1/kaavio.png",
         "pelin_keskus": "1v1 · 1H", "tavoite": "...",
         "kulku": ["..."], "avainasiat": ["<b>...</b> ..."], "kysymykset": ["...", "...", "..."]}
      ]
    }
  ]
}
```

Jokaisen päivän kentät `otsikko` … `osat` ovat samat kuin suunnitelma-paiva-pdf:n `paiva.json`:ssa; `lyhyt`, `aika_paikka`, `pelaajat_lyhyt` ja `painopiste_lyhyt` näkyvät viikon yhteenvedossa. Osa ilman `tunniste`-kenttää näkyy vain koosteissa. `pelin_keskus` jätetään pois, jos harjoitteella ei ole sitä. Alatunniste vaihtuu sivuittain päivän mukaan. Joukkueen nimi alatunnisteeseen vain, jos käyttäjä antaa sen.

### viikkosuunnitelma_pdf.py

```python
"""Harjoitusviikon PDF (A4 vaaka): viikon yhteenveto + jokaiselle päivälle
koostesivu ja yksi sivu per harjoite.
Käyttö: python viikkosuunnitelma_pdf.py viikko.json tulos.pdf"""
import json, sys, weasyprint

CSS = """
@page { size: A4 landscape; margin: 11mm 13mm 10mm 13mm;
  @bottom-right { content: string(ala) " · s. " counter(page) "/" counter(pages); font: 7.5pt Arial; color: #666; } }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9.8pt; color: #111; line-height: 1.3; }
.ala { string-set: ala content(); height: 0; overflow: hidden; font-size: 0; }
h1 { color: #b91c1c; font-size: 17pt; margin: 0 0 1mm 0; }
.sub { color: #333; font-size: 10pt; margin-bottom: 3mm; } .sub b { color: #1e3a8a; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #9ca3af; padding: 1.4mm 2mm; vertical-align: top; text-align: left; }
.kooste th { background: #1e3a8a; color: #fff; font-size: 10pt; }
.kooste th.rivi { background: #e5e7eb; color: #111; width: 25mm; }
.kooste td { font-size: 10.5pt; padding: 2.2mm 2.5mm; }
.kooste td.nimi { font-weight: bold; font-size: 11.5pt; color: #b91c1c; }
.viikko td { font-size: 9.6pt; padding: 1.6mm 2.2mm; }
.viikko td.paino { font-weight: bold; color: #b91c1c; font-size: 10.5pt; }
.viikko .aika { color: #555; font-size: 8.5pt; }
.tavoite { border-left: 3px solid #b91c1c; background: #fef2f2; padding: 1.8mm 3mm; margin-bottom: 3mm; font-size: 10pt; }
.huom { margin-top: 3mm; font-size: 9pt; } .huom li { margin-bottom: 0.6mm; }
.sivu { page-break-before: always; }
/* Harjoitesivu: otsikkopalkki, tekstit kortteina vasemmalla, kaavio oikealla */
.palkki { background: #1e3a8a; color: #fff; padding: 3mm 4mm; border-radius: 2mm; display: flex; justify-content: space-between; align-items: center; margin-bottom: 3.5mm; }
.palkki .osa { font-size: 9pt; text-transform: uppercase; letter-spacing: .08em; opacity: .85; }
.palkki .nimi { font-size: 17pt; font-weight: bold; }
.merkit { white-space: nowrap; }
.merkit span { display: inline-block; background: #fff; color: #1e3a8a; border-radius: 3mm; padding: 1mm 3mm; margin-left: 2mm; font-weight: bold; font-size: 9.5pt; }
.merkit span.aika { background: #b91c1c; color: #fff; }
.cols { display: flex; gap: 5mm; } .vasen { width: 52%; } .oikea { width: 48%; }
.kortti { border: 1px solid #d1d5db; border-top: 4px solid #1e3a8a; border-radius: 1.5mm; padding: 2mm 3mm; margin-bottom: 3mm; background: #fff; }
.kortti h3 { margin: 0 0 1mm 0; font-size: 10.5pt; color: #1e3a8a; text-transform: uppercase; letter-spacing: .04em; }
.kortti.tav { border-top-color: #b91c1c; background: #fef2f2; } .kortti.tav h3 { color: #b91c1c; }
.kortti.av { border-top-color: #16a34a; background: #f0fdf4; } .kortti.av h3 { color: #15803d; }
.kortti.ky { border-top-color: #ca8a04; background: #fefce8; } .kortti.ky h3 { color: #a16207; }
.oikea img { max-width: 100%; max-height: 150mm; display: block; margin: 0 auto; border-radius: 1.5mm; }
ol, ul { margin: 0; padding-left: 5mm; } li { margin-bottom: 0.7mm; }
.lahde { font-size: 8pt; color: #555; text-align: right; margin-top: 2mm; }
/* Päivät vuorotellen valkoinen ja vaaleanharmaa: viikkotaulukon sarakkeet ja päivän sivut */
@page harmaa { background: #e9ecef; }
.harmaa { page: harmaa; }
.viikko td.pv-harmaa { background: #e9ecef; }
.harmaa .kooste td { background: #fff; }
"""


def li(xs): return "".join(f"<li>{x}</li>" for x in xs)


def ala(teksti): return f"<div class='ala'>{teksti}</div>"


def viikkosivu(v):
    paivat = v["paivat"]
    head = "".join(f"<th>{p['lyhyt']}</th>" for p in paivat)

    def row(label, fn, cls=""):
        return f"<tr><th class='rivi'>{label}</th>" + "".join(
            f"<td class='{cls}{' pv-harmaa' if i % 2 else ''}'>{fn(p)}</td>" for i, p in enumerate(paivat)) + "</tr>"

    # Osarivit (Alkulämmittely, Orientaatio, Rasti 1...) kaikkien päivien osista järjestyksessä
    osat = []
    for p in paivat:
        for o in p["osat"]:
            if o["osa"] not in osat:
                osat.append(o["osa"])

    def osa(p, nimi):
        o = next((o for o in p["osat"] if o["osa"] == nimi), None)
        return f"{o['nimi']}<br><span class='aika'>{o['aika']}</span>" if o else "–"

    rivit = (row("Aika ja paikka", lambda p: p["aika_paikka"])
             + row("Pelaajat", lambda p: p["pelaajat_lyhyt"])
             + row("Painopiste", lambda p: p["painopiste_lyhyt"], "paino")
             + "".join(row(n, lambda p, n=n: osa(p, n)) for n in osat))
    tavoite = f"<div class='tavoite'><b>Viikon tavoite:</b> {v['tavoite']}</div>" if v.get("tavoite") else ""
    return f"""{ala(v['alatunniste'])}<h1>{v['otsikko']}</h1><div class="sub">{v['alaotsikko']}</div>{tavoite}
<table class="kooste viikko"><tr><th class="rivi"></th>{head}</tr>{rivit}</table>
<ul class="huom">{li(v.get('huomiot', []))}</ul>"""


def paivakooste(p):
    osat = p["osat"]
    head = "".join(f"<th>{o['osa']}<br><span style='font-weight:normal'>{o['aika']}</span></th>" for o in osat)

    def row(label, key, cls=""):
        return f"<tr><th class='rivi'>{label}</th>" + "".join(f"<td class='{cls}'>{o.get(key, '')}</td>" for o in osat) + "</tr>"
    return f"""<div class="sivu">{ala(p['alatunniste'])}<h1>{p['otsikko']}</h1><div class="sub">{p['alaotsikko']}</div>
<table class="kooste"><tr><th class="rivi"></th>{head}</tr>
{row('Harjoite','nimi','nimi')}{row('Ydin','ydin')}{row('Alue','alue_lyhyt')}{row('Pelaajat','pelaajat_lyhyt')}</table>
<ul class="huom">{li(p.get('huomiot', []))}</ul></div>"""


def harjoitesivu(o):
    # Pelin keskus -merkki vain, jos harjoitteella on se (tekniikka- ja oheisharjoitteilla ei ole)
    keskus = f"<span>{o['pelin_keskus']}</span>" if o.get("pelin_keskus") else ""
    return f"""<div class="sivu">
<div class="palkki"><div><div class="osa">{o['osa']}</div><div class="nimi">{o['nimi']}</div></div>
 <div class="merkit">{keskus}<span class="aika">{o['aika']}</span></div></div>
<div class="cols"><div class="vasen">
 <div class="kortti tav"><h3>Tavoite</h3>{o['tavoite']}</div>
 <div class="kortti"><h3>Kulku</h3><ol>{li(o['kulku'])}</ol></div>
 <div class="kortti av"><h3>Avainasiat pelaajille</h3><ol>{li(o['avainasiat'])}</ol></div>
 <div class="kortti ky"><h3>Kysymykset</h3><ul>{li(o['kysymykset'])}</ul></div>
</div><div class="oikea">
 <img src="file://{o['kaavio']}">
 <div class="lahde">Harjoitepankki: {o['tunniste']}</div>
</div></div></div>"""


def paiva(p, i):
    # paikanvaraajalle (ei tunnistetta) ei omaa sivua; joka toisen päivän sivut harmaalla pohjalla
    sisalto = paivakooste(p) + "".join(harjoitesivu(o) for o in p["osat"] if o.get("tunniste"))
    return f"<div class='{'harmaa' if i % 2 else 'valkoinen'}'>{sisalto}</div>"


if __name__ == "__main__":
    v = json.load(open(sys.argv[1], encoding="utf-8"))
    body = viikkosivu(v) + "".join(paiva(p, i) for i, p in enumerate(v["paivat"]))
    html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"
    weasyprint.HTML(string=html).write_pdf(sys.argv[2])
    sivuja = 1 + sum(1 + sum(1 for o in p["osat"] if o.get("tunniste")) for p in v["paivat"])
    print(sys.argv[2], "– odotettu sivumäärä", sivuja)
```
