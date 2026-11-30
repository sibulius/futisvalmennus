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
- Suodata `harjoitteet/*/harjoite.md` frontmatterin perusteella: `vaihe`, `alavaihe` + `myos_alavaiheet`, `pelin_keskus.roolit` (esim. `1P`), `ika`. Ohita `_malli`.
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
- Sovita pankin kestot ja alueet paikkaan ja aikatauluun. Kerro muutokset alue-rivillä (esim. "Sali: 13 × 15 m (pankissa 18 × 15 m)").
- Jos maalivahteja on, sijoita kaksi rastille, jossa on iso maali; muut pelaavat ryhmissään.
- Pallo mukana aina kun mahdollista.

## 4. Sisältösäännöt

- **Älä kirjoita valmentajien nimiä tai tehtäviä** – valmentajat jakavat tehtävät erikseen. Harjoitesivulla näytetään vain tarvittava valmentajamäärä.
- Älä listaa pelaajia tai tasoryhmien kokoonpanoja.
- Kulku ja helpotus/vaikeutus pankista tiivistettynä. Avainasiat (1–3, lihavoitu alku) valitaan pankin valmennuspisteistä.
- Lisää aina nämä osat, vaikka ne puuttuisivat pankista: Näkökulmat (Tekninen, Taktinen, Fyysinen, Psyykkinen + Puhesääntö), Kysymykset (3), Mittari.
- Terminologia: 1. puolustaja / 1P, "Pallo takaisin", "sisempi laitakaista".
- Kerro vastauksessa käyttäjälle, mitkä kohdat ovat omia lisäyksiä tai arvauksia (esim. salin koko, kysymykset).

## 5. Koostesivu (sivu 1) – lyhyt

- Otsikko: "Viikonpäivä p.k.vvvv – teema".
- Alaotsikko: Pelivaihe · Periaate · Paikka ja aika.
- Vaakataulukko: sarakkeet vasemmalta oikealle Alkulämmittely → Orientaatio → Rasti 1 → Rasti 2 → Rasti 3 (aika otsikossa). Rivit: Harjoite, Ydin (3–6 sanaa), Alue, Pelaajat.
- Enintään 2–3 lyhyttä huomiota alle (rastien kierto, maalivahdit, puhesääntö).

## 6. Harjoitesivut

Yksi sivu per harjoite: otsikko "Osa: Nimi" + aika, painopiste, vasemmalla kaavio ja Perustiedot (Kesto, Pelaajat, Valmentajat = määrä, Välineet, Alue), oikealla Kulku, Avainasiat, Näkökulmat, Kysymykset, Mittari, Helpotus ja vaikeutus sekä pankin tunniste.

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
     "painopiste": "...", "kaavio": "/polku/futisvalmennus/harjoitteet/alueen-puolustaminen-1v1/kaavio.png",
     "kesto": "12 min: ...", "pelaajat": "7–9 (2 pelaa, muut vaihdossa)", "valmentajat": "1",
     "valineet": "...", "alue": "16 × 8 m ...",
     "kulku": ["..."], "avainasiat": ["<b>...</b> ..."],
     "nakokulmat": [["Tekninen", "..."], ["Taktinen", "..."], ["Fyysinen", "..."], ["Psyykkinen", "..."], ["Puhesääntö", "..."]],
     "kysymykset": ["...", "...", "..."], "mittari": "...", "helpotus": "...", "vaikeutus": "..."}
  ]
}
```

Osa ilman `tunniste`-kenttää näkyy vain koostesivulla (paikanvaraaja). Alatunnisteeseen joukkueen nimi vain, jos käyttäjä antaa sen; muuten pelkkä päivä.

### paivasuunnitelma_pdf.py

```python
"""Harjoituspäivän PDF (A4 vaaka): koostesivu + yksi sivu per harjoite.
Käyttö: python paivasuunnitelma_pdf.py paiva.json tulos.pdf"""
import json, sys, weasyprint

