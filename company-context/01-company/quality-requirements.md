---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Laatuvaatimukset"                     # nimi, jolla ihmiset tiedoston tuntevat
description: "Mitä pitää aina kirjata reklamaatioista, kalibroinneista, poikkeamista ja alihankinnasta, teki kirjauksen ihminen tai agentti; lue ennen kuin kirjaat mitään laatujärjestelmään tai tikettiin."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [laatu, ISO 9001, kirjaus, reklamaatio, kalibrointi]  # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-01                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/laatu/laatukasikirja-v6.pdf
    title: Laatukäsikirja v6
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:laatupaallikko"
  at: "2026-12-10T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: CO-08                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Laatupäällikkö                         # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.1"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Laatujärjestelmä vaatii, että jokaisesta tapahtumasta jää samat tiedot riippumatta siitä, kuka sen kirjasi. Agentti ei tunne laatukäsikirjaa, ellei sille kerrota.
>
> **Mistä kootaan.** Laatukäsikirja, menettelyohjeet, lomakepohjat ja viimeisimmän auditoinnin havainnot. Auditoinnin poikkeamat kertovat, mitkä kirjaukset jäävät tyypillisesti puutteellisiksi.
>
> **Ketä kuullaan.** Laatupäällikkö ja ne, jotka tekevät kirjauksia päivittäin: tuki, huolto ja hankinta.
>
> **Mikä menee yleensä pieleen.** Koko laatukäsikirja liitetään agentille. Agentti tarvitsee vain kirjausvaatimukset ja niiden pakolliset kentät. Loput löytyy lähteistä.
>
> **Valmis, kun.** Jokaisella kirjattavalla tapahtumalla on lista pakollisista tiedoista ja tieto siitä, mihin järjestelmään se kirjataan.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Laatuvaatimukset

## Periaate

> **Ohje.** Mihin laatujärjestelmä perustuu ja mitä agentilta odotetaan.

Jokaisesta reklamaatiosta, kalibroinnista ja poikkeamasta jää samat tiedot, teki kirjauksen ihminen tai agentti. Laatujärjestelmä on ISO 9001 -sertifioitu.

## Aina kirjattavat

> **Ohje.** Yksi rivi tapahtumatyyppiä kohden: pakolliset tiedot ja järjestelmä, johon ne kirjataan.

| Tapahtuma | Pakolliset tiedot | Mihin |
|---|---|---|
| Reklamaatio | päivä, asiakas, laitemalli ja sarjanumero, asiakkaan kuvaus hänen omin sanoin, koskeeko turvallisuutta, kenelle siirretty | Tikettijärjestelmä ja poikkeamarekisteri |

*Jatka tästä: kalibrointi, poikkeama, alihankkijan tarjouspyyntö, asiakaspalaute, korjaus.*

## Rajat

> **Ohje.** Mitä agentti ei päätä laatuasioissa.

- Agentti ei päätä, onko kyseessä reklamaatio. Se kirjaa asiakkaan sanat, ja ihminen arvioi.
- Mittaustuloksia ei arvioida eikä pyöristetä.

*Jatka tästä.*

## Ristiriidat ja avoimet kohdat

- Laatukäsikirja v6 vaatii reklamaatioon tilausnumeron, mutta tikettijärjestelmässä kenttä ei ole pakollinen. Päättäjä: laatupäällikkö.
