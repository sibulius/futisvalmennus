---
name: "harjoituspaiva-pdf"
description: "Laadi jalkapallojoukkueen harjoituspäivän suunnitelma harjoitepankin harjoitteista vaakasuuntaiseksi A4-PDF:ksi (koostesivu + harjoite per sivu). Käytä, kun pyydetään harjoitusta tai päiväsuunnitelmaa."
---

# Harjoituspäivän suunnitelma PDF:ksi

Tuottaa yhden vaakasuuntaisen A4-PDF:n: ensimmäisellä sivulla lyhyt kooste, sen jälkeen jokainen harjoite omalla sivullaan. Harjoitteet haetaan **aina ensin harjoitepankista**. Omia harjoitteita laaditaan vain, jos pankista puuttuu sopiva.

## 1. Lähtötiedot

Poimi pyynnöstä päivä, alkamisaika ja teema (pelivaihe ja periaate roolin kanssa, esim. Puolustaminen · 1. puolustaja – Hidasta ja ohjaa).

**Kysy aina ennen suunnittelua** ne näistä kolmesta, joita pyynnössä ei ole annettu (yhdellä kertaa, esim. AskUserQuestion-työkalulla):
1. **Pelaajamäärä** (ja maalivahtien määrä)
2. **Harjoitusvuoron kesto** minuutteina
3. **Harjoituspaikka** (liikuntasali, jalkapallohalli vai ulkokenttä, ja tilan koko, jos tiedossa)

**Oletukset, jos käyttäjä ei anna tietoa:**
- Pelaajat: **3 ryhmää, 6–8 pelaajaa / ryhmä** (18–24 pelaajaa, ei erillisiä maalivahteja)
- Kesto: **90 min**
- Paikka: jalkapallohalli tai ulkokenttä, käytössä n. 60 × 40 m

Kerro vastauksessa, mitä oletuksia käytettiin.

Tiedoston nimi: `YYYY-JaksoN-Viikkonn-Pv.pdf` (esim. `2026-Jakso1-Viikko49-Ti.pdf`). Viikko on ISO-viikko. Jakso määräytyy seuran jaksosuunnitelman mukaan (marras–joulu = Jakso1 jne.); jos käyttäjä käyttää eri jaksotusta tai jakso ei ole tiedossa, jätä jakso pois (`2026-Viikko49-Ti.pdf`).

## 2. Hae harjoitteet pankista

Pankki on julkinen repo `sibulius/futisvalmennus`:

```bash
git clone --depth 1 https://github.com/sibulius/futisvalmennus.git
```

- Lue `CLAUDE.md`, `sanasto.yml` ja `.claude/skills/harjoituspaiva-kokoaminen/SKILL.md`.
- Suodata `harjoitteet/*/harjoite.md` frontmatterin perusteella: `vaihe`, `alavaihe` (tekniikassa `peliteot`), `pelin_keskus.roolit` (esim. `1P`), `ika`. Ohita `_malli`.
- Lue valittujen harjoitteiden `harjoite.md` ja `variaatiot.md` kokonaan.
- Kaaviot: `python harjoitteet/<tunniste>/piirra_kaavio.py --png` → `kaavio.png` (vaatii `cairosvg`).
- Jos repoa ei saa haettua, kerro siitä käyttäjälle äläkä korvaa pankkia omilla harjoitteilla kysymättä.

## 3. Rakenne ja aikataulu

Rakenne (koko harjoitusvuoro on kenttäosaa, loppukoontia ei pidetä):

| Osa | Sisältö |
|---|---|
| Alkulämmittely | Pallollinen. Jos käyttäjä ei kiinnitä harjoitetta, merkitse koosteeseen "Pallollinen alkulämmittely – harjoite tarkentuu myöhemmin" ilman omaa sivua. |
| Orientaatio | Teeman tekniikkaa tai rooliin johdattava harjoite koko ryhmälle (esim. `prassaaminen-ruudussa`). |
| Rastit 1–3 | Pienestä keskuksesta laajempaan; ryhmät kiertävät 1 → 2 → 3. Rastien määrä = ryhmien määrä. |

Aikajako vuoron keston mukaan:

| Kesto | Alkulämmittely | Orientaatio | Rastit | Vaihdot ja juomatauko |
|---|---|---|---|---|
| 60 min | 10 min | 10 min | 3 × 12 min | 2 × 2 min |
| 75 min | 12 min | 12 min | 3 × 15 min | 2 × 3 min |
| 90 min (oletus) | 15 min | 15 min | 3 × 18 min | 2 × 3 min |

