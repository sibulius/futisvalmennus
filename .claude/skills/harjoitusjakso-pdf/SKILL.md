---
name: "harjoitusjakso-pdf"
description: "Laadi jalkapallojoukkueen usean viikon harjoitusjakso harjoitepankista vaakasuuntaiseksi A4-PDF:ksi (jakson yhteenveto + viikot rullaavina riveinä). Käytä, kun pyydetään harjoitusjaksoa, jaksosuunnitelmaa tai usean viikon suunnitelmaa."
---

# Harjoitusjakso PDF:ksi

Tuottaa vaakasuuntaisen A4-PDF:n usean viikon harjoitusjaksosta: sivulla 1 jakson tavoite ja kortti jokaisesta alavaiheesta, sen jälkeen viikot rullaavina riveinä ylhäältä alas (4 viikkoa sivulla). PDF on **suunnitelmataso**: siinä ei ole harjoitesivuja. Viikon tarkka suunnitelma tehdään `harjoitusviikko-pdf`-skillillä jakson rivin pohjalta. Harjoitteet haetaan **aina harjoitepankista**.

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
- **Vaihtuva viikkorytmi:** vaihtuuko harjoituspaikka tai -aika kesken jakson (esim. sali → kenttä). Merkitse muutos niiden viikkojen soluihin (`paikka`).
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
- **Viikon pääharjoite:** valitse jokaiselle viikolle yksi pankin harjoite, joka vastaa viikon alavaihetta ja pelin keskusta. Se toistuu **viikon jokaisessa harjoituksessa**, jotta pelaajat oppivat sen säännöt ja pääsevät keskittymään sisältöön. Pääharjoite vaikeutuu viikon aikana sen `variaatiot.md`:n mukaan: 3 harjoitusta → helpotus → perusmuoto → vaikeutus, 2 harjoitusta → perusmuoto → vaikeutus, 4 harjoitusta → helpotus → perusmuoto → perusmuoto → vaikeutus.
- **Tukevat harjoitteet** (1–2 per harjoitus) valmistavat pääharjoitteeseen tai laajentavat sitä: viikon alussa pienempi pelin keskus tai tekniikka/orientaatio (esim. 1v1 ennen 2v2-pääharjoitetta), viikon lopussa laajempi tai pelinomaisempi (esim. 3v3 tai peli). Pääharjoite ja tukevat harjoitteet ovat harjoituspäivän rastit ja orientaatio `harjoitusviikko-pdf`:n rakenteessa.
- Sovita harjoitteet paikkaan: salissa pienemmät alueet, ison maalin ja maalivahdin harjoitteet halliin tai kentälle.
- **Tukeva harjoite enintään kerran viikossa** (pääharjoite on ainoa, joka toistuu viikon sisällä). Edellisen viikon pääharjoite sopii seuraavan viikon tukevaksi harjoitteeksi. Jakson aikana sama harjoite saa toistua, kun se on eri viikolla ja vaikeutettuna (merkitse "(vaikeutus)").
- **Puuttuva harjoite:** jos pankista ei löydy sopivaa harjoitetta, kirjoita soluun kursiivilla esim. `<i>Pankista puuttuu 3v3-viimeistely</i>` äläkä keksi harjoitetta tilalle. Luettele aukot yhteenvedon huomioissa.
- **Fysiikka, tekniikka ja psyykkinen jokaiselle alavaiheelle** (myös yhdistävälle viikolle), kukin 1–2 lauseella:
  - *Fysiikka:* alavaihetta tukeva ominaisuus `sanasto.yml`:n fysiikka-alavaiheista (nopeus, ketteryys, voima, kestävyys) + 1–2 pankin fysiikka- tai alkulämmittelyharjoitetta kursiivilla. Esim. rakentaminen → ketteryys, murtautuminen → nopeus.
  - *Tekniikka:* alavaiheen ydintaito tekniikka-alavaiheista (esim. vastaanotto, havainnointi, kuljettaminen, ohittaminen, laukominen) + 1–2 pankin tekniikkaharjoitetta kursiivilla. Nämä sopivat orientaatioksi.
  - *Psyykkinen:* yksi teema, esim. rohkeus pyytää palloa, uskallus yrittää uudelleen, rauhallisuus maalin edessä, kommunikointi (puhesääntö) tai itsearviointi.
  - Psyykkisiä teemoja ei ole sanastossa: ne ovat ehdotuksia, jotka kerrotaan käyttäjälle muokattaviksi. Jos käyttäjä antaa omat teemat, käytä niitä.
