---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Lähdekartta"                          # nimi, jolla ihmiset tiedoston tuntevat
description: "Mikä käyttöohje, julkaisutiedote ja tietopankkiartikkeli koskee mitäkin mallia ja laiteohjelmistoversiota, ja mitkä lähteet ovat vanhentuneita; lue ennen kuin vastaat lähteen perusteella."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [lähteet, mallit, laiteohjelmisto]      # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-30                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: /08-sources/index.md
    title: Lähdeaineistot
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tuotepaallikko"
  at: "2027-02-20T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:tuotetukipaallikko"
    at: "2027-02-25T12:00:00+02:00"
x-company-id: FN-CS-04                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotepäällikkö                         # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-02-25                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [customer-support, distributors]  # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti löytää käyttöohjeesta vastauksen, mutta ei tiedä, koskeeko ohje asiakkaan mallia ja versiota. Lähdekartta kertoo sen. Ilman karttaa agentti neuvoo mallin 200-S asiakasta mallin 200 ohjeella.
>
> **Mistä kootaan.** Kaikki käyttöohjeet versioineen, laiteohjelmiston julkaisutiedotteet ja vanhat tietopankkiartikkelit. Käy jokainen lähde läpi ja merkitse, mitä mallia ja versiota se koskee.
>
> **Ketä kuullaan.** Tuotepäällikkö ja tuotekehitys. Tuki tietää, mitkä lähteet ovat käytännössä vanhentuneita.
>
> **Mikä menee yleensä pieleen.** Kartta tehdään kerran eikä päivitetä, kun uusi versio julkaistaan. Toinen virhe on jättää aukot merkitsemättä: agentin pitää tietää, mistä lähdettä ei ole.
>
> **Valmis, kun.** Jokaisella mallilla ja laiteohjelmistoversiolla on rivi, ja aukot on merkitty.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Lähdekartta

## Mallit, versiot ja lähteet

> **Ohje.** Yksi rivi jokaista mallin ja laiteohjelmistoversion yhdistelmää kohden. Merkitse aukko sanalla PUUTTUU.

| Malli | Laiteohjelmisto | Käyttöohje | Julkaisutiedote | Huomio |
|---|---|---|---|---|
| 200-S | 4.2–4.3 | Malli 200 ja 200-S, käyttöohje 2026-09 | 4.2, 4.3 | Päivitysohje muuttui versiossa 4.2. |
| 300 | 4.x | Malli 300, käyttöohje 2025-04 | 4.3 | Käyttöohjetta ei ole valmisteltu koneelle. Älä käytä teknisiin arvoihin. |
| 300 | 3.x | PUUTTUU | PUUTTUU | Vanhat laitteet. Siirrä tukiinsinöörille. |

*Jatka tästä: malli 200 versioittain, analyysiohjelmisto, pilvipalvelu.*

## Vanhentuneet lähteet

> **Ohje.** Lähteet, joita ei enää käytetä, vaikka ne ovat yhä saatavilla. Kerro, mikä on korvannut ne.

| Lähde | Miksi vanhentunut | Korvaa |
|---|---|---|
| Tietopankkiartikkeli KB-0142 | E12:n raja-arvo muuttui laiteohjelmistossa 4.2 | Käyttöohje 2026-09, luku 7 |

*Jatka tästä.*
