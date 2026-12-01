---
name: "harjoitusjakso-pdf"
description: "Laadi jalkapallojoukkueen usean viikon harjoitusjakso harjoitepankista vaakasuuntaiseksi A4-PDF:ksi (jakson yhteenveto + viikot rullaavina riveinä). Käytä, kun pyydetään harjoitusjaksoa, jaksosuunnitelmaa tai usean viikon suunnitelmaa."
---

# Harjoitusjakso PDF:ksi

Tuottaa vaakasuuntaisen A4-PDF:n usean viikon harjoitusjaksosta: sivulla 1 jakson tavoite ja kortti jokaisesta alavaiheesta viikkokortteineen, sen jälkeen jokaisen viikon sisältö ylhäältä alas (2 viikkoa sivulla). Harjoituspäiviä ei toisteta viikoittain, koska ne ovat valmentajille tuttuja. PDF on **suunnitelmataso**: siinä ei ole harjoitesivuja. Viikon tarkka suunnitelma tehdään `harjoitusviikko-pdf`-skillillä viikon sisällön pohjalta. Harjoitteet haetaan **aina harjoitepankista**.

## 1. Kysy lähtötiedot

Poimi pyynnöstä se, mikä on jo annettu. **Kysy loput yhdellä kertaa ennen suunnittelua** (esim. AskUserQuestion-työkalulla):

1. **Jakson pituus viikkoina** (oletus **8**) ja **aloitusviikko** (ISO-viikko tai päivämäärä). Jakson numero tiedostonimeen, jos tiedossa.
2. **Päävaihe**: tarjoa `sanasto.yml`:n `vaiheet`-osion vaiheet näkyvillä nimillä.
3. **Alavaiheet**: tarjoa valitun päävaiheen alavaiheet ja kerro jokaisen kohdalla, montako harjoitetta pankissa on (pää- tai `myos_alavaiheet`-luokitus). Käyttäjä valitsee **2–4**.
4. **Pelaajamäärä**: oletus **18–24 pelaajaa** (3 ryhmää, 6–8 / ryhmä), ei erillisiä maalivahteja. Kysy, säädetäänkö.
5. **Harjoituspaikat** (liikuntasali, jalkapallohalli, ulkokenttä/tekonurmi ja tilan koko, jos tiedossa).
6. **Harjoituspäivät kellonaikoineen** (esim. ti 18.00–19.00 sali, to 17.30–19.00 halli). Kesto lasketaan kellonajoista. Oletus: sama viikkorytmi koko jakson ajan.
7. **Ikäluokka** (esim. U12). Suodata harjoitteet `ika`-kentällä ja sovita alueiden koot ja fysiikka ikään.
8. **Ottelut, lomat ja poikkeusviikot** jakson aikana (sarjaottelut, turnaukset, joululoma, salivuorojen tauot). Ne merkitään viikon riville.
9. **Maalivahtien määrä.** Ilman maalivahteja viimeistelyssä käytetään pikkumaaleja tai porttimaaleja.
10. **Valmentajien määrä** (vain määrä, ei nimiä). Rastien määrä = ryhmien määrä, enintään valmentajien määrä; muuten ryhmät yhdistetään.
11. **Lähtötaso ja mittarit:** mitä edellisessä jaksossa harjoiteltiin tai mitä joukkue jo osaa, ja millä jakson onnistumista mitataan. Jos mittareita ei anneta, ehdota 2–3 mitattavaa asiaa (esim. läpimurrot 1v1:ssä, onnistuneet syvyyssyötöt pelissä) ja kerro ne ehdotuksiksi.

