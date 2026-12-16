---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Kartta"                               # nimi, jolla ihmiset tiedoston tuntevat
description: "Mistä tiedostosta kukin asia löytyy ja saako tiedostoa käyttää; lue tämän jälkeen, kun olet lukenut aloitustiedoston, ja valitse tehtäväsi tarvitsemat tiedostot."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [kartta, sisällysluettelo]              # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:kansion-yllapitaja"
  at: "2027-03-15T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:kansion-yllapitaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: ROOT-02                                   # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Kansion ylläpitäjä                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.4"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Kartta kertoo agentille, mistä mikin asia löytyy, tarpeen mukaan eikä kansion mukaan. Se eroaa index.md-tiedostoista siinä, että se on järjestetty sen mukaan, mitä agentti tarvitsee, ja kertoo tiedoston tilan.
>
> **Mistä kootaan.** Kansion tiedostot ja niiden otsakkeet.
>
> **Ketä kuullaan.** Kansion ylläpitäjä.
>
> **Mikä menee yleensä pieleen.** Kartta jää jälkeen, kun tiedostoja lisätään. Päivitä kartta samassa muutoksessa, jossa tiedosto lisätään, poistetaan tai sen tila muuttuu.
>
> **Valmis, kun.** Jokaisella käytössä olevalla tiedostolla on rivi, ja luonnokset on merkitty tilaan "luonnos, älä käytä".

# Kartta

Lue vain tässä mainittuja tiedostoja. Käytä vain tiedostoja, joiden tila on hyväksytty.

## Yritys

| Kun tarvitset | Lue | Tila |
|---|---|---|
| Mitä saa luvata ja mitä ei | [01-company/promises.md](01-company/promises.md) | hyväksytty |
| Hyvitys- ja alennusrajat, kuka päättää mistä | [01-company/authority-limits.md](01-company/authority-limits.md) | hyväksytty |
| Milloin siirrät asian ihmiselle ja kenelle | [01-company/escalation.md](01-company/escalation.md) | hyväksytty |
| Miten kirjoitamme ja puhumme | [01-company/tone-of-voice.md](01-company/tone-of-voice.md) | hyväksytty |
| Sanojen merkitykset ja tuotenimet | [01-company/glossary.md](01-company/glossary.md) | hyväksytty |
| Asiakkaiden ja henkilöstön tiedot | [01-company/data-handling.md](01-company/data-handling.md) | hyväksytty |
| Mitä pitää aina kirjata | [01-company/quality-requirements.md](01-company/quality-requirements.md) | hyväksytty |
| Mitä emme tee, vaikka asiakas pyytäisi | [01-company/values.md](01-company/values.md) | hyväksytty |
| Mitä teknisiä tietoja saa luovuttaa ja kenelle | [01-company/export-control.md](01-company/export-control.md) | hyväksytty, rajattu |

## Tarjonta

| Kun tarvitset | Lue | Tila |
|---|---|---|
| Tuotteet, ohjelmisto, pilvipalvelu ja palvelut | [02-offering/products-and-services.md](02-offering/products-and-services.md) | hyväksytty |
| Hinnat ja ehdot | [02-offering/prices-and-terms.md](02-offering/prices-and-terms.md) | hyväksytty, voimassa 31.3.2027 asti |
| Uusi hinnasto 1.4.2027 alkaen | [02-offering/prices-and-terms-v3-draft.md](02-offering/prices-and-terms-v3-draft.md) | luonnos, älä käytä |

## Toiminnot

| Kun tarvitset | Lue | Tila |
|---|---|---|
| Miten tuotetuki käsittelee kysymyksen ja reklamaation | [03-functions/customer-support/playbook.md](03-functions/customer-support/playbook.md) | hyväksytty |
| Asiakkaan kuvaama vika tai oire | [03-functions/customer-support/troubleshooting-judgement.md](03-functions/customer-support/troubleshooting-judgement.md) | hyväksytty |
| Miltä hyvä tukivastaus näyttää | [03-functions/customer-support/response-examples.md](03-functions/customer-support/response-examples.md) | hyväksytty |
| Mikä ohje koskee mitäkin mallia ja versiota | [03-functions/customer-support/source-map.md](03-functions/customer-support/source-map.md) | hyväksytty |
| Asiat, joista ei ole vielä päätetty | [03-functions/customer-support/open-decisions.md](03-functions/customer-support/open-decisions.md) | hyväksytty |
| Miten myynti tekee tarjouksen | [03-functions/sales/playbook.md](03-functions/sales/playbook.md) | hyväksytty |
| Esimerkki hyvästä tarjouksesta | [03-functions/sales/examples/quote-example.md](03-functions/sales/examples/quote-example.md) | hyväksytty |
| Miten jälleenmyyjiä tuetaan | [03-functions/distributors/playbook.md](03-functions/distributors/playbook.md) | hyväksytty |
| Kalibrointi- ja huoltokäynnin kulku | [03-functions/field-service/playbook.md](03-functions/field-service/playbook.md) | hyväksytty |
| Miten hankinta pyytää tarjouksen alihankkijalta | [03-functions/procurement/playbook.md](03-functions/procurement/playbook.md) | luonnos, älä käytä |

## Lähdeaineisto

| Kun tarvitset | Lue | Tila |
|---|---|---|
| Käyttöohjeet, julkaisutiedotteet ja vanhat tietopankkiartikkelit | [08-sources/index.md](08-sources/index.md) ja toiminnon lähdekartta | lähdeaineisto |