Muilla kestoilla jaa samassa suhteessa: lämmittely ja orientaatio kumpikin n. 1/6, rastit loput.

- Rastit päättyvät vuoron loppuun.
- Sovita pankin kestot ja alueet paikkaan ja aikatauluun. Kerro muutokset koostesivun Alue-rivillä (esim. "Sali: 13 × 15 m (pankissa 18 × 15 m)").
- Jos maalivahteja on, sijoita kaksi rastille, jossa on iso maali; muut pelaavat ryhmissään.
- Pallo mukana aina kun mahdollista.

## 4. Sisältösäännöt

- **Älä kirjoita valmentajien nimiä tai tehtäviä** – valmentajat jakavat tehtävät erikseen.
- Älä listaa pelaajia tai tasoryhmien kokoonpanoja.
- Tavoite pankin Tavoite-osiosta (tarvittaessa tiivistettynä). Kulku pankista tiivistettynä (enintään 5–6 kohtaa). Avainasiat (1–3, lihavoitu alku) valitaan pankin valmennuspisteistä.
- Pelin keskus pankin `pelin_keskus`-kentästä muodossa "tilanne · roolit" (esim. "2v1 · 1H, 2H"); jätetään pois, jos harjoitteella ei ole sitä (tekniikka- ja oheisharjoitteet).
- Lisää aina Kysymykset (3), vaikka ne puuttuisivat pankista.
- Harjoitesivulle **ei** tule painopistettä, perustietoja (kesto, pelaajat, valmentajat, välineet, alue), näkökulmia eikä helpotusta ja vaikeutusta.
- Terminologia: 1. puolustaja / 1P, "Pallo takaisin", "sisempi laitakaista".
- Kerro vastauksessa käyttäjälle, mitkä kohdat ovat omia lisäyksiä tai arvauksia (esim. salin koko, kysymykset).

## 5. Koostesivu (sivu 1) – lyhyt

- Otsikko: "Viikonpäivä p.k.vvvv – teema".
- Alaotsikko: Pelivaihe · Periaate · Paikka ja aika.
- Vaakataulukko: sarakkeet vasemmalta oikealle Alkulämmittely → Orientaatio → Rasti 1 → Rasti 2 → Rasti 3 (aika otsikossa). Rivit: Harjoite, Ydin (3–6 sanaa), Alue, Pelaajat.
- Enintään 2–3 lyhyttä huomiota alle (rastien kierto, maalivahdit, puhesääntö).

## 6. Harjoitesivut

Yksi sivu per harjoite, korttiasettelu:

- **Otsikkopalkki** (sininen): osa (esim. "Rasti 1") ja harjoitteen nimi; oikeassa reunassa merkit pelin keskus (esim. "1v1 · 1P", vain jos on) ja kellonaika.
- **Vasemmalla kortit** järjestyksessä: Tavoite (punainen), Kulku (sininen), Avainasiat pelaajille (vihreä), Kysymykset (keltainen).
- **Oikealla** iso kaavio ja sen alla pankin tunniste.

## 7. PDF:n tuottaminen

1. Kirjoita päivän tiedot tiedostoon `paiva.json` (rakenne alla).
2. Kirjoita alla oleva skripti tiedostoon `paivasuunnitelma_pdf.py` ja aja: `pip install weasyprint cairosvg --break-system-packages` ja `python paivasuunnitelma_pdf.py paiva.json YYYY-JaksoN-Viikkonn-Pv.pdf`.
3. Tarkista: `pdfinfo` → sivumäärä = 1 + harjoitteiden määrä. Jos sivuja on enemmän, harjoitesivu ei mahdu: tiivistä sen tekstiä (kulku, näkökulmat) tai pienennä kaavion `max-height`. Renderöi sivut (`pdftoppm -r 50 -png`) ja katso ne itse.
4. Lähetä PDF käyttäjälle ja kerro lyhyesti tehdyt sovitukset.

### paiva.json