**Kysy tarvittaessa** (kun asia tulee esiin tai vastauksissa on aukko):
- **Psyykkiset teemat ja puhesäännöt:** onko seuralla tai valmentajalla omat. Muuten skill ehdottaa ne.
- **Vaihtuva viikkorytmi:** vaihtuuko harjoituspaikka tai -aika kesken jakson (esim. sali → kenttä). Kerro muutos niiden viikkojen tavoitteessa ja sovita harjoitteet paikkaan.
- **Pääharjoite ilman `variaatiot.md`:tä:** kerro käyttäjälle, ettei helpotus- ja vaikeutustasoja ole pankissa, ja kysy, käytetäänkö harjoitetta perusmuodossa koko viikon vai valitaanko toinen. Älä keksi tasoja.

Kerro vastauksessa, mitä oletuksia käytettiin.

Tiedoston nimi: `YYYY-JaksoN.pdf` (esim. `2027-Jakso2.pdf`); jos jakson numeroa ei ole, `YYYY-Jakso-vkA-B.pdf` (esim. `2027-Jakso-vk2-9.pdf`).

## 2. Hae harjoitteet pankista

```bash
git clone --depth 1 https://github.com/sibulius/futisvalmennus.git
```

- Lue `CLAUDE.md`, `sanasto.yml` ja `.claude/skills/harjoitusviikko-pdf/SKILL.md`.
- Suodata `harjoitteet/*/harjoite.md` frontmatterin perusteella: `vaihe`, `alavaihe` + `myos_alavaiheet`, `pelin_keskus.tilanne` ja `roolit`. Ohita `_malli`.
- Ryhmittele valittujen alavaiheiden harjoitteet pelin keskuksen koon mukaan (1v1 → 2v1 → 2v2 → 3v2/3v3). Lue valittujen harjoitteiden `harjoite.md` ja `variaatiot.md`, jotta tiedät niiden alueen ja ryhmäkoon.
- Alkulämmittely-, tekniikka- ja fysiikkaharjoitteita voi käyttää orientaationa, jos ne tukevat alavaihetta.
- Jos repoa ei saa haettua, kerro siitä käyttäjälle äläkä korvaa pankkia omilla harjoitteilla kysymättä.

## 3. Jaa viikot alavaiheille

