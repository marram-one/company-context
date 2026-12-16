---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md
# Korvaa hakasulkeissa olevat arvot. Poista rivit, joita et tarvitse, paitsi type.

type: Policy                                # pakollinen · Policy, Playbook, Reference, Register, Guide, Example, Source, Decision
title: "[Nimi, jolla ihmiset tiedoston tuntevat]"
description: "[Yksi virke agentille: mitä tässä on ja milloin tämä luetaan.]"
tags: [hakusana]                            # samat sanat kuin sanastossa
status: draft                               # draft, kunnes vastuuhenkilö hyväksyy · sitten stable
stale_after: VVVV-KK-PP                     # tarkista viimeistään tänä päivänä
sources:                                    # mistä sisältö on koottu
  - resource: "[verkko-osoite tai /-alkuinen polku kansion juuresta]"
    title: "[Lähteen nimi]"
generated:                                  # kuka kirjoitti tämän version
  by: "human:[rooli]"
  at: VVVV-KK-PP
# verified lisätään, kun vastuuhenkilö hyväksyy:
# verified:
#   - by: "human:[rooli]"
#     at: VVVV-KK-PP

x-company-id: "[etuliite-numero]"                     # oma kenttä · etuliitteet: docs/header-fields.md
x-company-owner: "[Vastuuhenkilö roolina]"            # oma kenttä
x-company-version: "0.1"                              # oma kenttä
x-company-effective: VVVV-KK-PP                       # oma kenttä · voimassa tästä päivästä
x-company-applies_to: all                       # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                   # oma kenttä · public, internal, confidential, restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** [Kirjoita yhdellä tai kahdella virkkeellä, miksi agentti tarvitsee tämän säännön ja mitä tapahtuu ilman sitä.]
>
> **Mistä kootaan.** [Mistä ihmisille tehdyistä ohjeista, sopimuksista ja järjestelmistä sääntö kootaan.]
>
> **Ketä kuullaan.** [Ketä pitää haastatella. Ota mukaan ne, jotka tekevät työtä päivittäin, eivät vain ohjeen kirjoittaja.]
>
> **Mikä menee yleensä pieleen.** [Tyypillinen virhe tämän tiedoston kokoamisessa.]

# [Nimi]

## Periaate

> **Ohje.** Yksi tai kaksi virkettä. Agentti palaa tähän, kun mikään sääntö ei sovi tilanteeseen.

## Säännöt

> **Ohje.** Säännöt käskymuodossa, yksi riville. Kirjoita niin tarkasti, että noudattamisen voi tarkistaa. Viittaa toisiin tiedostoihin linkillä äläkä toista niitä.

*Jatka tästä.*

## Esimerkit

> **Ohje.** Tilanteita, joissa sääntöä sovelletaan. Agentti oppii esimerkeistä enemmän kuin säännöistä.

*Jatka tästä.*

## Rajat

> **Ohje.** Mitä agentti ei tee koskaan.

*Jatka tästä.*

## Siirrä ihmiselle, kun

> **Ohje.** Tilanteet, joissa agentti lopettaa. Yleiset siirtosäännöt ovat tiedostossa 01-company/escalation.md.

*Jatka tästä.*

## Poikkeukset

> **Ohje.** Toimintojen poikkeukset. Kirjaa, kuka hyväksyi ja milloin.

## Ristiriidat ja avoimet kohdat

> **Ohje.** Mitä ei ole päätetty. Jokaiselle päättäjä. Kun asia on päätetty, siirrä se oikeaan osioon.