- **Vastinpari:** kerro jokaisen alavaiheen kortissa sen vastinpari `sanasto.yml`:stä (`vastinpari`, esim. murtautuminen ↔ syvyyden puolustaminen) ja mitä puolustajat (tai hyökkääjät) harjoittelevat samoissa harjoitteissa 1 lauseella. Vastinpari ei muuta harjoitteiden valintaa.
- **Ottelu- ja lomaviikot:** ottelua edeltävä harjoitus kevyempi; lomaviikolla solun painopisteeksi "Loma" tai "Ei harjoitusta" eikä pääharjoitetta. Lyhentynyt viikko ei siirrä alavaiheiden lohkoja, ellei käyttäjä halua.
- Yhdistävän viikon viimeisessä harjoituksessa jakson mittarit (esim. maalit, läpimurrot, onnistuneet avaukset pelinomaisessa pelissä).

## 4. Sisältö

**Sivu 1 – alavaihekortit**
- Otsikko: "Harjoitusjakso N (vk A–B / vvvv) – Päävaihe".
- Alaotsikko: Päävaihe · Alavaiheet · Kesto (viikot, harjoitusten määrä) · Pelaajat.
- **Jakson tavoite** 1–2 lauseella: mitä joukkue osaa jakson lopussa ja miten jakso etenee. Samaan laatikkoon **Mittarit** (2–3).
- Alaotsikossa myös ikäluokka, maalivahdit ja valmentajien määrä.
- **Kortti per alavaihe** (vierekkäin, yhdistävä viikko viimeisenä, skripti värittää): nimi ja viikot, tavoite `sanasto.yml`:stä, vastinpari, **★ Pääharjoitteet** viikoittain (nimi, pelin keskus, viikon painopiste) sekä lohkot **Fysiikka**, **Tekniikka** ja **Psyykkinen**.
- **Harjoitukset joka viikko** korttien alla: päivä ja kellonaika, paikka ja koko.
- Enintään 2 huomiota (pankin aukot, paikkojen erityispiirteet, ottelut). Kortin tekstit lyhyiksi, jotta sivu mahtuu yhdelle sivulle.

**Sivut 2– – viikot**
- Rivi per viikko, 4 viikkoa sivulla, rivit vuorotellen valkoinen ja vaaleanharmaa.
- Vasen sarake: viikko ja päivämäärät, alavaihe (värimerkki), viikon painopiste (2–5 sanaa) ja pelin keskus (esim. "1v1–2v1").
- Sarake per harjoituspäivä: ylimpänä korostettuna **★ pääharjoitteen nimi ja taso** (helpotus / perusmuoto / vaikeutus), sen alla päivän painopiste (esim. "2v1: syötä vai kuljeta") ja tukevat harjoitteet pankin nimillä (1–2 nimeä, erotin " · ").
- Poikkeava paikka tai aika näkyy solun yläreunassa (`paikka`); ottelut ja lomat solun painopisteenä.
- Ei pelaajien nimiä, valmentajien nimiä eikä muita joukkuekohtaisia tietoja.

## 5. PDF:n tuottaminen

1. Laske viikkojen päivämäärät Pythonilla: `datetime.date.fromisocalendar(vuosi, viikko, 1)` ja `(..., 7)` → muoto `11.1.–17.1.`.
2. Kirjoita tiedot tiedostoon `jakso.json` (rakenne alla).
3. Kirjoita alla oleva skripti tiedostoon `jaksosuunnitelma_pdf.py` ja aja: `pip install weasyprint --break-system-packages` ja `python jaksosuunnitelma_pdf.py jakso.json YYYY-JaksoN.pdf`.
4. Tarkista: `pdfinfo` → sivumäärä = skriptin tulostama odotettu määrä (1 + viikot / 4 ylöspäin pyöristettynä). Jos sivuja on enemmän, etusivun kortit tai jokin viikkorivi ei mahdu: lyhennä niiden tekstiä. Renderöi sivut (`pdftoppm -r 50 -png`) ja katso ne itse.
5. Lähetä PDF käyttäjälle ja kerro lyhyesti: viikkojen jako alavaiheille, eteneminen, pankin aukot ja mitkä kohdat ovat omia lisäyksiä tai arvauksia (esim. painopisteiden muotoilu, mittarit, salin koko).