- Alavaiheet etenevät **pelin järjestyksessä** sanaston mukaan (esim. avaaminen → rakentaminen → murtautuminen → viimeistely), ellei käyttäjä anna muuta järjestystä.
- **Peräkkäiset lohkot + yhdistävä viikko:** viimeinen viikko on yhdistävä viikko, jossa kaikki alavaiheet ovat samassa harjoitteessa tai harjoituksessa. Muut viikot jaetaan alavaiheille tasan; ylimääräiset viikot annetaan ensimmäisille alavaiheille. Esim. 8 viikkoa ja 3 alavaihetta → 3 + 2 + 2 + 1 yhdistävä, 8 viikkoa ja 2 alavaihetta → 4 + 3 + 1.
- Jos jaksossa on alle 2 viikkoa alavaihetta kohden, kerro siitä käyttäjälle ja ehdota vähemmän alavaiheita tai pidempää jaksoa.
- **Lohkon sisällä** pelin keskus kasvaa viikko viikolta: 1v1 → 2v1 → 2v2 → 3v2/3v3. Kahden viikon lohkossa 1v1–2v1 → 2v2–3v3.
- **Viikon pääharjoite:** valitse jokaiselle viikolle yksi pankin harjoite, joka vastaa viikon alavaihetta ja pelin keskusta. Se toistuu **viikon jokaisessa harjoituksessa**, jotta pelaajat oppivat sen säännöt ja pääsevät keskittymään sisältöön. Viikkosuunnitelmassa pääharjoite vaikeutuu viikon aikana sen `variaatiot.md`:n mukaan (helpotus → perusmuoto → vaikeutus); jakson PDF:ssä näytetään vain harjoitteen nimi.
- **Tukevat harjoitteet** (yhteensä 2–4 viikossa) jaetaan **valmistaviin** (pienempi pelin keskus tai tekniikka/orientaatio, esim. 1v1 ennen 2v2-pääharjoitetta) ja **laajentaviin** (laajempi tai pelinomaisempi, esim. 3v3 tai peli). Ne ovat harjoituspäivien rastit ja orientaatio `harjoitusviikko-pdf`:n rakenteessa.
- Sovita harjoitteet paikkaan: salissa pienemmät alueet, ison maalin ja maalivahdin harjoitteet halliin tai kentälle.
- **Tukeva harjoite enintään kerran viikossa** (pääharjoite on ainoa, joka toistuu viikon sisällä). Edellisen viikon pääharjoite sopii seuraavan viikon tukevaksi harjoitteeksi. Jakson aikana sama harjoite saa toistua, kun se on eri viikolla ja vaikeutettuna (merkitse "(vaikeutus)").
- **Puuttuva harjoite:** jos pankista ei löydy sopivaa harjoitetta, kirjoita soluun kursiivilla esim. `<i>Pankista puuttuu 3v3-viimeistely</i>` äläkä keksi harjoitetta tilalle. Luettele aukot yhteenvedon huomioissa.
- **Viikon tavoite ja mittarit:** tavoite 2–3 lauseella (mitä pelaajat osaavat viikon lopussa, miten viikko etenee); mittarit 1–2 havaittavaa asiaa, yleensä pääharjoitteen onnistumisen mittarista.
- **Roolit ja avainasiat:** 3–5 roolia (1H, 2H, 3H, 1P, 2P, 3P tai harjoitteen erityisrooli, esim. päätypelaaja, kiinteä hyökkääjä, maalivahti) ja kullekin 1–2 avainasiaa, pääasiassa pääharjoitteen valmennuspisteistä. Puolustajien avainasiat kuvaavat alavaiheen vastinparia (`sanasto.yml`:n `vastinpari`).
- **Fysiikka, tekniikka, psyykkinen ja puhesääntö jokaiselle viikolle**, kukin 1 lauseella:
  - *Fysiikka:* alavaihetta tukeva ominaisuus `sanasto.yml`:n fysiikka-alavaiheista (nopeus, ketteryys, voima, kestävyys) + 1–2 pankin fysiikka- tai alkulämmittelyharjoitetta kursiivilla. Esim. rakentaminen → ketteryys, murtautuminen → nopeus.
  - *Tekniikka:* alavaiheen ydintaito tekniikka-alavaiheista (esim. vastaanotto, havainnointi, kuljettaminen, ohittaminen, laukominen) + 1–2 pankin tekniikkaharjoitetta kursiivilla. Nämä sopivat orientaatioksi.
  - *Psyykkinen:* yksi teema, esim. rohkeus pyytää palloa, uskallus yrittää uudelleen, rauhallisuus maalin edessä, kommunikointi (puhesääntö) tai itsearviointi.
  - *Puhesääntö:* lyhyt huuto, joka liittyy viikon teemaan (esim. "Käänny!", "Syvälle!", "Laukaise!").
  - Psyykkisiä teemoja ja puhesääntöjä ei ole sanastossa: ne ovat ehdotuksia, jotka kerrotaan käyttäjälle muokattaviksi. Jos käyttäjä antaa omat, käytä niitä.
- **Ottelu- ja lomaviikot:** kerro ne viikon tavoitteessa (esim. "Ottelu la – to:n harjoitus kevyempi"); lomaviikolla tavoitteeksi "Loma" ilman harjoitteita. Lyhentynyt viikko ei siirrä alavaiheiden lohkoja, ellei käyttäjä halua.
- Yhdistävän viikon viimeisessä harjoituksessa jakson mittarit (esim. maalit, läpimurrot, onnistuneet avaukset pelinomaisessa pelissä).

## 4. Sisältö

