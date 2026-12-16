---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Register                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Avoimet päätökset"                    # nimi, jolla ihmiset tiedoston tuntevat
description: "Tuotetuen asiat, joista yritys ei ole vielä päättänyt; agentti ei päätä näistä, vaan siirtää asian ihmiselle; lue, kun tilanne liittyy johonkin listan asiaan."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [päätökset, avoimet, tuotetuki]         # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-04-30                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tuotetukipaallikko"
  at: "2027-03-05T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:tuotetukipaallikko"
    at: "2027-03-05T12:00:00+02:00"
x-company-id: FN-CS-05                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotetukipäällikkö                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-05                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [customer-support]                # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Kun kansiota rakennetaan, löytyy asioita, joista kukaan ei ole päättänyt. Ihminen hoitaa ne tapauskohtaisesti, mutta agentti tarvitsee tiedon siitä, ettei päätöstä ole. Lista lyhenee, kun asioita päätetään.
>
> **Mistä kootaan.** Kaikkien muiden tiedostojen Ristiriidat ja avoimet kohdat -osiot sekä haastatteluissa vastaan tulleet kysymykset, joihin kukaan ei osannut vastata.
>
> **Ketä kuullaan.** Tuotetukipäällikkö kokoaa, ja kukin päättäjä päättää omasta asiastaan.
>
> **Mikä menee yleensä pieleen.** Lista kasvaa, mutta kukaan ei päätä mitään. Jokaisella rivillä on päättäjä ja päivä, johon mennessä päätetään. Lista käydään läpi kuukausikatsauksessa.
>
> **Valmis, kun.** Jokaisella avoimella asialla on päättäjä ja määräpäivä, ja päätetyt asiat on siirretty oikeisiin tiedostoihin.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Avoimet päätökset

> **Ohje.** Yksi rivi jokaista avointa asiaa kohden. Kun asia on päätetty, siirrä päätös oikeaan tiedostoon ja poista rivi.

| Asia | Miksi avoin | Mitä agentti tekee sillä välin | Päättäjä | Päätetään viimeistään |
|---|---|---|---|---|
| Virhekoodin E12 raja-arvo vanhoissa laitteissa | Vanha tietopankkiartikkeli ja käyttöohje ovat ristiriidassa laiteohjelmistoa 3.x käyttävissä laitteissa | Siirtää tukiinsinöörille | Tuotekehityksen vetäjä | 2027-04-15 |
| Korjataanko yli viisi vuotta vanha laite takuun ulkopuolella | Varaosien saatavuus vaihtelee | Ei lupaa korjausta, siirtää tuotetukeen | Huoltopäällikkö | 2027-04-30 |

*Jatka tästä: asiat, jotka nousevat esiin, kun täytät muita tiedostoja.*
