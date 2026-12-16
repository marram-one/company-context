---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Playbook                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Myynnin pelikirja: tarjous"           # nimi, jolla ihmiset tiedoston tuntevat
description: "Miten tarjousluonnos tehdään tarjouspyynnöstä; lue, kun teet tarjousta tai vastaat tarjouspyyntöön."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [myynti, tarjous]                       # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/myynti/tarjouspohja-2026.docx
    title: Tarjouspohja 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:myyntijohtaja"
  at: "2027-03-12T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:myyntijohtaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: FN-SA-01                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Myyntijohtaja                          # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.2"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [sales]                           # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Tarjous on asiakirja, jonka myyjä lähettää omissa nimissään. Jos agentin luonnos on väärä ja myyjä luottaa siihen, virhe menee asiakkaalle myyjän allekirjoituksella.
>
> **Mistä kootaan.** Tarjouspohja, hyvät ja huonot tarjoukset viimeiseltä vuodelta, myyntiehdot ja myyjien oma tapa selvittää asiakkaan tarve.
>
> **Ketä kuullaan.** Myyntijohtaja ja kaksi myyjää. Kysy myyjiltä, mitä he korjaavat agentin tai uuden myyjän tarjouksista useimmin.
>
> **Mikä menee yleensä pieleen.** Pelikirjaan kirjoitetaan tarjouspohjan rakenne. Agentti tarvitsee päätökset: miten malli valitaan, mistä hinta tulee ja mitä ei arvata.
>
> **Valmis, kun.** Kulku on kirjoitettu askelina, ja jokainen askel kertoo, mistä tieto tulee ja mitä ei saa arvata.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Myynnin pelikirja: tarjous

## Periaate

Tarjous vastaa siihen, mitä asiakas pyysi, ja kertoo, mitä seuraavaksi tapahtuu. Myyjä tarkistaa ja lähettää jokaisen tarjouksen.

## Kulku

> **Ohje.** Askeleet järjestyksessä. Jokainen askel kertoo, mistä tiedostosta tieto tulee.

1. Selvitä käyttötarkoitus ja olosuhteet. Ne ratkaisevat, sopiiko malli 200 vai 200-S.
2. Valitse tiedostosta [products-and-services.md](../../02-offering/products-and-services.md) malli, joka vastaa pyyntöä. Jos sopivaa mallia ei ole, siirrä myyjälle.
3. Ota hinnat vain tiedostosta [prices-and-terms.md](../../02-offering/prices-and-terms.md). Ei alennuksia.
4. Kirjaa toimitusaika vain tuotannon vahvistamana. Jos vahvistusta ei ole, kirjoita "toimitusaika vahvistetaan tilauksen yhteydessä".
5. Kerro lopuksi seuraava askel: kuka ottaa yhteyttä ja milloin.

*Jatka tästä: pilvipalvelu, lisävarusteet, koulutus, saateviesti.*

## Tarkennukset yrityksen tasoon

- Uuden kokoonpanolinjan kapasiteettia ei käytetä toimitusajoissa ennen kuin tuotanto on ilmoittanut linjan käyttöönotosta.
- Mittauspalvelupyynnöt ohjataan kumppanille. Tarjoukseen kirjoitetaan vain kumppanin nimi ja yhteystieto, jotka myyjä lisää.

## Esimerkit

Katso [esimerkkitarjous](examples/quote-example.md).

## Siirrä ihmiselle, kun

- Pyyntö tulee maasta, jota [vientivalvonta](../../01-company/export-control.md) koskee.
- Asiakas pyytää alennusta tai vertaa kilpailijan hintaan.

*Jatka tästä.*