**Sivu 1 – alavaihekortit**
- Otsikko: "Harjoitusjakso N (vk A–B / vvvv) – Päävaihe".
- Alaotsikko: Päävaihe · Alavaiheet · Kesto (viikot, harjoitusten määrä) · Ikä · Pelaajat ja MV · Valmentajat.
- **Jakson tavoite** 1–2 lauseella ja samassa laatikossa **Mittarit** (2–3).
- **Kortti per alavaihe** (vierekkäin, yhdistävä viikko viimeisenä, skripti värittää): nimi ja viikot, tavoite `sanasto.yml`:stä (1 lause) ja sen sisällä **viikkokortti jokaisesta alavaiheen viikosta nousevassa järjestyksessä**: viikko ja päivämäärät, viikon tavoite ja mittarit.
- Enintään 2 huomiota korttien alla (pankin aukot, ottelut). Tekstit lyhyiksi, jotta sivu mahtuu yhdelle sivulle.

**Sivut 2– – viikkojen sisältö (2 viikkoa sivulla)**, jokainen viikko taulukkona:
1. Otsikkorivi (15 pt, alavaiheen värillä): viikko, päivämäärät, alavaihe, pelin keskus.
2. **Viikon tavoite** omassa solussaan, korostettuna.
3. Neljä solua: **Fysiikka · Tekniikka · Psyykkinen · Puhesääntö**.
4. Kaksi yhtä leveää solua: vasemmalla **Harjoitteet** yksisarakkeisena taulukkona pelkillä nimillä järjestyksessä valmistavat → ★ pääharjoite (korostettu) → laajentavat; oikealla **Roolit ja avainasiat** rooli per rivi (hyökkääjät punaisella, puolustajat sinisellä).
5. **Mittarit.**
- Kaikki teksti otsikkoriviä lukuun ottamatta samalla fonttikoolla (8,8 pt).
- Ei pelaajien nimiä, valmentajien nimiä eikä muita joukkuekohtaisia tietoja.

## 5. PDF:n tuottaminen

1. Laske viikkojen päivämäärät Pythonilla: `datetime.date.fromisocalendar(vuosi, viikko, 1)` ja `(..., 7)` → muoto `11.1.–17.1.`.
2. Kirjoita tiedot tiedostoon `jakso.json` (rakenne alla).
3. Kirjoita alla oleva skripti tiedostoon `jaksosuunnitelma_pdf.py` ja aja: `pip install weasyprint --break-system-packages` ja `python jaksosuunnitelma_pdf.py jakso.json YYYY-JaksoN.pdf`.
4. Tarkista: `pdfinfo` → sivumäärä = skriptin tulostama odotettu määrä (1 + viikot / 2 ylöspäin pyöristettynä). Jos sivuja on enemmän, etusivun kortit tai jokin viikko ei mahdu: lyhennä tavoitteita, avainasioita tai mittareita. Renderöi sivut (`pdftoppm -r 50 -png`) ja katso ne itse.
5. Lähetä PDF käyttäjälle ja kerro lyhyesti: viikkojen jako alavaiheille, eteneminen, pankin aukot ja mitkä kohdat ovat omia lisäyksiä tai arvauksia (esim. painopisteiden muotoilu, mittarit, salin koko).

### jakso.json

