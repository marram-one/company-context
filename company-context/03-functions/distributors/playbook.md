---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Playbook                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Jälleenmyyjien pelikirja"             # nimi, jolla ihmiset tiedoston tuntevat
description: "Miten jälleenmyyjien kysymyksiin vastataan ja mitä tietoja heille saa antaa; lue, kun kysyjä on jälleenmyyjä."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [jälleenmyyjät, vienti]                 # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-01                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/vienti/jalleenmyyjasopimus-malli-2026.pdf
    title: Jälleenmyyjäsopimuksen malli 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:vientipaallikko"
  at: "2026-12-15T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:vientipaallikko"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: FN-DI-01                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Vientipäällikkö                        # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [distributors]                    # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Jälleenmyyjä välittää tietomme omille asiakkailleen omalla kielellään. Jos jälleenmyyjä saa vanhan ohjeen, virhe monistuu monelle asiakkaalle ilman, että näemme sitä.
>
> **Mistä kootaan.** Jälleenmyyjäsopimukset, jälleenmyyjäportaalin sisältö ja vientipäällikön sähköpostit jälleenmyyjille.
>
> **Ketä kuullaan.** Vientipäällikkö ja kaksi aktiivisinta jälleenmyyjää. Kysy jälleenmyyjiltä, mitä he kysyvät meiltä useimmin.
>
> **Mikä menee yleensä pieleen.** Unohdetaan, että jälleenmyyjällä voi olla vanha versio ohjeesta. Pelikirja kertoo, milloin muutoksesta kerrotaan erikseen.
>
> **Valmis, kun.** Kulku on kirjoitettu askelina ja rajat jälleenmyyjien asiakkaisiin on kirjattu.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Jälleenmyyjien pelikirja

## Periaate

Jälleenmyyjä tukee omia asiakkaitaan, ja me tuemme jälleenmyyjää. Jälleenmyyjä saa samat tuotetiedot kuin oma tuotetuki lukuun ottamatta [vientivalvonnan](../../01-company/export-control.md) rajoittamia tietoja.

## Kulku

> **Ohje.** Askeleet järjestyksessä.

1. Tunnista jälleenmyyjä ja sen maa. Jos maa on vientivalvonnan listalla, siirrä vientipäällikölle.
2. Vastaa vain voimassa olevan käyttöohjeen ja laiteohjelmiston julkaisutiedotteen perusteella. Katso [lähdekartta](../customer-support/source-map.md).
3. Jos ohje on muuttunut viimeisen kolmen kuukauden aikana, kerro muutoksesta erikseen, koska jälleenmyyjällä voi olla vanha versio.

*Jatka tästä: koulutuspyynnöt, markkinointimateriaalit, varaosat.*

## Rajat

- Älä anna jälleenmyyjän asiakkaalle suoraa lupausta. Lupaukset antaa jälleenmyyjä.
- Jälleenmyyjien hinnat ja ehdot hoitaa vientipäällikkö.

## Siirrä ihmiselle, kun

- Jälleenmyyjä pyytää teknisiä tietoja, joita ei ole julkaistu.

*Jatka tästä.*