### jakso.json

```json
{
 "otsikko": "Harjoitusjakso 2 (vk 2–9 / 2027) – Hyökkääminen",
 "alaotsikko": "<b>Päävaihe:</b> Hyökkääminen · <b>Alavaiheet:</b> Rakentaminen, Murtautuminen, Viimeistely · <b>Kesto:</b> 8 viikkoa, 24 harjoitusta · <b>Ikä:</b> U12 · <b>Pelaajat:</b> 20 (3 ryhmää) + 2 MV · <b>Valmentajat:</b> 3",
 "alatunniste": "Harjoitusjakso 2 / 2027",
 "tavoite": "Joukkue vie pallon keskialueen linjojen läpi, murtautuu ... viimeinen viikko yhdistää kaikki.",
 "mittarit": "läpimurrot 1v1-tilanteista, onnistuneet syvyyssyötöt pelissä, laukaukset maalia kohti",
 "harjoitukset": [
  {"aika": "Ti 18.00–19.00", "paikka": "Liikuntasali, n. 30 × 18 m – rastien alueet pienennetään", "paikka_lyhyt": "Liikuntasali (60 min)"},
  {"aika": "To 17.30–19.00", "paikka": "Jalkapallohalli, n. 60 × 40 m", "paikka_lyhyt": "Jalkapallohalli (90 min)"}
 ],
 "alavaiheet": [
  {"nimi": "Rakentaminen", "viikot": "vk 2–4",
   "kuvaus": "Pallon vieminen linjojen läpi keskialueella, pelisuunnan ja painopisteen vaihto.",
   "vastinpari": "Keskialueen puolustaminen: puolustajat sulkevat syöttölinjoja ja valitsevat riistohetken.",
   "fysiikka": "Ketteryys: irtautuminen varjosta, suunnanmuutokset.<br><i>Suunnanmuutokset KPS, Sivulaukka KPS</i>",
   "tekniikka": "Vastaanotto avoimella vartalolla, havainnointi ennen vastaanottoa.<br><i>Vastaanotot ympyrässä, Havainnointi värikartioilla</i>",
   "psyykkinen": "Rohkeus pyytää palloa paineessa; puhe: \"Aikaa!\" / \"Käänny!\""},
  {"nimi": "Yhdistävä viikko", "viikot": "vk 9", "yhdistava": true, "kuvaus": "Kaikki alavaiheet samassa harjoitteessa ...",
   "fysiikka": "...", "tekniikka": "...", "psyykkinen": "..."}
 ],
 "huomiot": ["<b>Pankin aukot:</b> 3v3-viimeistelyharjoite puuttuu (vk 8), merkitty kursiivilla viikkotaulukossa."],
 "viikkohuomiot": ["<b>★ Pääharjoite</b> toistuu viikon jokaisessa harjoituksessa (helpotus → perusmuoto → vaikeutus); <b>tukevat harjoitteet</b> valmistavat siihen tai laajentavat sitä. Viikon tarkka suunnitelma tehdään harjoitusviikko-pdf-skillillä."],
 "viikot": [
  {"viikko": 2, "paivat": "11.1.–17.1.", "alavaihe": "Rakentaminen",
   "painopiste": "Vapautuminen ja kääntyminen", "pelin_keskus": "1v1–2v2",
   "paaharjoite": "Vapautuminen varjosta 2v2",
   "harjoitukset": [
    {"painopiste": "1v1: vapaudu ja käänny", "paaharjoite": "helpotus", "tukiharjoitteet": "Selkä hyökkäyssuuntaan 1v1 · Havainnointi värikartioilla"},
    {"painopiste": "2v2: varjosta vapaaksi", "paaharjoite": "vaikeutus", "tukiharjoitteet": "Pallokaaos varjossa", "paikka": "Poikkeus: tekonurmi"}
   ]}
 ]
}
```

- `viikot[].alavaihe` on täsmälleen sama nimi kuin `alavaiheet[].nimi` (väri haetaan sen perusteella). Yhdistävällä viikolla `"yhdistava": true` → harmaa.
- `viikot[].paaharjoite` on viikon pääharjoitteen nimi; `harjoitukset[].paaharjoite` on sen taso kyseisenä päivänä ja `tukiharjoitteet` päivän tukevat harjoitteet.
- `mittarit`, `vastinpari` ja `harjoitukset[].paikka` ovat vapaaehtoisia; `paikka` vain, kun paikka tai aika poikkeaa sarakkeen otsikosta.
- `viikot[].harjoitukset` on samassa järjestyksessä kuin `harjoitukset` (sarake per harjoituspäivä). Poikkeava viikko (ottelu, loma): kirjoita se solun painopisteeksi, esim. "Ottelu" tai "Ei harjoitusta".
- Joukkueen nimi alatunnisteeseen vain, jos käyttäjä antaa sen.

