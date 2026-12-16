---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Hinnat ja ehdot, luonnos"             # nimi, jolla ihmiset tiedoston tuntevat
description: "Luonnos: hinnasto, joka tulee voimaan 1.4.2027, kun se on hyväksytty; älä käytä tätä tiedostoa, vaan tiedostoa prices-and-terms.md."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [hinnasto, luonnos]                     # hakusanat, samat sanat kuin sanastossa
status: draft                                 # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-09-30                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/myynti/hinnasto-2027-04-luonnos.xlsx
    title: Hinnastoluonnos huhtikuu 2027
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:myyntijohtaja"
  at: "2027-03-15T12:00:00+02:00"
x-company-id: OF-02                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Myyntijohtaja                          # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "3.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-04-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Tämä tiedosto näyttää, miten luonnos elää kansiossa voimassa olevan version rinnalla. Otsakkeessa `status: draft` kertoo agentille, ettei tiedostoa käytetä. Tiedostolla ei ole vielä `verified`-kenttää, koska kukaan ei ole hyväksynyt sitä.
>
> **Tunniste.** Luonnos käyttää samaa tunnistetta (OF-02) kuin voimassa oleva hinnasto, koska kyse on saman dokumentin seuraavasta versiosta.
>
> **Kun luonnos hyväksytään.** Katso kansion [README](README.md), kohta Luonnos ja voimassa oleva versio.

# Hinnat ja ehdot · LUONNOS

Tämä on luonnos. Älä käytä ennen kuin otsakkeen tila on `stable` ja kartassa lukee hyväksytty.

| Tuote tai palvelu | Hinta (alv 0 %) |
|---|---|
| Malli 200 tai 200-S | [hinta] |
| Malli 300 | [hinta] |
| Pilvipalvelu, vuositilaus | [hinta] / laite / vuosi |
| Kalibrointi | [hinta] / laite |
