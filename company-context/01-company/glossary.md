---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Reference                               # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Sanasto"                              # nimi, jolla ihmiset tiedoston tuntevat
description: "Yrityksen sanojen merkitykset, tuote- ja palvelunimet ja sanat, joita ei käytetä; lue, kun kirjoitat tuotteista tai palveluista tai kun asiakas käyttää sanaa, jota et tunne."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [sanasto, tuotenimet, termit]           # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-09-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/markkinointi/brandiohje-2025.pdf
    title: Brändiohje 2025
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:markkinointijohtaja"
  at: "2027-03-12T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: CO-01                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Markkinointijohtaja                    # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.3"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Asiakas ei saa kuulla kahdesta kanavasta kahta eri nimeä samalle asialle. Sanasto on myös agentin tulkki: se kertoo, mitä asiakkaan arkikielinen sana tarkoittaa yrityksen kielellä.
>
> **Mistä kootaan.** Brändiohje, tuotekuvaukset, hinnasto, käyttöohjeiden sanastot ja asiakkaiden viestit. Asiakkaiden omat sanat löytyvät tiketeistä ja sähköposteista.
>
> **Ketä kuullaan.** Markkinointi, tuotepäällikkö ja asiakaspalvelu. Asiakaspalvelu tietää, millä sanoilla asiakkaat oikeasti kysyvät.
>
> **Mikä menee yleensä pieleen.** Sanastoon kirjataan vain viralliset nimet. Agentti tarvitsee myös sanat, joilla asiakkaat puhuvat, ja tiedon siitä, mikä virallinen sana niitä vastaa. Toinen virhe on, että sama sana tarkoittaa eri asiaa eri osastoilla, eikä sitä kirjata.
>
> **Valmis, kun.** Jokaisella tuote- ja palvelunimellä on rivi, asiakkaiden yleisimmät arkisanat on kirjattu ja Älä käytä -sarake on täytetty.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Sanasto

## Periaate

> **Ohje.** Miten sanastoa käytetään.

Käytämme samoja sanoja joka paikassa. Jos asiakas käyttää eri sanaa, vastaamme meidän sanallamme.

## Sanat

> **Ohje.** Yksi rivi sanaa kohden. Tavoite on 40–60 sanaa: tuote- ja palvelunimet, sopimustermit, sisäiset lyhenteet, joita asiakkaille ei käytetä, ja sanat, jotka tarkoittavat eri osastoilla eri asiaa.

| Sana | Tarkoittaa | Asiakas voi sanoa | Älä käytä |
|---|---|---|---|
| Mittalaite | Yrityksen valmistama laite. Mallinimet ovat tiedostossa [products-and-services.md](../02-offering/products-and-services.md). | mittari, laite, sensori | anturi (anturi on laitteen osa) |
| Kalibrointi | Laitteen mittaustarkkuuden tarkistus ja säätö sertifikaatteineen. | huolto, tarkistus | huolto (huolto on eri palvelu) |
| Pilvipalvelu | Mittausdatan tallennus, raportit ja hälytykset verkossa. 1.4.2027 alkaen erillinen vuositilaus. | pilvi, portaali, sovellus | pilvi, portaali |

*Jatka tästä: analyysiohjelmisto, laiteohjelmisto, jälleenmyyjä, vasteaika, sarjanumero, sertifikaatti, reklamaatio, mallien nimet ja niiden vanhat nimet.*

## Sanat, jotka tarkoittavat eri osastoilla eri asiaa

> **Ohje.** Kirjaa, kumpi merkitys on yrityksen virallinen ja mitä agentti tekee, jos se ei tiedä, kumpaa asiakas tarkoittaa.

- **Toimitusaika.** Myynnissä aika tilauksesta toimitukseen, tuessa joskus aika korjauksen alusta palautukseen. Virallinen merkitys on myynnin. Tuessa käytetään sanaa läpimenoaika.

*Jatka tästä.*

## Ristiriidat ja avoimet kohdat

- Malli 200:n vanha nimi näkyy yhä vanhoissa käyttöohjeissa. Päätetään, mainitaanko vanha nimi sanastossa. Päättäjä: tuotepäällikkö.
