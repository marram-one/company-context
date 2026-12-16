---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Tietojen käsittely"                   # nimi, jolla ihmiset tiedoston tuntevat
description: "Mitä asiakkaiden, työntekijöiden ja kumppaneiden tietoja agentti saa käyttää, yhdistää ja kertoa; lue ennen kuin haet, yhdistät tai kerrot tietoa henkilöstä tai asiakkaasta."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [tietosuoja, henkilötiedot, mittausdata]  # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-08-20                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/hallinto/tietosuojaseloste-2026.pdf
    title: Tietosuojaseloste 2026
  - resource: https://example.sharepoint.com/sites/it/kayttooikeusohje-2026.pdf
    title: Käyttöoikeusohje 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tietosuojavastaava"
  at: "2027-02-15T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2027-02-20T12:00:00+02:00"
x-company-id: CO-07                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tietosuojasta vastaava                 # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.1"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-02-20                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti näkee usein enemmän tietoa kuin yksikään työntekijä, ja se voi yhdistää tietoja, joita ihminen ei koskaan yhdistäisi. Tämä tiedosto kertoo, mitä saa käyttää, ja käyttöoikeudet järjestelmissä varmistavat sen.
>
> **Mistä kootaan.** Tietosuojaseloste, käyttöoikeusohje, henkilöstöhallinnon ohjeet, asiakassopimusten tietoehdot ja tietoturvapolitiikka.
>
> **Ketä kuullaan.** Tietosuojasta vastaava, IT, HR ja asiakkaiden kanssa sopimuksia tekevä myynti.
>
> **Mikä menee yleensä pieleen.** Tiedostoon kopioidaan tietosuojaselosteen lakikieli. Agentti tarvitsee konkreettiset säännöt tilanteisiin, kuten mitä sanotaan, kun asiakas kysyy, miksi huoltomies ei tullut.
>
> **Valmis, kun.** Jokainen sääntö on kirjoitettu tilanteena, rajat on asetettu myös käyttöoikeuksiin ja jokaiselle tietoryhmälle on kerrottu, saako sitä yhdistää muuhun tietoon.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Tietojen käsittely

## Periaate

> **Ohje.** Yksi tai kaksi virkettä.

Käytä vain sitä tietoa, jota käsillä oleva tehtävä tarvitsee. Älä yhdistä tietoja, joita ihminenkään ei saisi yhdistää.

## Säännöt

> **Ohje.** Säännöt tilanteina. Jokaisesta tilanteesta kerrotaan, mitä agentti tekee ja mitä se jättää tekemättä.

- Käsittele yhtä asiakasta ja yhtä asiaa kerrallaan. Älä hae muiden asiakkaiden tietoja tai mittaustuloksia vertailuksi.
- Työntekijän poissaolon syytä ei kerrota asiakkaille, jälleenmyyjille eikä kollegoille. Kerro vain, että henkilö on poissa ja kuka hoitaa asian sillä aikaa.

*Jatka tästä: asiakkaan mittausdata, terveystiedot, ulkopuoliset palvelut, tallennus ja poisto, tunnistautuminen puhelimessa.*

## Tietoryhmät

> **Ohje.** Taulukko yrityksen tietoryhmistä: saako agentti käyttää, yhdistää ja kertoa. Täytä vain ryhmät, joita agentit näkevät.

| Tieto | Käyttää | Yhdistää muuhun | Kertoa ulos |
|---|---|---|---|
| Asiakkaan mittausdata | Vain asiakkaan omaan asiaan | Ei | Vain asiakkaalle itselleen |

*Jatka tästä: yhteystiedot, tilaushistoria, tiketit, työntekijöiden tiedot, jälleenmyyjien tiedot.*

## Ristiriidat ja avoimet kohdat

- Vianetsintäagentti lukee laitteiden lokeja, joissa voi olla asiakkaan mittausdataa. Päätetään, saako lokeja käyttää vertailuun muiden asiakkaiden lokien kanssa, jos asiakas ei ole tunnistettavissa. Päättäjä: tietosuojasta vastaava.
