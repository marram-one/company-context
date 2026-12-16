---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Hinnat ja ehdot"                      # nimi, jolla ihmiset tiedoston tuntevat
description: "Voimassa oleva hinnasto ja myyntiehdot 31.3.2027 asti; lue, kun kerrot hinnan tai ehdon; älä käytä luonnoshinnastoa."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [hinnasto, ehdot, takuu]                # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-03-31                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/myynti/hinnasto-2026-10.xlsx
    title: Hinnasto lokakuu 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:myyntijohtaja"
  at: "2026-09-25T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:myyntijohtaja"
    at: "2026-10-01T12:00:00+02:00"
x-company-id: OF-02                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Myyntijohtaja                          # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "2.3"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2026-10-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti kertoo hintoja vain tästä tiedostosta. Kun hinnasto on kopioitu agentin asetuksiin, se jää vanhaksi heti seuraavassa hinnanmuutoksessa.
>
> **Mistä kootaan.** Voimassa oleva hinnasto, myynti- ja toimitusehdot sekä takuuehdot.
>
> **Ketä kuullaan.** Myyntijohtaja ja talous.
>
> **Mikä menee yleensä pieleen.** Hinnasto kopioidaan ilman voimassaoloaikaa. Kirjoita aina, mihin asti hinnat ovat voimassa, ja aseta stale_after samaan päivään.
>
> **Valmis, kun.** Jokaisella hinnalla on yksikkö ja arvonlisäveron käsittely, ja voimassaolo on kirjattu sekä tekstiin että otsakkeeseen.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Hinnat ja ehdot

Voimassa 31.3.2027 asti. Uusi hinnasto on luonnoksena tiedostossa [prices-and-terms-v3-draft.md](prices-and-terms-v3-draft.md), eikä sitä saa vielä käyttää.

## Hinnat

> **Ohje.** Hinnat ovat pohjassa paikkamerkkejä. Kirjoita omat hintasi ja yksiköt.

| Tuote tai palvelu | Hinta (alv 0 %) |
|---|---|
| Malli 200 tai 200-S | [hinta] |
| Pilvipalvelu | Sisältyy laitteen hintaan kolmeksi vuodeksi |

*Jatka tästä: malli 300, kalibrointi, huolto, koulutus, rahti.*

## Ehdot

> **Ohje.** Ehdot, joita asiakkaat kysyvät. Pitkät sopimusehdot jäävät lähteeseen. Tähän tulee se, mitä agentti saa kertoa.

- Toimitusaika vahvistetaan aina tuotannolta. Katso [myynnin pelikirja](../03-functions/sales/playbook.md).
- Takuu 24 kuukautta.

*Jatka tästä: maksuehdot, toimitusehto, palautusoikeus.*

## Rajat

- Älä anna hinta-arviota korjauksesta. Katso [promises.md](../01-company/promises.md).
- Jälleenmyyjien hinnat ovat jälleenmyyjäsopimuksissa eivätkä tässä tiedostossa.