CSS = """
@page { size: A4 landscape; margin: 11mm 13mm 10mm 13mm;
  @bottom-right { content: "__ALA__ · s. " counter(page) "/" counter(pages); font: 7.5pt Arial; color: #666; } }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9.4pt; color: #111; line-height: 1.3; }
h1 { color: #b91c1c; font-size: 17pt; margin: 0 0 1mm 0; }
h2 { color: #1e3a8a; font-size: 10.5pt; margin: 2.6mm 0 1mm 0; }
.sub { color: #333; font-size: 10pt; margin-bottom: 3mm; } .sub b { color: #1e3a8a; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #9ca3af; padding: 1.4mm 2mm; vertical-align: top; text-align: left; }
.kooste th { background: #1e3a8a; color: #fff; font-size: 10pt; }
.kooste th.rivi { background: #e5e7eb; color: #111; width: 25mm; }
.kooste td { font-size: 10.5pt; padding: 2.2mm 2.5mm; }
.kooste td.nimi { font-weight: bold; font-size: 11.5pt; color: #b91c1c; }
.huom { margin-top: 3mm; font-size: 9pt; } .huom li { margin-bottom: 0.6mm; }
.sivu { page-break-before: always; }
.cols { display: flex; gap: 6mm; } .vasen { width: 44%; } .oikea { width: 56%; }
.vasen img { max-width: 100%; max-height: 84mm; display: block; margin: 0 auto; border: 1px solid #ccc; }
.perus td { font-size: 9pt; padding: 1mm 1.8mm; }
.perus td:first-child { font-weight: bold; width: 24mm; background: #f3f4f6; }
ol, ul { margin: 0; padding-left: 5mm; } li { margin-bottom: 0.5mm; }
.nak td { font-size: 8.8pt; padding: 1mm 1.8mm; }
.nak td:first-child { font-weight: bold; width: 20mm; background: #f3f4f6; }
.lahde { font-size: 8pt; color: #555; margin-top: 1.5mm; }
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
    nak = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in o["nakokulmat"])
    return f"""<div class="sivu">
<h1>{o['osa']}: {o['nimi']} <span style="font-size:10pt;color:#555;font-weight:normal">{o['aika']}</span></h1>
<div class="sub"><b>Painopiste:</b> {o['painopiste']}</div>
<div class="cols"><div class="vasen">
 <img src="file://{o['kaavio']}">
 <h2>Perustiedot</h2><table class="perus">
  <tr><td>Kesto</td><td>{o['kesto']}</td></tr><tr><td>Pelaajat</td><td>{o['pelaajat']}</td></tr>
  <tr><td>Valmentajat</td><td>{o['valmentajat']}</td></tr><tr><td>Välineet</td><td>{o['valineet']}</td></tr>
  <tr><td>Alue</td><td>{o['alue']}</td></tr></table>
</div><div class="oikea">
 <h2 style="margin-top:0">Kulku</h2><ol>{li(o['kulku'])}</ol>
 <h2>Avainasiat pelaajille</h2><ol>{li(o['avainasiat'])}</ol>
 <h2>Näkökulmat</h2><table class="nak">{nak}</table>
 <h2>Kysymykset</h2><ul>{li(o['kysymykset'])}</ul>
 <h2>Mittari</h2><div>{o['mittari']}</div>
 <h2>Helpotus ja vaikeutus</h2><div><b>Helpotus:</b> {o['helpotus']}<br><b>Vaikeutus:</b> {o['vaikeutus']}</div>
 <div class="lahde">Harjoitepankki: {o['tunniste']}</div>
</div></div></div>"""

if __name__ == "__main__":
    p = json.load(open(sys.argv[1], encoding="utf-8"))
    sivut = "".join(sivu(o) for o in p["osat"] if o.get("tunniste"))  # paikanvaraajalle ei omaa sivua
    html = f"<html><head><meta charset='utf-8'><style>{CSS.replace('__ALA__', p['alatunniste'])}</style></head><body>{kooste(p)}{sivut}</body></html>"
    weasyprint.HTML(string=html).write_pdf(sys.argv[2])
    print(sys.argv[2])
```