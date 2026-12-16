---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Example                                 # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Esimerkki: hyvä tarjous"              # nimi, jolla ihmiset tiedoston tuntevat
description: "Esimerkki hyvästä tarjouksesta ja perustelu sille, miksi se on hyvä; lue, kun teet tarjousta."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [myynti, tarjous, esimerkki]            # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:myyntijohtaja"
  at: "2027-03-12T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:myyntijohtaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: FN-SA-02                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Myyntijohtaja                          # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [sales]                           # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Yksi hyvä esimerkki opettaa agentille enemmän kuin pitkä pelikirja. Perustelu kertoo, mitä esimerkistä pitää oppia, jotta agentti ei kopioi pelkkää sanamuotoa.
>
> **Mistä kootaan.** Oikea tarjous, josta tuli kauppa, muokattuna niin, ettei asiakasta tunnista.
>
> **Ketä kuullaan.** Myyjä, joka teki tarjouksen, ja myyntijohtaja.
>
> **Mikä menee yleensä pieleen.** Esimerkki ei vastaa voimassa olevaa hinnastoa tai lupauksia. Kun ne muuttuvat, esimerkki päivitetään samana päivänä.
>
> **Valmis, kun.** Esimerkki noudattaa voimassa olevia tiedostoja ja perustelu kertoo, mitä siitä opitaan.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Esimerkki: hyvä tarjous

## Pyyntö

"Tarvitsemme kaksi laitetta jäteveden prosessimittauksiin. Kuuluuko pilvipalvelu mukaan?"

## Tarjous

> Hei Anna,
>
> Jäteveden prosessimittauksiin sopii malli 200-S, koska se on tehty kosteisiin olosuhteisiin. Tarjoamme kaksi laitetta, ja analyysiohjelmisto sisältyy hintaan.
>
> Pilvipalvelu on 1.4.2027 alkaen erillinen vuositilaus. Myyjämme kertoo sen hinnan, kun lähetämme tilausvahvistuksen.
>
> Toimitusaika vahvistetaan tilauksen yhteydessä. Seuraavaksi myyjämme Jukka soittaa sinulle torstaina ja käy läpi asennuspaikan olosuhteet.

## Miksi tämä on hyvä

- Ensimmäinen lause vastaa pyyntöön ja perustelee mallin valinnan.
- Pilvipalvelusta ei luvata mitään, mitä lupaukset eivät salli, eikä luonnoshintaa käytetä.
- Toimitusaikaa ei arvata.
- Seuraava askel ja sen ottaja on nimetty.
