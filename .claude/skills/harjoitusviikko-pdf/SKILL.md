---
name: "harjoitusviikko-pdf"
description: "Laadi jalkapallojoukkueen harjoitusviikon suunnitelma harjoitepankista yhdeksi vaakasuuntaiseksi A4-PDF:ksi (viikon yhteenveto + jokainen harjoituspäivä omille sivuilleen). Käytä, kun pyydetään viikkosuunnitelmaa tai usean harjoituksen suunnitelmaa."
---

# Harjoitusviikon suunnitelma PDF:ksi

Tuottaa yhden vaakasuuntaisen A4-PDF:n: sivulla 1 viikon yhteenveto, sen jälkeen jokainen harjoituspäivä omilla sivuillaan samalla tavalla kuin `harjoituspaiva-pdf`-skill tekee (päivän koostesivu + harjoite per sivu). Harjoitteet haetaan **aina ensin harjoitepankista**.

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
- Suodata `harjoitteet/*/harjoite.md` frontmatterin perusteella: `vaihe`, `alavaihe` + `myos_alavaiheet`, `pelin_keskus.roolit`, `ika`. Ohita `_malli`.
- Lue valittujen harjoitteiden `harjoite.md` ja `variaatiot.md` kokonaan.
- Kaaviot: `python harjoitteet/<tunniste>/piirra_kaavio.py --png` → `kaavio.png` (vaatii `cairosvg`). Jos piirtoskriptiä ei ole, muunna `kaavio.svg` PNG:ksi cairosvg:llä.
- Jos repoa ei saa haettua, kerro siitä käyttäjälle äläkä korvaa pankkia omilla harjoitteilla kysymättä.

## 3. Suunnittele viikon eteneminen

- Viikon aihe on yhteinen; jokaiselle päivälle oma **painopiste**, joka etenee pienestä pelin keskuksesta laajempaan: esim. 1. harjoitus 1v1 (1H/1P) → 2. harjoitus 2v1/2v2 (1H–2H) → 3. harjoitus 3v2/3v3 (1H–3H). Kahdella harjoituksella: 1v1–2v1 → 2v2–3v3.
- **Sama harjoite enintään kerran viikossa.** Jos pankissa ei ole tarpeeksi sopivia, toista harjoite vaikeutuksella ja kerro siitä käyttäjälle, tai ehdota uuden harjoitteen laatimista.
- Pankissa on etenevä sarja usein samalla kentällä (esim. `lapimurto-pikkumaaleihin-1v1` → `-2v1`): käytä sarjoja peräkkäisinä päivinä.
- Sovita harjoitteet päivän paikkaan: salissa pienemmät alueet, ison maalin rastit sinne, missä maalivahdit ovat.
- Jos viikolla on ottelu, viimeinen harjoitus ennen ottelua on lyhyempi tai kevyempi.

## 4. Laadi jokainen päivä harjoituspaiva-pdf:n säännöillä

Lataa `harjoituspaiva-pdf`-skill, jos se on käytettävissä, ja noudata sen kohtia 3–6 jokaiselle päivälle. Tiivistettynä:

