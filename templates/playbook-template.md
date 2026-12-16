---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md
# Korvaa hakasulkeissa olevat arvot. Poista rivit, joita et tarvitse, paitsi type.

type: Playbook                                # pakollinen · Policy, Playbook, Reference, Register, Guide, Example, Source, Decision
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
> **Mitä varten.** [Mitä työtä pelikirja kuvaa ja kuka sitä tekee: ihminen, agentti vai molemmat.]
>
> **Mistä kootaan.** [Nykyiset työohjeet, järjestelmän vaiheet ja kokeneimman tekijän tapa tehdä työ.]
>
> **Ketä kuullaan.** [Toiminnon vetäjä ja kaksi kokenutta tekijää. Pyydä heitä tekemään kolme oikeaa tapausta ääneen.]
>
> **Mikä menee yleensä pieleen.** [Pelikirjaan kopioidaan yrityksen tason säännöt. Viittaa niihin linkillä.]

# [Toiminto]: [työ]

## Periaate

> **Ohje.** Missä järjestyksessä asiat tärkeysjärjestyksessä tehdään.

## Kulku

> **Ohje.** Askeleet järjestyksessä. Jokainen askel kertoo, mistä tiedostosta tieto tulee ja mitä ei saa arvata.

1. *Jatka tästä.*

## Tarkennukset yrityksen tasoon

> **Ohje.** Toiminnon omat tarkennukset. Ne eivät kumoa yrityksen tasoa. Jos tarvitset poikkeuksen, ylemmän tason vastuuhenkilö hyväksyy sen ja se kirjataan ylemmän tason tiedostoon.

## Esimerkit

> **Ohje.** Linkki esimerkkeihin, esimerkiksi examples/-kansioon.

## Siirrä ihmiselle, kun

*Jatka tästä.*

## Ristiriidat ja avoimet kohdat
