# Otsakkeen kentät

Jokaisen kansion tiedoston alussa on otsake (YAML-frontmatter). Otsake noudattaa Open Knowledge Format -määrittelyä (versio 0.3, katso [okf.md](okf.md)), ja siihen on lisätty kentät, joita laatujärjestelmä ja vastuunjako tarvitsevat.

Agentti lukee otsakkeen ensin. Sen perusteella agentti päättää, avaako tiedoston, saako sitä käyttää ja kertooko ihmiselle, että tieto voi olla vanha.

## Esimerkki

```yaml
---
type: Policy
title: Äänensävy
description: "Miten yritys kirjoittaa ja puhuu asiakkaille kaikissa kanavissa. Lue ennen kuin kirjoitat asiakkaalle mitään."
tags: [asiakasviestintä, brändi]
status: stable
stale_after: 2027-06-01
sources:
  - resource: https://example.sharepoint.com/sites/markkinointi/brandiohje-2025.pdf
    title: Brändiohje 2025
generated:
  by: "human:markkinointijohtaja"
  at: "2027-01-10T12:00:00+02:00"
verified:
  - by: "human:toimitusjohtaja"
    at: "2027-01-12T12:00:00+02:00"

x-company-id: CO-02
x-company-owner: Markkinointijohtaja
x-company-version: "2.1"
x-company-effective: 2027-01-12
x-company-applies_to: all
x-company-confidentiality: internal
---
```

Laajimmin kommentoitu esimerkki on [company-context/01-company/tone-of-voice.md](../company-context/01-company/tone-of-voice.md).

## OKF:n kentät

| Kenttä | Pakollinen | Mitä siihen kirjoitetaan | Mitä agentti tekee sillä |
|---|---|---|---|
| `type` | Kyllä | Tiedoston laji, katso alla | Tietää, lukeeko se sääntöä, työtapaa, hakutietoa vai lähdettä |
| `title` | Suositeltu | Nimi, jolla ihmiset tiedoston tuntevat | Viittaa tiedostoon vastauksissaan |
| `description` | Suositeltu | Yksi virke (OKF:n suositus): mitä tiedostossa on ja milloin se luetaan | Päättää, avaako tiedoston |
| `tags` | Suositeltu | Hakusanat, samat sanat kuin sanastossa | Löytää tiedoston haulla |
| `status` | Ei | `draft`, `stable` tai `deprecated` | Käyttää vain `stable`-tiedostoja |
| `superseded_by` | Ei | Korvaavan tiedoston polku | Siirtyy korvaavaan tiedostoon |
| `stale_after` | Ei | Päivä, johon mennessä tiedosto tarkistetaan | Kertoo, jos tieto voi olla vanha |
| `sources` | Ei | Lähteet, joista sisältö on koottu: `resource` ja `title` | Kertoo, mihin sääntö perustuu |
| `generated` | Ei | Kuka kirjoitti version ja milloin: `by` ja `at` | Vertaa hyväksyntään |
| `verified` | Ei | Kuka hyväksyi ja milloin, lista | Tietää, onko ihminen hyväksynyt nykyisen version |

## Yrityksen omat kentät

Omat kentät alkavat etuliitteellä `x-company-`, koska OKF:n tulevat versiot eivät määrittele `x-`-alkuisia kenttiä. Näin omat kentät eivät koskaan törmää määrittelyn uusiin kenttiin. Voit korvata sanan `company` yrityksesi lyhyellä nimellä, kunhan teet sen kaikissa tiedostoissa.

| Kenttä | Mitä siihen kirjoitetaan | Mihin tarpeeseen se vastaa |
|---|---|---|
| `x-company-id` | Lyhyt tunniste, katso alla | Laatujärjestelmän dokumentin tunnistus. Viittaus säilyy, vaikka tiedoston nimi vaihtuu. |
| `x-company-owner` | Vastuuhenkilö roolina | Vastuu auditoinnissa ja se, kenelle aukot viedään |
| `x-company-version` | Versionumero. Iso numero = sääntö muuttui, pieni = sanamuoto muuttui. | Muutosten hallinta |
| `x-company-effective` | Päivä, josta versio on voimassa | Vastaus kysymykseen, mikä ohje oli voimassa tiettynä päivänä |
| `x-company-applies_to` | `all` tai lista toiminnoista | Muutoksen vaikutusten arviointi |
| `x-company-confidentiality` | `public`, `internal`, `confidential` tai `restricted` | Kuka ja mikä agentti saa lukea tiedostoa |

## Tiedostojen lajit

| type | Mitä se on | Esimerkki |
|---|---|---|
| Policy | Sääntö, jota noudatetaan | Lupaukset, valtuusrajat |
| Playbook | Työtapa askelina | Tuotetuen pelikirja, harkintakortit |
| Reference | Hakutieto | Tuotteet, hinnat, sanasto, kartta |
| Register | Luettelo, jota päivitetään | Agenttirekisteri, avoimet päätökset |
| Guide | Ohje agentille kansion käytöstä | Aloitustiedosto |
| Example | Esimerkki valmiista tuotoksesta | Esimerkkitarjous, vastausesimerkit |
| Source | Lähdeaineisto koneelle valmisteltuna | Vanha tietopankkiartikkeli tarkistusmuistioineen |
| Decision | Kirjattu päätös perusteluineen | Pohja: [templates/decision-template.md](../templates/decision-template.md) |

## Tunnisteet

| Etuliite | Kansio |
|---|---|
| ROOT- | 00-tiedostot |
| CO- | 01-company |
| OF- | 02-offering |
| FN-SA-, FN-CS-, FN-DI-, FN-FS-, FN-PR- | 03-functions toiminnoittain |
| SRC- | 08-sources |
| DEC- | Päätökset |

Saman dokumentin uusi versio pitää saman tunnisteen. Kun uutta versiota valmistellaan luonnoksena, kansiossa on hetken kaksi tiedostoa samalla tunnisteella: voimassa oleva (`status: stable`) ja luonnos (`status: draft`). Esimerkki: `02-offering/prices-and-terms.md` ja `prices-and-terms-v3-draft.md`.

## Tilan elinkaari

`draft` → `stable` → `deprecated`

- **draft.** Kirjoitetaan tai muutetaan. Voi olla kartassa merkinnällä "luonnos, älä käytä". Hyväksyntää ei vielä ole.
- **stable.** Vastuuhenkilö on hyväksynyt. Ainoa tila, jota agentit käyttävät.
- **deprecated.** Korvattu. `superseded_by` kertoo korvaajan. Siirretään arkistoon.

## Muutoshistoria

Muutoshistoriaa ei kirjoiteta tiedostoon. Git, SharePoint ja Googlen jaettu asema pitävät sen itse, ja kansion [log.md](../company-context/log.md)-tiedostoon tulee yksi rivi jokaisesta muutoksesta. Niistä saadaan vastaus kysymyksiin, joita laatujärjestelmä ja auditoija kysyvät: mikä ohje oli voimassa tiettynä päivänä ja kuka sen hyväksyi.

## SharePoint

SharePointissa samat tiedot voi pitää myös kirjaston sarakkeina. Tiedoston sisällä ne kuitenkin kulkevat tiedoston mukana, myös silloin kun toimittajan agentti lukee sitä toisesta järjestelmästä.
