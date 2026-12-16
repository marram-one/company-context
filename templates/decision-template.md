---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md
# Korvaa hakasulkeissa olevat arvot. Poista rivit, joita et tarvitse, paitsi type.

type: Decision                                # pakollinen · Policy, Playbook, Reference, Register, Guide, Example, Source, Decision
title: "[Nimi, jolla ihmiset tiedoston tuntevat]"
description: "[Yksi virke agentille: mitä tässä on ja milloin tämä luetaan.]"
tags: [hakusana]                            # samat sanat kuin sanastossa
status: stable                              # päätös on voimassa, kun se on hyväksytty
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
> **Mitä varten.** Päätöstiedosto kirjaa yksittäisen päätöksen ja sen perustelut. Agentti tarvitsee sen, kun päätös vaikuttaa siihen, mitä se tekee. Ihminen tarvitsee sen, kun joku kysyy, miksi asia on näin.
>
> **Mistä kootaan.** Johtoryhmän muistiot, sähköpostit ja palaverit, joissa asia päätettiin.
>
> **Ketä kuullaan.** Päättäjä.
>
> **Mikä menee yleensä pieleen.** Päätös kirjataan, mutta sitä ei viedä tiedostoihin, joita se koskee. Kirjaa kohtaan Seuraukset, mitkä tiedostot muuttuivat.

# [Päätös yhdellä lauseella]

## Päätös

> **Ohje.** Mitä päätettiin, kuka päätti ja milloin.

## Konteksti

> **Ohje.** Miksi asia piti päättää.

## Vaihtoehdot

> **Ohje.** Mitä muita vaihtoehtoja oli.

## Perustelut

## Seuraukset

> **Ohje.** Mitkä kansion tiedostot muuttuivat ja mitä agentit tekevät nyt toisin.
