---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Vientivalvonta"                       # nimi, jolla ihmiset tiedoston tuntevat
description: "Mitä teknisiä tietoja saa luovuttaa kenelle tahansa ja mitkä vaativat vientipäällikön tarkistuksen; lue ennen kuin luovutat teknisiä tietoja asiakkaalle, jälleenmyyjälle tai alihankkijalle."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [vienti, tekniset tiedot, jälleenmyyjät]  # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-01                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/vienti/vientivalvontaohje-2026.pdf
    title: Vientivalvontaohje 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:vientipaallikko"
  at: "2026-12-12T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: CO-09                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Vientipäällikkö                        # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: restricted                   # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Osaa laitteista ja teknisistä tiedoista koskevat vientirajoitukset. Agentti ei tunnista niitä, ellei sille kerrota, ja se voi luovuttaa piirikaavion jälleenmyyjälle yhtä helposti kuin esitteen.
>
> **Mistä kootaan.** Vientivalvontaohje, tuotteiden luokittelu, jälleenmyyjäsopimukset ja pakoteluettelot. Tiedosto on rajattu (restricted), koska siinä voi olla tietoja, joita ei kerrota ulos.
>
> **Ketä kuullaan.** Vientipäällikkö, tuotekehitys ja tarvittaessa juristi.
>
> **Mikä menee yleensä pieleen.** Kirjataan vain rajoitetut tuotteet, mutta ei rajoitettuja tietoja. Rajoitus koskee usein tiettyjä teknisiä tietoja myös tuotteissa, joita saa myydä vapaasti.
>
> **Valmis, kun.** Jokainen tietoryhmä on luokiteltu (vapaa tai tarkistettava) ja agentin toiminta on kuvattu, kun tarkistettavaa tietoa pyydetään.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Vientivalvonta

## Periaate

> **Ohje.** Mitä saa kertoa ja mikä vaatii tarkistuksen.

Yleiset tuotetiedot saa kertoa kenelle tahansa. Yksityiskohtaiset tekniset tiedot luovutetaan vasta, kun vientipäällikkö on tarkistanut vastaanottajan.

## Saa kertoa kenelle tahansa

- Esitteessä ja verkkosivulla julkaistut tekniset tiedot.

*Jatka tästä: käyttöohjeen asiakkaalle tarkoitetut osat, julkiset sertifikaatit.*

## Vaatii tarkistuksen ennen luovuttamista

> **Ohje.** Tietoryhmät ja maat, joita rajoitus koskee. Hakasulkeissa olevat kohdat ovat paikkamerkkejä, jotka täytetään vientivalvontaohjeesta.

- Piirikaaviot, laiteohjelmiston lähdekoodi ja sisäiset kalibrointiparametrit.
- Mikä tahansa tekninen tieto, jota pyydetään maahan, joka on listalla [maaluettelo vientivalvontaohjeessa].

*Jatka tästä: [rajoitettujen mallien] suorituskykytiedot.*

## Mitä agentti tekee

- Kertoo pyytäjälle, että asia käsitellään ja vientipäällikkö ottaa yhteyttä.
- Ei kerro, miksi tarkistus tehdään.

## Ristiriidat ja avoimet kohdat

- Jälleenmyyjäportaalin avustaja näyttää kalibrointiohjeen kokonaan, myös sisäiset parametrit. Rajaus pitää tehdä portaalin oikeuksiin. Päättäjä: vientipäällikkö.
