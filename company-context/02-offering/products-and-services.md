---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Tuotteet ja palvelut"                 # nimi, jolla ihmiset tiedoston tuntevat
description: "Yrityksen mittalaitteet, ohjelmistot, pilvipalvelu ja palvelut sekä se, mitä yritys ei tee; lue, kun asiakas kysyy tuotteesta tai kun valitset tuotetta tarjoukseen."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [tuotteet, mallit, palvelut, pilvipalvelu]  # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/myynti/tuotekuvaukset-2027.pdf
    title: Tuotekuvaukset 2027
  - resource: /08-sources/index.md
    title: Käyttöohjeet ja julkaisutiedotteet
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:myyntijohtaja"
  at: "2027-03-10T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:myyntijohtaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: OF-01                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Myyntijohtaja, tekniset tiedot tuotepäällikkö  # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "3.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti tarvitsee yhden paikan, josta se näkee, mitä yritys myy. Jos tuote ei ole täällä, agentti ei saa tarjota sitä eikä keksiä sen ominaisuuksia.
>
> **Mistä kootaan.** Tuotekuvaukset, hinnasto, verkkosivut, esitteet, käyttöohjeet ja tuotekehityksen julkaisutiedotteet. Vertaa niitä: verkkosivuilla on usein tuotteita, joita ei enää myydä.
>
> **Ketä kuullaan.** Myynti, tuotepäällikkö ja tuotekehitys. Tuki tietää, mistä malleista asiakkaat kysyvät eniten ja mitkä mallit sekoittuvat keskenään.
>
> **Mikä menee yleensä pieleen.** Tuotekuvaukset kopioidaan markkinointikielellä. Agentti tarvitsee käyttötarkoituksen, mallien erot ja rajat, ei myyntipuhetta. Toinen virhe on unohtaa mallien versiot ja jaot, jolloin agentti neuvoo väärän mallin ohjeella.
>
> **Valmis, kun.** Jokaisella mallilla on käyttötarkoitus ja erot muihin malleihin, jokaisella palvelulla on sisältö ja Mitä emme tee -osio on täytetty.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Tuotteet ja palvelut

## Mittalaitteet

> **Ohje.** Yksi rivi mallia kohden: käyttötarkoitus ja se, mikä erottaa mallin muista. Kirjaa mallien jaot ja vanhat nimet, koska asiakkaat käyttävät niitä yhä.

| Malli | Käyttö | Huomio |
|---|---|---|
| Malli 200 | Prosessimittaukset teollisuudessa | Jaettu 2024 malleiksi 200 ja 200-S. Malli 200-S on tehty kosteisiin olosuhteisiin. |
| Malli 300 | Ympäristömittaukset, kolme suuretta yhtä aikaa | Pilvipalvelu vaatii laiteohjelmiston 4.x. |

*Jatka tästä: lisävarusteet, varaosat, myynnistä poistuneet mallit, joita asiakkailla on yhä käytössä.*

Tarkat tekniset tiedot ovat käyttöohjeissa kansiossa [08-sources](../08-sources/index.md). Rajoitetut tekniset tiedot: [export-control.md](../01-company/export-control.md).

## Ohjelmistot ja pilvipalvelu

> **Ohje.** Mitä ohjelmistoja tuotteisiin kuuluu, mitä ne maksavat ja miten niiden ehdot ovat muuttuneet.

**Analyysiohjelmisto.** Sisältyy laitteen hintaan. Päivitykset sisältyvät kolmeksi vuodeksi.

**Pilvipalvelu.** Mittausdatan tallennus, raportit ja hälytykset verkossa. 1.4.2027 alkaen erillinen vuositilaus. Ennen 1.4.2027 ostettuihin laitteisiin se sisältyy kolmen vuoden ajan ostopäivästä.

## Palvelut

> **Ohje.** Jokainen palvelu ja sen sisältö yhdellä tai kahdella virkkeellä.

- **Kalibrointi.** Omassa laboratoriossa, sertifikaatin kanssa.

*Jatka tästä: huolto, koulutus, tuotetuki, asennus.*

## Mitä emme tee

> **Ohje.** Palvelut ja tuotteet, joita asiakkaat kysyvät mutta joita yritys ei tarjoa. Kerro, minne asiakas ohjataan.

- Emme tee mittauksia asiakkaan puolesta. Ohjaamme mittauspalvelukumppanille, katso [myynnin pelikirja](../03-functions/sales/playbook.md).

*Jatka tästä.*

## Ristiriidat ja avoimet kohdat

- Verkkosivuilla malli 200 näkyy yhä ilman 200-S-varianttia. Päättäjä: markkinointijohtaja.
