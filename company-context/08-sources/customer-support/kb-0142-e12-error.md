---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Source                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "KB-0142: virhekoodi E12"              # nimi, jolla ihmiset tiedoston tuntevat
description: "Vanha tietopankkiartikkeli virhekoodista E12 ja sen tarkistusmuistio; artikkelin raja-arvo on vanhentunut laiteohjelmistosta 4.2 alkaen; käytä harkintakorttia, älä tätä artikkelia."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [E12, vianetsintä, tietopankki]         # hakusanat, samat sanat kuin sanastossa
status: deprecated                            # draft = ei käytössä · stable = käytössä · deprecated = korvattu
superseded_by: /03-functions/customer-support/troubleshooting-judgement.md  # korvatun tiedoston seuraaja
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.zendesk.com/hc/fi/articles/0142
    title: Tietopankkiartikkeli KB-0142, 2023
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tukiinsinoori"
  at: "2027-02-28T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:tuotetukipaallikko"
    at: "2027-03-01T12:00:00+02:00"
x-company-id: SRC-CS-0142                               # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotetukipäällikkö                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-applies_to: [customer-support]                # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko omasta lähteestäsi**
>
> **Mitä tämä esimerkki näyttää.** Tyypillisen vanhan tietopankkiartikkelin ja sen tarkistuksen. Artikkelissa on oikeaa tietoa, vanhentunutta tietoa ja oletus, joka johtaa väärään neuvoon. Tarkistusmuistio kertoo, mitä artikkelista otettiin käyttöön ja mihin.
>
> **Miksi tila on deprecated.** Artikkelin hyödyllinen sisältö on siirretty harkintakorttiin, joka on nyt voimassa. Artikkeli jää kansioon lähteeksi, jotta kortin perusteet voi tarkistaa.
>
> *Artikkeli on kuvitteellinen.*

# KB-0142: virhekoodi E12

## Alkuperäinen artikkeli (2023)

> **Laite näyttää virhekoodin E12**
>
> Virhekoodi E12 tarkoittaa, että anturin lämpötila on yli 60 astetta. Anturi on todennäköisesti vaurioitunut. Pyydä asiakasta lähettämään laite huoltoon. Huollon hinta on 350 €. Jos asiakkaalla on huoltosopimus, huolto on maksuton.
>
> Päivitetty 12.5.2023

## Tarkistusmuistio

**Tarkistanut:** tukiinsinööri 28.2.2027. **Hyväksynyt:** tuotetukipäällikkö 1.3.2027.

| Kohta artikkelissa | Havainto | Mitä tehtiin |
|---|---|---|
| Raja-arvo 60 astetta | Vanhentunut. Raja-arvo muuttui laiteohjelmistossa 4.2. Käyttöohje 2026-09 on oikea lähde. | Raja-arvoa ei viety mihinkään. Harkintakortti viittaa käyttöohjeeseen. |
| "Anturi on todennäköisesti vaurioitunut" | Väärä oletus. Tukiinsinöörien mukaan yleisin syy on näytteenottolinjan lämmitys. | Kirjattu harkintakortin kohtaan Älä oleta. |
| "Lähetä laite huoltoon" | Liian aikainen neuvo. Asiakas voi tarkistaa lämmityksen itse. | Harkintakortissa ensin tarkistus, sitten siirto ihmiselle. |
| Huollon hinta | Euromäärä vanhentunut, eikä korjauksen hintaa saa luvata ennen tarkastusta. | Ei viety. Lupauksista: korjauksen hintaa ei luvata. |
| Huoltosopimus | Ehdot ovat muuttuneet. Asia on avoin. | Kirjattu tiedostoon [open-decisions.md](../../03-functions/customer-support/open-decisions.md). |
