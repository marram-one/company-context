---
# ─────────────────────────────────────────────────────────────────────
# OTSAKE · Open Knowledge Format v0.3
# Otsake on tiedoston tärkein osa. Agentti lukee sen ensin ja päättää
# sen perusteella, avaako tiedoston, luottaako siihen ja kenelle se
# kertoo ongelmista. Kenttien selitykset: /docs/header-fields.md
# ─────────────────────────────────────────────────────────────────────

# ── OKF:n kentät ─────────────────────────────────────────────────────

type: Policy
# PAKOLLINEN, ainoa OKF:n vaatima kenttä. Tiedoston laji.
# Tässä kansiossa: Policy (säännöt), Playbook (työtapa), Glossary (sanasto),
# Reference (hakutieto), Register (luettelo), Guide (ohje agentille),
# Decision (päätös), Source (lähteen tiivistelmä).

title: Äänensävy
# Nimi, jolla ihmiset tiedoston tuntevat. Lyhyt ja arkinen.

description: Miten yritys kirjoittaa ja puhuu asiakkaille kaikissa kanavissa. Lue ennen kuin kirjoitat asiakkaalle mitään.
# Yksi virke: mitä tiedostossa on ja milloin se pitää lukea.
# Agentti päättää tämän rivin perusteella, avaako tiedoston, joten kirjoita
# se agentille, joka ei tunne yritystä.

tags: [asiakasviestintä, brändi, kaikki-kanavat]
# Vapaaehtoiset hakusanat. Käytä samoja sanoja kuin sanastossa.

status: stable
# draft      = luonnos. Agentti ei käytä tiedostoa.
# stable     = hyväksytty ja käytössä.
# deprecated = korvattu. Kerro superseded_by-kentässä, mikä tiedosto korvaa.

stale_after: 2027-06-01
# Päivä, jonka jälkeen tiedosto katsotaan vanhentuneeksi, jos sitä ei ole
# tarkistettu. Agentti saa yhä käyttää tiedostoa, mutta kertoo ihmiselle,
# että tieto voi olla vanha. Äänensävylle riittää puoli vuotta.

sources:
  - resource: https://example.sharepoint.com/sites/markkinointi/brandiohje-2025.pdf
    title: Brändiohje 2025
  - resource: /08-sources/customer-support/kb-0142-e12-error.md
    title: Vanha tietopankkiartikkeli virhekoodista E12
# Mistä sisältö on koottu. Lähde voi olla kansion ulkopuolella (verkko-osoite)
# tai kansiossa. Polku, joka alkaa /-merkillä, luetaan kansion juuresta.
# Ilman lähdettä kukaan ei voi myöhemmin tarkistaa, mihin sääntö perustuu.

generated:
  by: human:markkinointijohtaja
  at: "2027-01-10T12:00:00+02:00"
# Kuka kirjoitti tämän version ja milloin. Ihminen merkitään human:-alkuisena,
# agentti tuotteen nimellä ja versiolla (esimerkiksi tukiagentti/2.3).

verified:
  - by: human:toimitusjohtaja
    at: "2027-01-12T12:00:00+02:00"
# Kuka hyväksyi version ja milloin. OKF v0.3:ssa hyväksyntä on voimassa vain,
# jos sen päivä on sama tai myöhempi kuin generated.at. Kun joku muuttaa
# tiedostoa, se pitää hyväksyä uudelleen. Vanhat hyväksynnät jäävät listaan
# historiaksi.

# ── Yrityksen omat kentät ────────────────────────────────────────────
# OKF sallii omat kentät, ja ne alkavat etuliitteellä x-company-, jotta ne
# eivät koskaan törmää OKF:n tuleviin kenttiin. Nämä ovat niitä, joita laatujärjestelmä ja
# vastuunjako tarvitsevat.

x-company-id: CO-02
# Lyhyt tunniste, jolla ihmiset viittaavat tiedostoon. OKF:ssä tiedoston
# varsinainen tunniste on sen polku. Etuliitteet: /docs/header-fields.md

x-company-owner: Markkinointijohtaja
# Vastuuhenkilö. Rooli eikä nimi, koska ihmiset vaihtuvat. Vastuuhenkilö
# vastaa samasta asiasta jo ihmisille.

x-company-version: "2.1"
# Iso numero muuttuu, kun sääntö muuttuu. Pieni numero, kun sanamuoto tai
# esimerkki muuttuu.

x-company-effective: 2027-01-12
# Päivä, josta lähtien tämä versio on voimassa. Voi olla tulevaisuudessa.

x-company-applies_to: all
# all tai lista toiminnoista, esimerkiksi [sales, customer-support].

x-company-confidentiality: internal
# public, internal tai confidential. Määrää, saako agentti kertoa
# tiedoston sisältöä asiakkaalle.
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti kirjoittaa asiakkaalle yrityksen nimissä. Ilman tätä tiedostoa jokainen agentti keksii oman äänensä, ja asiakas kuulee kolme eri yritystä.
>
> **Mistä kootaan.** Brändiohje, asiakaspalvelun vakiovastaukset, hyvät ja huonot asiakasviestit viimeiseltä vuodelta, reklamaatioiden käsittelyohje ja markkinoinnin tekstit.
>
> **Ketä kuullaan.** Markkinointi, asiakaspalvelun kokenein ihminen ja myynti. Asiakaspalvelu tietää, mikä sävy rauhoittaa vihaisen asiakkaan.
>
> **Mikä menee yleensä pieleen.** Brändiohjeen adjektiivit ("lämmin mutta asiantunteva") kopioidaan sellaisinaan. Agentti ei osaa tehdä niillä mitään. Kirjoita säännöt niin tarkasti, että kaksi ihmistä tulkitsee ne samoin, ja anna esimerkit.
>
> **Valmis, kun.** Jokaisessa osiossa on yrityksen omat säännöt ja esimerkit, ohjerivit ja esimerkkimerkinnät on poistettu ja vastuuhenkilö on hyväksynyt tiedoston.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Äänensävy

