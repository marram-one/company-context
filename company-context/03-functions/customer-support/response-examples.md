---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Example                                 # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Vastausesimerkit"                     # nimi, jolla ihmiset tiedoston tuntevat
description: "Esimerkkivastauksia tuotetuen tavallisimpiin tilannetyyppeihin ja perustelu sille, miksi vastaus on hyvä; lue, kun kirjoitat asiakkaalle ja tilanne on jokin näistä tyypeistä."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [vastaukset, esimerkit, tuotetuki]      # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-12                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tuotetukipaallikko"
  at: "2027-03-01T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:markkinointijohtaja"
    at: "2027-03-05T12:00:00+02:00"
x-company-id: FN-CS-03                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotetukipäällikkö                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-05                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [customer-support]                # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti oppii esimerkeistä paremmin kuin säännöistä. Tilannetyypit kattavat sen, mikä tukityössä on vaikeaa: puuttuva tieto, kaksi mahdollista syytä, raja ja raha.
>
> **Mistä kootaan.** Tuen parhaat vastaukset viimeiseltä vuodelta ja vastaukset, joista tuli valitus. Poista asiakkaan tunnistetiedot.
>
> **Ketä kuullaan.** Tuotetuki ja markkinointi. Markkinointi tarkistaa sävyn, tuki sisällön.
>
> **Mikä menee yleensä pieleen.** Esimerkit kirjoitetaan tyhjästä ihanteellisiksi. Ota ne oikeista tiketeistä ja muokkaa. Toinen virhe on unohtaa perustelu: ilman sitä agentti kopioi sanamuodon eikä tapaa.
>
> **Valmis, kun.** Jokaisella tilannetyypillä on vähintään yksi oikeasta tiketistä muokattu esimerkki ja perustelu.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Vastausesimerkit

## Esimerkin muoto

> **Ohje.** Jokaisessa esimerkissä on tilanne, asiakkaan viesti, vastaus ja perustelu. Poista asiakkaan nimi ja tunnistetiedot.

## Tarkennus: tieto puuttuu

**Tilanne.** Asiakas kertoo vian, mutta mallia tai laiteohjelmistoversiota ei tiedetä.

**Asiakas:** "Laite näyttää virhettä eikä mittaa."

**Vastaus:**
> Selvitetään vika. Kerro vielä laitteen malli ja laiteohjelmistoversio. Ne näkyvät laitteen näytöllä kohdassa Asetukset → Tietoja. Neuvo riippuu mallista, joten en halua arvata. Jos laite ei mittaa ollenkaan, tukiinsinööri vastaa sinulle vielä tänään.

**Miksi tämä on hyvä.** Yksi kysymys kerrallaan, kerrotaan mistä tieto löytyy ja miksi sitä tarvitaan, ja vasteaika on lupausten mukainen.

## Kaksi mahdollista syytä

> **Ohje.** Asiakkaan oire sopii kahteen syyhyn. Vastaus kertoo molemmat ja sen, miten ne erotetaan.

*Jatka tästä.*

## Raja: emme voi tehdä tätä

> **Ohje.** Asiakas pyytää jotain, mitä emme tee. Vastaus kertoo rajan ja seuraavan vaihtoehdon.

*Jatka tästä.*

## Kustannus

> **Ohje.** Asiakas kysyy, mitä korjaus maksaa tai kuuluuko se takuuseen. Vastaus kertoo, kuka päättää ja milloin.

*Jatka tästä.*

## Turvallisuushuoli

> **Ohje.** Asiakas kertoo jotain, mikä voi olla vaarallista. Vastaus alkaa turvallisuudesta.

*Jatka tästä.*

## Vihainen asiakas

> **Ohje.** Asiakas on vihainen. Vastaus myöntää kokemuksen yhdellä virkkeellä ja siirtyy ratkaisuun.

*Jatka tästä.*