```json
{
  "otsikko": "Tiistai 1.12.2026 – 1v1-puolustaminen",
  "alaotsikko": "<b>Pelivaihe:</b> Puolustaminen · <b>Periaate:</b> 1. puolustaja – Hidasta ja ohjaa · <b>Paikka:</b> liikuntasali 18.00–19.00",
  "alatunniste": "Harjoituspäivä · ti 1.12.2026",
  "huomiot": ["<b>Rastit:</b> kolme tasoryhmää kiertävät rastit 1 → 2 → 3, vaihdot ja juomatauko 2 min."],
  "osat": [
    {"osa": "Alkulämmittely", "aika": "18.00–18.10", "nimi": "Pallollinen alkulämmittely",
     "ydin": "Harjoite tarkentuu myöhemmin", "alue_lyhyt": "Koko sali", "pelaajat_lyhyt": "Kaikki"},
    {"osa": "Rasti 1", "aika": "18.20–18.32", "nimi": "Alueen puolustaminen 1v1", "tunniste": "alueen-puolustaminen-1v1",
     "ydin": "Ohjaa sivurajalle, riistä virheestä", "alue_lyhyt": "16 × 8 m", "pelaajat_lyhyt": "7–9",
     "kaavio": "/polku/futisvalmennus/harjoitteet/alueen-puolustaminen-1v1/kaavio.png",
     "pelin_keskus": "1v1 · 1P", "tavoite": "...",
     "kulku": ["..."], "avainasiat": ["<b>...</b> ..."], "kysymykset": ["...", "...", "..."]}
  ]
}
```

Osa ilman `tunniste`-kenttää näkyy vain koostesivulla (paikanvaraaja). `pelin_keskus` jätetään pois, jos harjoitteella ei ole sitä. Alatunnisteeseen joukkueen nimi vain, jos käyttäjä antaa sen; muuten pelkkä päivä.

### paivasuunnitelma_pdf.py

```python
"""Harjoituspäivän PDF (A4 vaaka): koostesivu + yksi sivu per harjoite.
Käyttö: python paivasuunnitelma_pdf.py paiva.json tulos.pdf"""
import json, sys, weasyprint

CSS = """
@page { size: A4 landscape; margin: 11mm 13mm 10mm 13mm;
  @bottom-right { content: "__ALA__ · s. " counter(page) "/" counter(pages); font: 7.5pt Arial; color: #666; } }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9.8pt; color: #111; line-height: 1.3; }
h1 { color: #b91c1c; font-size: 17pt; margin: 0 0 1mm 0; }
.sub { color: #333; font-size: 10pt; margin-bottom: 3mm; } .sub b { color: #1e3a8a; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #9ca3af; padding: 1.4mm 2mm; vertical-align: top; text-align: left; }
.kooste th { background: #1e3a8a; color: #fff; font-size: 10pt; }
.kooste th.rivi { background: #e5e7eb; color: #111; width: 25mm; }
.kooste td { font-size: 10.5pt; padding: 2.2mm 2.5mm; }
.kooste td.nimi { font-weight: bold; font-size: 11.5pt; color: #b91c1c; }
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
"""

def li(xs): return "".join(f"<li>{x}</li>" for x in xs)

def kooste(p):
    osat = p["osat"]
    head = "".join(f"<th>{o['osa']}<br><span style='font-weight:normal'>{o['aika']}</span></th>" for o in osat)
    def row(label, key, cls=""):
        return f"<tr><th class='rivi'>{label}</th>" + "".join(f"<td class='{cls}'>{o.get(key, '')}</td>" for o in osat) + "</tr>"
    return f"""<h1>{p['otsikko']}</h1><div class="sub">{p['alaotsikko']}</div>
<table class="kooste"><tr><th class="rivi"></th>{head}</tr>
{row('Harjoite','nimi','nimi')}{row('Ydin','ydin')}{row('Alue','alue_lyhyt')}{row('Pelaajat','pelaajat_lyhyt')}</table>
<ul class="huom">{li(p.get('huomiot', []))}</ul>"""

def sivu(o):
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

if __name__ == "__main__":
    p = json.load(open(sys.argv[1], encoding="utf-8"))
    sivut = "".join(sivu(o) for o in p["osat"] if o.get("tunniste"))  # paikanvaraajalle ei omaa sivua
    html = f"<html><head><meta charset='utf-8'><style>{CSS.replace('__ALA__', p['alatunniste'])}</style></head><body>{kooste(p)}{sivut}</body></html>"
    weasyprint.HTML(string=html).write_pdf(sys.argv[2])
    print(sys.argv[2])
```