- **Rakenne:** Alkulämmittely (pallollinen; ilman kiinnitettyä harjoitetta paikanvaraaja "Pallollinen alkulämmittely – harjoite tarkentuu myöhemmin" ilman omaa sivua) → Orientaatio (tekniikka tai rooliin johdattava harjoite koko ryhmälle) → Rastit 1–3 (ryhmät kiertävät, rastien määrä = ryhmien määrä).
- **Aikajako:** 60 min = 10 + 10 + 3 × 12 + 2 × 2 · 75 min = 12 + 12 + 3 × 15 + 2 × 3 · 90 min = 15 + 15 + 3 × 18 + 2 × 3. Muilla kestoilla lämmittely ja orientaatio n. 1/6 kumpikin, rastit loput. Rastit päättyvät vuoron loppuun.
- Kerro alueen muutokset alue-rivillä (esim. "Sali: 13 × 10 m (pankissa 18 × 15 m)").
- Ei valmentajien nimiä tai tehtäviä (vain määrä), ei pelaajalistoja.
- Harjoitesivulle aina: Kulku, Avainasiat (1–3, lihavoitu alku), Näkökulmat (Tekninen, Taktinen, Fyysinen, Psyykkinen + Puhesääntö), Kysymykset (3), Mittari, Helpotus ja vaikeutus, pankin tunniste.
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
4. Lähetä PDF käyttäjälle ja kerro lyhyesti: viikon eteneminen, tehdyt sovitukset (alueet, maalivahdit) ja mitkä kohdat ovat omia lisäyksiä tai arvauksia (esim. salin koko, kysymykset, näkökulmat).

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
         "painopiste": "...", "kaavio": "/polku/futisvalmennus/harjoitteet/hyokkaaminen-alueelle-1v1/kaavio.png",
         "kesto": "12 min: ...", "pelaajat": "6 (2 pelaa, 4 vaihdossa)", "valmentajat": "1",
         "valineet": "...", "alue": "...",
         "kulku": ["..."], "avainasiat": ["<b>...</b> ..."],
         "nakokulmat": [["Tekninen", "..."], ["Taktinen", "..."], ["Fyysinen", "..."], ["Psyykkinen", "..."], ["Puhesääntö", "..."]],
         "kysymykset": ["...", "...", "..."], "mittari": "...", "helpotus": "...", "vaikeutus": "..."}
      ]
    }
  ]
}
```

Jokaisen päivän kentät `otsikko` … `osat` ovat samat kuin harjoituspaiva-pdf:n `paiva.json`:ssa; `lyhyt`, `aika_paikka`, `pelaajat_lyhyt` ja `painopiste_lyhyt` näkyvät viikon yhteenvedossa. Osa ilman `tunniste`-kenttää näkyy vain koosteissa. Alatunniste vaihtuu sivuittain päivän mukaan. Joukkueen nimi alatunnisteeseen vain, jos käyttäjä antaa sen.

### viikkosuunnitelma_pdf.py

```python
"""Harjoitusviikon PDF (A4 vaaka): viikon yhteenveto + jokaiselle päivälle
koostesivu ja yksi sivu per harjoite.
Käyttö: python viikkosuunnitelma_pdf.py viikko.json tulos.pdf"""
import json, sys, weasyprint

CSS = """
@page { size: A4 landscape; margin: 11mm 13mm 10mm 13mm;
  @bottom-right { content: string(ala) " · s. " counter(page) "/" counter(pages); font: 7.5pt Arial; color: #666; } }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9.4pt; color: #111; line-height: 1.3; }
.ala { string-set: ala content(); height: 0; overflow: hidden; font-size: 0; }
h1 { color: #b91c1c; font-size: 17pt; margin: 0 0 1mm 0; }
h2 { color: #1e3a8a; font-size: 10.5pt; margin: 2.6mm 0 1mm 0; }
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
.cols { display: flex; gap: 6mm; } .vasen { width: 44%; } .oikea { width: 56%; }
.vasen img { max-width: 100%; max-height: 84mm; display: block; margin: 0 auto; border: 1px solid #ccc; }
.perus td { font-size: 9pt; padding: 1mm 1.8mm; }
.perus td:first-child { font-weight: bold; width: 24mm; background: #f3f4f6; }
ol, ul { margin: 0; padding-left: 5mm; } li { margin-bottom: 0.5mm; }
.nak td { font-size: 8.8pt; padding: 1mm 1.8mm; }
.nak td:first-child { font-weight: bold; width: 20mm; background: #f3f4f6; }
.lahde { font-size: 8pt; color: #555; margin-top: 1.5mm; }
/* Päivät vuorotellen valkoinen ja vaaleanharmaa: viikkotaulukon sarakkeet ja päivän sivut */
@page harmaa { background: #e9ecef; }
.harmaa { page: harmaa; }
.viikko td.pv-harmaa { background: #e9ecef; }
.harmaa .kooste td, .harmaa .perus td, .harmaa .nak td { background: #fff; }
.harmaa .perus td:first-child, .harmaa .nak td:first-child { background: #f3f4f6; }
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