```json
{
 "otsikko": "Harjoitusjakso 2 (vk 2–9 / 2027) – Hyökkääminen",
 "alaotsikko": "<b>Päävaihe:</b> Hyökkääminen · <b>Alavaiheet:</b> Rakentaminen, Murtautuminen, Viimeistely · <b>Kesto:</b> 8 viikkoa, 24 harjoitusta · <b>Ikä:</b> U12 · <b>Pelaajat:</b> 20 (3 ryhmää) + 2 MV · <b>Valmentajat:</b> 3",
 "alatunniste": "Harjoitusjakso 2 / 2027",
 "tavoite": "Joukkue vie pallon keskialueen linjojen läpi, murtautuu ... viimeinen viikko yhdistää kaikki.",
 "mittarit": "läpimurrot 1v1-tilanteista, onnistuneet syvyyssyötöt pelissä, laukaukset maalia kohti",
 "alavaiheet": [
  {
   "nimi": "Rakentaminen",
   "viikot": "vk 2–4",
   "kuvaus": "Pallon vieminen linjojen läpi keskialueella, pelisuunnan ja painopisteen vaihto."
  },
  {
   "nimi": "Yhdistävä viikko",
   "viikot": "vk 9",
   "yhdistava": true,
   "kuvaus": "Kaikki alavaiheet samassa harjoitteessa ..."
  }
 ],
 "huomiot": [
  "<b>Pankin aukot:</b> 3v3-viimeistelyharjoite puuttuu (vk 8), merkitty kursiivilla."
 ],
 "viikot": [
  {
   "viikko": 2,
   "paivat": "11.1.–17.1.2027",
   "alavaihe": "Rakentaminen",
   "pelin_keskus": "1v1–2v2",
   "tavoite": "Keskipelaajat irtautuvat puolustajan varjosta syöttölinjalle ja ottavat ensimmäisen kosketuksen avoimella vartalolla menosuuntaan. Viikon lopussa vapautuminen onnistuu myös, kun puolustajat saavat riistää.",
   "fysiikka": "Ketteryys: lyhyet suunnanmuutokset irtautumisessa (<i>Suunnanmuutokset KPS</i>).",
   "tekniikka": "Vastaanotto avoimella vartalolla molemmilla jaloilla, katse olan yli ennen vastaanottoa.",
   "psyykkinen": "Rohkeus pyytää palloa myös paineessa.",
   "puhesaanto": "\"Aikaa!\" / \"Käänny!\" vastaanottajalle.",
   "valmistavat": [
    "Selkä hyökkäyssuuntaan 1v1",
    "Havainnointi värikartioilla"
   ],
   "paaharjoite": "Vapautuminen varjosta 2v2",
   "laajentavat": [
    "Pallokaaos varjossa",
    "Loppupeli 2v2"
   ],
   "roolit": [
    [
     "1H",
     "Liiku ulos varjosta ennen syöttöä, avaa vartalo ja ota ensimmäinen kosketus menosuuntaan molemmilla jaloilla."
    ],
    [
     "2H",
     "Ota kulma 1H:hon, jotta syöttövaihtoehto on aina tarjolla."
    ],
    [
     "Päätypelaaja",
     "Katso ennen syöttöä, kumpi keskipelaaja on vapaana; syötä etummaiselle jalalle."
    ]
   ],
   "mittarit": "Pallo päädystä toiseen useammin kuin puolustajat riistävät (pääharjoite, vaikeutus). Onnistuneet käännökset 1v1:ssä."
  }
 ]
}
```

- `viikot[].alavaihe` on täsmälleen sama nimi kuin `alavaiheet[].nimi` (väri haetaan sen perusteella). Yhdistävällä viikolla `"yhdistava": true` → harmaa.
- `valmistavat` ja `laajentavat` ovat listoja harjoitteiden nimistä pankin `nimi`-kentän mukaan; puuttuva harjoite kursiivilla, esim. `"<i>Pankista puuttuu 3v3-viimeistely</i>"`.
- `roolit` on lista pareja `[rooli, avainasiat]`. Rooli, jossa on vain P-kirjain (1P, "2P, 3P"), näkyy sinisellä, vain H-kirjain punaisella, muut ruskealla.
- `fysiikka`, `tekniikka`, `psyykkinen`, `puhesaanto`, `tavoite` ja `mittarit` ovat viikkokohtaisia tekstejä (HTML sallittu, esim. `<i>` pankin harjoitteen nimelle).
- Joukkueen nimi alatunnisteeseen vain, jos käyttäjä antaa sen.

### jaksosuunnitelma_pdf.py

