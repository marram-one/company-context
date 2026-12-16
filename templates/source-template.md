---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md
# Korvaa hakasulkeissa olevat arvot. Poista rivit, joita et tarvitse, paitsi type.

type: Source                                # pakollinen · Policy, Playbook, Reference, Register, Guide, Example, Source, Decision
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
x-company-applies_to: [toiminto]                       # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                   # oma kenttä · public, internal, confidential, restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Lähdetiedosto on alkuperäisen aineiston Markdown-versio koneelle ja sen tarkistusmuistio. Esimerkki: company-context/08-sources/customer-support/kb-0142-e12-error.md.
>
> **Mistä kootaan.** Alkuperäinen aineisto. Merkitse sen sijainti sources-kenttään.
>
> **Ketä kuullaan.** Aineiston vastuuhenkilö tarkistaa Markdown-version alkuperäistä vasten.
>
> **Mikä menee yleensä pieleen.** Muunnos tehdään koneellisesti eikä tarkisteta. Taulukot, kuvat ja kaksipalstainen teksti menevät usein sekaisin.

# [Lähteen nimi]

## Koskee

> **Ohje.** Mitä malleja, versioita tai tilanteita lähde koskee.

## Sisältö

> **Ohje.** Lähteen sisältö Markdownina. Taulukot taulukoina, kuvat sanallisina kuvauksina.

## Tarkistusmuistio

> **Ohje.** Mitä lähteestä poimittiin, mikä oli vanhentunutta tai ristiriidassa ja mihin tiedostoon tieto vietiin.

| Kohta lähteessä | Havainto | Mitä tehtiin |
|---|---|---|
| *Jatka tästä.* | | |