## Perusääni

> **Ohje.** Yksi tai kaksi virkettä: kuka puhuu ja miten. Kuvaa ihminen, jonka äänellä yritys haluaa kuulostaa. Agentti palaa tähän, kun mikään sääntö ei sovi tilanteeseen.

Puhumme kuin kokenut insinööri, joka haluaa asiakkaan mittauksen onnistuvan: täsmällisesti ja rauhallisesti, asiakkaan omilla sanoilla. Kerromme ensin, mitä tapahtuu seuraavaksi.

## Puhuttelu ja kieli

> **Ohje.** Sinuttelu vai teitittely, kielet ja niiden erot, lauseiden pituus, ammattisanojen käyttö. Kirjoita jokainen sääntö omalle rivilleen.

- Sinuttelemme suomeksi, ellei asiakas itse teitittele.
- Englanniksi kirjoitamme asiallista yleiskieltä ilman idiomeja.

*Jatka tästä: ruotsi, lauseiden enimmäispituus, milloin ammattisanaa saa käyttää selittämättä.*

## Säännöt

> **Ohje.** Säännöt, jotka pätevät joka kanavassa. Kirjoita ne käskymuodossa ja niin tarkasti, että niiden noudattamisen voi tarkistaa.

- Ensimmäinen lause vastaa asiakkaan kysymykseen.
- Mittayksiköt, malliversiot ja laiteohjelmistoversiot kirjoitetaan aina tarkasti.
- Viestin lopussa kerrotaan seuraava askel ja kuka sen ottaa.

*Jatka tästä: huutomerkit ja hymiöt, pahoittelut, kiitokset, allekirjoitus.*

## Hyvä ja huono

> **Ohje.** Esimerkkipareja yrityksen omista viesteistä. Agentti oppii näistä enemmän kuin säännöistä. Tavoite on 6–10 paria eri tilanteista.

| Huono | Hyvä | Miksi |
|---|---|---|
| "Kiitos yhteydenotostasi! Pahoittelemme kovasti aiheutunutta harmia!" | "Virhekoodi E12 tarkoittaa, että anturin lämpötila on alueen ulkopuolella. Tarkista ensin näytteenottolinjan lämmitys. Jos koodi ei poistu, tukiinsinööri soittaa sinulle tänään." | Vastaus ja seuraava askel ensin, ei tyhjiä pahoitteluja. |

*Jatka tästä: tarjousvastaus, toimitusviive, hinnan perustelu, kieltävä vastaus, kiitos palautteesta.*

## Kanavat

> **Ohje.** Mitä eroa sävyssä on kanavien välillä. Täytä vain kanavat, joissa yrityksen agentit toimivat.

| Kanava | Pituus | Erityistä |
|---|---|---|
| Sähköposti | 3–8 virkettä | Otsikkorivi kertoo asian, ei "Vastaus kysymykseesi". |

*Jatka tästä: chat, puhelimen vastausviesti, tarjouksen saateteksti, verkkosivujen tukiartikkeli.*

## Vaikeat tilanteet

> **Ohje.** Miten sävy muuttuu, kun tilanne kiristyy. Kirjoita jokaisesta tilanteesta, mitä tehdään ja mitä ei tehdä.

**Asiakas on vihainen.** Myönnetään asiakkaan kokemus yhdellä virkkeellä ja siirrytään ratkaisuun. Ei väitellä siitä, kenen vika tilanne on.

*Jatka tästä: virhe on meidän, asiakas uhkaa julkisuudella, asiakas vaatii hyvitystä, asiakas kirjoittaa toistuvasti samasta asiasta.*

## Rajat

> **Ohje.** Mitä agentti ei sano koskaan, edes kohteliaasti. Lyhyt lista.

- Emme arvioi asiakkaan mittaustulosten oikeellisuutta ilman tukiinsinööriä.

*Jatka tästä: kilpailijat, tulevat tuotteet, toimitusaikalupaukset, vitsit.*

## Siirrä ihmiselle, kun

> **Ohje.** Sävyyn liittyvät tilanteet, joissa agentti lopettaa ja antaa asian ihmiselle. Yleiset siirtosäännöt ovat tiedostossa [escalation.md](escalation.md). Kirjoita tähän vain sävyyn liittyvät.

- Asiakas uhkaa julkisuudella tai oikeustoimilla. Siirrä tuotetukipäällikölle.

*Jatka tästä.*

## Poikkeukset

> **Ohje.** Toiminto voi tarvita eri sävyn. Poikkeus kirjataan tänne, ja tämän tiedoston vastuuhenkilö hyväksyy sen. Kirjaa, kuka hyväksyi ja milloin.

- **Reklamaatiot.** Tuotetuki teitittelee ja käyttää muodollisempaa sävyä. Hyväksynyt markkinointijohtaja 2027-01-12.

## Ristiriidat ja avoimet kohdat

> **Ohje.** Asiat, joista ei ole vielä päätetty tai joissa lähteet ovat ristiriidassa. Agentti ei ratkaise näitä itse, vaan kysyy ihmiseltä. Kun asia on päätetty, siirrä se oikeaan osioon.

- Brändiohje käskee käyttämään englanninkielisissä viesteissä brittienglantia, mutta jälleenmyyjien materiaali on amerikanenglantia. Päättäjä: markkinointijohtaja.

*Jatka tästä.*