```python
"""Harjoitusjakson PDF (A4 vaaka): etusivulla alavaihekortit, joissa viikkokortit
(tavoite ja mittarit), sen jälkeen viikkojen sisältö, 2 viikkoa sivulla.
Käyttö: python jaksosuunnitelma_pdf.py jakso.json tulos.pdf"""
import json, sys, weasyprint

VARIT = [("#1e3a8a", "#dbe4f5"), ("#b91c1c", "#f8dede"), ("#b45309", "#f6e7d3"), ("#047857", "#d5efe5")]
YHD = ("#374151", "#e5e7eb")  # yhdistävä viikko

CSS = """
@page { size: A4 landscape; margin: 10mm 12mm 9mm 12mm;
 @bottom-right { content: "ALATUNNISTE · s. " counter(page) "/" counter(pages); font: 7.5pt Arial; color: #666; } }
body { font-family: Arial, Helvetica, sans-serif; font-size: 9.4pt; color: #111; line-height: 1.28; margin: 0; }
h1 { color: #b91c1c; font-size: 17pt; margin: 0 0 1mm; }
.sub { font-size: 9.6pt; margin-bottom: 2.5mm; } .sub b { color: #1e3a8a; }
.tavoite { border-left: 3px solid #b91c1c; background: #fef2f2; padding: 1.6mm 3mm; font-size: 9.8pt; }
.kortit { display: flex; gap: 3mm; margin-top: 3.5mm; }
.kortti { flex: 1; border: 1px solid; }
.kortti .ots { color: #fff; font-weight: bold; padding: 1.8mm 2.5mm; font-size: 11pt; }
.kortti .ots span { font-weight: normal; font-size: 8.5pt; }
.kortti .sis { padding: 1.6mm 2.5mm 2mm; font-size: 8pt; line-height: 1.22; }
.vkortti { background: #fff; border-left: 2.5px solid; padding: 1.1mm 1.8mm; margin-top: 1.5mm; }
.vkortti .vo { font-weight: bold; font-size: 8.6pt; margin-bottom: 0.4mm; } .vkortti .vo span { font-weight: normal; color: #555; font-size: 7.6pt; }
.vkortti .vm { margin-top: 0.6mm; color: #333; }
.huom { font-size: 8.8pt; margin-top: 2mm; } ul { margin: 0; padding-left: 5mm; }
table { border-collapse: collapse; width: 100%; }
.star { color: #b91c1c; }
.vkt { width: 100%; border-collapse: collapse; margin-bottom: 3mm; page-break-inside: avoid; table-layout: fixed; font-size: 8.8pt; line-height: 1.25; }
.vkt.uusi { page-break-before: always; }
.vkt > tbody > tr > td { border: 1px solid #9ca3af; vertical-align: top; padding: 1.4mm 2.2mm; }
.vkt .wots td { color: #fff; font-size: 15pt; font-weight: bold; padding: 1.5mm 2.5mm; }
.vkt .wots span { font-weight: normal; }
.vkt .wtav td { border-left: 4px solid #b91c1c; background: #fef2f2; } .vkt .wtav b { color: #b91c1c; }
.vkt .wlo td { background: #f3f4f6; } .vkt .wlo b { display: block; color: #1e3a8a; margin-bottom: 0.3mm; }
.vkt .wotsikko { font-weight: bold; color: #1e3a8a; margin-bottom: 0.8mm; }
.vkt .harj, .vkt .roolit { width: 100%; border-collapse: collapse; }
.vkt .harj td, .vkt .roolit td { border: 1px solid #cbd5e1; padding: 1.2mm 2mm; vertical-align: top; }
.vkt .harj .rooli { color: #555; } .vkt .harj .n { font-weight: bold; } .vkt .harj tr.paa td { border-left: 3px solid; }
.vkt .roolit td.r { width: 24mm; font-weight: bold; }
.vkt .wmit b { color: #1e3a8a; }
"""


def li(xs): return "".join(f"<li>{x}</li>" for x in xs)


def varit(j):
    return {a["nimi"]: YHD if a.get("yhdistava") else VARIT[i % len(VARIT)] for i, a in enumerate(j["alavaiheet"])}


def etusivu(j, vari):
    kortit = ""
    for a in j["alavaiheet"]:
        tumma, vaalea = vari[a["nimi"]]
        vkt = [w for w in j["viikot"] if w["alavaihe"] == a["nimi"]]
        vkk = "".join(f"""<div class='vkortti' style='border-color:{tumma}'>
<div class='vo' style='color:{tumma}'>Viikko {w['viikko']} <span>{w['paivat']}</span></div>
<div><b>Tavoite:</b> {w.get('tavoite', '')}</div><div class='vm'><b>Mittarit:</b> {w.get('mittarit', '')}</div></div>""" for w in vkt)
        kortit += f"""<div class='kortti' style='border-color:{tumma};background:{vaalea}'>
<div class='ots' style='background:{tumma}'>{a['nimi']}<br><span>{a['viikot']}</span></div>
<div class='sis'><div>{a['kuvaus']}</div>{vkk}</div></div>"""
    mit = f"<br><b>Mittarit:</b> {j['mittarit']}" if j.get("mittarit") else ""
    return f"""<h1>{j['otsikko']}</h1><div class='sub'>{j['alaotsikko']}</div>
<div class='tavoite'><b>Jakson tavoite:</b> {j['tavoite']}{mit}</div>
<div class='kortit'>{kortit}</div>
<ul class='huom'>{li(j.get('huomiot', []))}</ul>"""



def rooliväri(k):
    if "P" in k and "H" not in k: return "#1e3a8a"
    if "H" in k and "P" not in k: return "#b91c1c"
    return "#92400e"


def viikkosivut(j, vari):
    out = ""
    for i, w in enumerate(j["viikot"]):
        c, v = vari[w["alavaihe"]]
        h = "".join(f"<tr><td><span class='rooli'>Valmistava:</span> <span class='n'>{n}</span></td></tr>" for n in w.get("valmistavat", []))
        h += (f"<tr class='paa' style='background:{v}'><td style='border-left-color:{c}'><span class='rooli' style='color:{c};font-weight:bold'>Pääharjoite:</span> "
              f"<span class='n'><span class='star'>★</span> {w['paaharjoite']}</span></td></tr>")
        h += "".join(f"<tr><td><span class='rooli'>Laajentava:</span> <span class='n'>{n}</span></td></tr>" for n in w.get("laajentavat", []))
        r = "".join(f"<tr><td class='r' style='color:{rooliväri(k)}'>{k}</td><td>{t}</td></tr>" for k, t in w["roolit"])
        out += f"""<table class='vkt{' uusi' if i % 2 == 0 else ''}'>
<colgroup><col style='width:25%'><col style='width:25%'><col style='width:25%'><col style='width:25%'></colgroup>
<tr class='wots'><td colspan='4' style='background:{c};border-color:{c}'>Viikko {w['viikko']} <span>{w['paivat']} · {w['alavaihe']} · pelin keskus {w['pelin_keskus']}</span></td></tr>
<tr class='wtav'><td colspan='4'><b>Viikon tavoite:</b> {w['tavoite']}</td></tr>
<tr class='wlo'><td><b>Fysiikka</b>{w['fysiikka']}</td><td><b>Tekniikka</b>{w['tekniikka']}</td><td><b>Psyykkinen</b>{w['psyykkinen']}</td><td><b>Puhesääntö</b>{w['puhesaanto']}</td></tr>
<tr><td colspan='2'><div class='wotsikko'>Harjoitteet</div><table class='harj'>{h}</table></td>
<td colspan='2'><div class='wotsikko'>Roolit ja avainasiat</div><table class='roolit'>{r}</table></td></tr>
<tr class='wmit'><td colspan='4'><b>Mittarit:</b> {w['mittarit']}</td></tr></table>"""
    return out

if __name__ == "__main__":
    j = json.load(open(sys.argv[1], encoding="utf-8"))
    vari = varit(j)
    css = CSS.replace("ALATUNNISTE", j["alatunniste"].replace('"', "'"))
    html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{etusivu(j, vari)}{viikkosivut(j, vari)}</body></html>"
    weasyprint.HTML(string=html).write_pdf(sys.argv[2])
    print(sys.argv[2], "– odotettu sivumäärä", 1 + -(-len(j["viikot"]) // 2))
```