### jaksosuunnitelma_pdf.py

```python
"""Harjoitusjakson PDF (A4 vaaka): etusivulla alavaihekortit (tavoite, pääharjoitteet,
fysiikka, tekniikka, psyykkinen), sen jälkeen viikkotaulukko 4 viikkoa sivulla.
Käyttö: python jaksosuunnitelma_pdf.py jakso.json tulos.pdf"""
import json, sys, weasyprint

VARIT = [("#1e3a8a", "#dbe4f5"), ("#b91c1c", "#f8dede"), ("#b45309", "#f6e7d3"), ("#047857", "#d5efe5")]
YHD = ("#374151", "#e5e7eb")  # yhdistävä viikko
VIIKKOJA_SIVULLA = 4
LOHKOT = [("fysiikka", "Fysiikka"), ("tekniikka", "Tekniikka"), ("psyykkinen", "Psyykkinen")]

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
.kortti .sis { padding: 1.6mm 2.5mm 2mm; font-size: 8.5pt; }
.lohko { margin-top: 1.6mm; background: #fff; border-left: 2.5px solid; padding: 1mm 1.8mm; }
.lohko .lo { font-weight: bold; font-size: 8.3pt; margin-bottom: 0.3mm; }
.vp { margin-top: 1.2mm; font-size: 8.2pt; color: #333; } .vp b { color: #111; }
.poik { padding: 1mm 2mm 0; font-size: 7.8pt; color: #b45309; font-weight: bold; }
.pa td { border: none; padding: 0.4mm 0; vertical-align: top; } .pa td.v { width: 10mm; color: #555; }
.muted { color: #555; font-size: 7.8pt; }
.ajat { display: flex; gap: 3mm; margin-top: 3mm; }
.ajat div { flex: 1; background: #f3f4f6; padding: 1.6mm 3mm; font-size: 8.8pt; } .ajat b { color: #1e3a8a; }
.huom { font-size: 8.8pt; margin-top: 2mm; } ul { margin: 0; padding-left: 5mm; }
table { border-collapse: collapse; width: 100%; }
.viikot { page-break-before: always; table-layout: fixed; }
.viikot td, .viikot th { border: 1px solid #9ca3af; vertical-align: top; text-align: left; }
.viikot th { background: #1e3a8a; color: #fff; font-size: 9.5pt; padding: 1.4mm 2mm; } .viikot th span { font-weight: normal; font-size: 8pt; }
.viikot th.vk { width: 38mm; }
.viikot td.vk { padding: 1.6mm 2mm; height: 36mm; } .viikot tr.g td.vk { background: #e9ecef; }
.vk .nro { font-size: 12pt; font-weight: bold; } .vk .pv { color: #555; font-size: 8pt; }
.tag { display: inline-block; color: #fff; font-weight: bold; font-size: 8pt; padding: 0.4mm 1.6mm; border-radius: 1mm; margin: 0.8mm 0; }
.vk .ka { font-size: 8.5pt; margin-top: 0.6mm; }
.viikot td.pv { padding: 0; }
.ph { border-left: 3px solid; padding: 1.5mm 2mm; font-size: 9.2pt; } .ph .taso { font-size: 8.3pt; font-weight: bold; }
.star { color: #b91c1c; }
.pp { padding: 1.4mm 2mm 0; font-size: 8.8pt; } .tu { padding: 1mm 2mm 1.4mm; font-size: 8.3pt; color: #444; }
tr { page-break-inside: avoid; }
"""


def li(xs): return "".join(f"<li>{x}</li>" for x in xs)


def varit(j):
    return {a["nimi"]: YHD if a.get("yhdistava") else VARIT[i % len(VARIT)] for i, a in enumerate(j["alavaiheet"])}


def etusivu(j, vari):
    kortit = ""
    for a in j["alavaiheet"]:
        tumma, vaalea = vari[a["nimi"]]
        vkt = [w for w in j["viikot"] if w["alavaihe"] == a["nimi"]]
        pa = "".join(f"<tr><td class='v'>vk {w['viikko']}</td><td><b>{w.get('paaharjoite', '–')}</b><br>"
                     f"<span class='muted'>{w['pelin_keskus']} · {w['painopiste']}</span></td></tr>" for w in vkt)
        lohkot = "".join(f"<div class='lohko' style='border-color:{tumma}'><div class='lo' style='color:{tumma}'>{nimi}</div>{a[k]}</div>"
                         for k, nimi in LOHKOT if a.get(k))
        vp = f"<div class='vp'><b>Vastinpari:</b> {a['vastinpari']}</div>" if a.get("vastinpari") else ""
        kortit += f"""<div class='kortti' style='border-color:{tumma};background:{vaalea}'>
<div class='ots' style='background:{tumma}'>{a['nimi']}<br><span>{a['viikot']}</span></div>
<div class='sis'><div>{a['kuvaus']}</div>{vp}
<div class='lohko' style='border-color:{tumma}'><div class='lo' style='color:{tumma}'><span class='star'>★</span> Pääharjoitteet</div><table class='pa'>{pa}</table></div>
{lohkot}</div></div>"""
    mit = f"<br><b>Mittarit:</b> {j['mittarit']}" if j.get("mittarit") else ""
    ajat = "".join(f"<div><b>{h['aika']}</b><br>{h['paikka']}</div>" for h in j["harjoitukset"])
    return f"""<h1>{j['otsikko']}</h1><div class='sub'>{j['alaotsikko']}</div>
<div class='tavoite'><b>Jakson tavoite:</b> {j['tavoite']}{mit}</div>
<div class='kortit'>{kortit}</div><div class='ajat'>{ajat}</div>
<ul class='huom'>{li(j.get('huomiot', []))}</ul>"""


def viikkosivut(j, vari):
    head = "<tr><th class='vk'>Viikko</th>" + "".join(
        f"<th>{h['aika']}<br><span>{h.get('paikka_lyhyt', h['paikka'])}</span></th>" for h in j["harjoitukset"]) + "</tr>"
    out = ""
    for alku in range(0, len(j["viikot"]), VIIKKOJA_SIVULLA):
        rivit = ""
        for i, w in enumerate(j["viikot"][alku:alku + VIIKKOJA_SIVULLA], start=alku):
            tumma, vaalea = vari[w["alavaihe"]]
            solut = ""
            for p in w["harjoitukset"]:
                ph = (f"<div class='ph' style='border-color:{tumma};background:{vaalea}'><span class='star'>★</span> <b>{w['paaharjoite']}</b>"
                      f"<br><span class='taso' style='color:{tumma}'>{p.get('paaharjoite', '').capitalize()}</span></div>") if w.get("paaharjoite") else ""
                tu = f"<div class='tu'><b>Tukevat:</b> {p['tukiharjoitteet']}</div>" if p.get("tukiharjoitteet") else ""
                poik = f"<div class='poik'>{p['paikka']}</div>" if p.get("paikka") else ""
                solut += f"<td class='pv'>{poik}{ph}<div class='pp'>{p['painopiste']}</div>{tu}</td>"
            rivit += (f"<tr class='{'g' if i % 2 else ''}'><td class='vk'><span class='nro'>Viikko {w['viikko']}</span><br>"
                      f"<span class='pv'>{w['paivat']}</span><br><span class='tag' style='background:{tumma}'>{w['alavaihe']}</span>"
                      f"<div class='ka'><b>{w['painopiste']}</b><br>Pelin keskus: {w['pelin_keskus']}</div></td>{solut}</tr>")
        out += f"<table class='viikot'><thead>{head}</thead>{rivit}</table>"
    return out + f"<ul class='huom'>{li(j.get('viikkohuomiot', []))}</ul>"


if __name__ == "__main__":
    j = json.load(open(sys.argv[1], encoding="utf-8"))
    vari = varit(j)
    css = CSS.replace("ALATUNNISTE", j["alatunniste"].replace('"', "'"))
    html = f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{etusivu(j, vari)}{viikkosivut(j, vari)}</body></html>"
    weasyprint.HTML(string=html).write_pdf(sys.argv[2])
    print(sys.argv[2], "– odotettu sivumäärä", 1 + -(-len(j["viikot"]) // VIIKKOJA_SIVULLA))
```
