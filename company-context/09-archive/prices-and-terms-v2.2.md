---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Hinnat ja ehdot, versio 2.2"          # nimi, jolla ihmiset tiedoston tuntevat
description: "Korvattu: hinnasto, joka oli voimassa 1.4.–30.9.2026; käytä tiedostoa /02-offering/prices-and-terms.md."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [hinnasto, arkisto]                     # hakusanat, samat sanat kuin sanastossa
status: deprecated                            # draft = ei käytössä · stable = käytössä · deprecated = korvattu
superseded_by: /02-offering/prices-and-terms.md  # korvatun tiedoston seuraaja
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/myynti/hinnasto-2026-04.xlsx
    title: Hinnasto huhtikuu 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:myyntijohtaja"
  at: "2026-03-25T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:myyntijohtaja"
    at: "2026-04-01T12:00:00+02:00"
x-company-id: OF-02                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Myyntijohtaja                          # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "2.2"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2026-04-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

# Hinnat ja ehdot · versio 2.2 · KORVATTU

Voimassa 1.4.–30.9.2026. Korvattu versiolla 2.3, kun kalibroinnin hinta ja takuuehto muuttuivat.

| Tuote tai palvelu | Hinta (alv 0 %) |
|---|---|
| Malli 200 | [hinta] |
| Malli 300 | [hinta] |
| Kalibrointi | [hinta] / laite |

Takuu 12 kuukautta.
