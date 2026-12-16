---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md
# Korvaa hakasulkeissa olevat arvot. Poista rivit, joita et tarvitse, paitsi type.

type: Reference                                # pakollinen · Policy, Playbook, Reference, Register, Guide, Example, Source, Decision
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
> **Mitä varten.** [Mitä hakutietoa tiedostossa on ja mitä agentti tekee ilman sitä.]
>
> **Mistä kootaan.** [Mistä tieto kootaan ja mikä lähde on oikea, jos lähteet ovat ristiriidassa.]
>
> **Ketä kuullaan.** [Kuka tietää, onko tieto ajan tasalla.]
>
> **Mikä menee yleensä pieleen.** [Hakutieto vanhenee. Kirjaa voimassaolo tekstiin ja stale_after-kenttään.]

# [Nimi]

## [Taulukko tai lista]

> **Ohje.** Yksi rivi asiaa kohden. Kirjaa voimassaolo, jos tieto muuttuu tiettynä päivänä.

| [Sarake] | [Sarake] | Huomio |
|---|---|---|
| *Jatka tästä.* | | |

## Rajat

> **Ohje.** Mitä tästä tiedosta ei saa kertoa tai luvata.

## Ristiriidat ja avoimet kohdat
