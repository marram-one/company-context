---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Register                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Agenttirekisteri"                     # nimi, jolla ihmiset tiedoston tuntevat
description: "Kaikki yrityksen agentit: tehtävä, käyttötilanne, rakentaja, vastuuhenkilö, työohjeen sijainti, mitä kukin lukee kansiosta ja kenellä on kopio; lue, kun tiedosto muuttuu ja pitää tietää, kenen käytös muuttuu."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [agentit, rekisteri, kopiot]            # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-04-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:kansion-yllapitaja"
  at: "2027-03-15T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:kansion-yllapitaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: ROOT-03                                   # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Kansion ylläpitäjä                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.5"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Kun tiedosto muuttuu, rekisteristä näkee, minkä agenttien käytös muuttuu ja kenen kopio pitää päivittää. Ilman rekisteriä kukaan ei tiedä, kuinka monta agenttia yrityksessä on.
>
> **Mistä kootaan.** Ohjelmistojen hallintapaneelit (mitkä tekoälyominaisuudet on kytketty päälle), toimittajasopimukset, osastojen hankinnat ja työntekijöiden itse rakentamat agentit. Kysy jokaiselta toiminnolta erikseen.
>
> **Ketä kuullaan.** Jokainen toiminnon vetäjä, IT ja hankinta. Kysy myös työntekijöiltä, koska itse rakennetut agentit eivät näy missään järjestelmässä.
>
> **Mikä menee yleensä pieleen.** Rekisteriin kirjataan vain viralliset hankinnat. Ohjelmistojen sisäiset agentit ja itse rakennetut puuttuvat, vaikka juuri ne lukevat vanhoja kopioita.
>
> **Valmis, kun.** Jokaisella agentilla on vastuuhenkilö ja tieto siitä, lukeeko se kansiota vai kopiota, ja jokainen kopio on kopiotaulukossa.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Agenttirekisteri

Kaikki tekoälyt, jotka tekevät yrityksessä työtä: ohjelmistojen sisäiset, toimittajien rakentamat, osastojen hankkimat ja itse rakennetut.

**Käyttötilanne:** suora (viestii yrityksen ulkopuolelle, esimerkiksi asiakkaalle, jälleenmyyjälle, alihankkijalle tai työnhakijalle), välillinen (tekee luonnoksen ihmiselle, joka vie sen eteenpäin omissa nimissään), sisäinen (palvelee omia työntekijöitä) tai agenttien välinen (palvelee toista agenttia tai järjestelmää, eikä sen tuotosta lue ihminen). Jos agentti toimii useammassa tilanteessa, kirjaa kaikki.

## Agentit

> **Ohje.** Yksi rivi agenttia kohden. Anna jokaiselle tunniste (AG-001) ja pidä se, vaikka agentti nimettäisiin uudelleen tai poistettaisiin. Tila on käytössä, kokeilussa, tulossa tai poistettu. Kirjaa vastuuhenkilö roolina. Merkitse puutteet näkyviin: agentti ilman vastuuhenkilöä tai agentti, joka lukee kopiota, jota kukaan ei päivitä.

| ID | Agentti | Tila | Tehtävä | Käyttötilanne | Rakentaja | Vastuuhenkilö | Työohje on | Lukee | Kansio vai kopio |
|---|---|---|---|---|---|---|---|---|---|
| AG-001 | Tarjousagentti | käytössä | Tekee tarjousluonnokset | Välillinen, myyjän kautta | Ohjelmistotalo | Myyntijohtaja | Skilli ohjelmistotalon ympäristössä | promises, tone-of-voice, products-and-services, prices-and-terms, sales/ | Kansiosta |
| AG-002 | Tuotetuen chat | käytössä | Vastaa asiakkaiden kysymyksiin | Suora, asiakkaat | Tikettijärjestelmän toimittaja | Tuotetukipäällikkö | Tikettijärjestelmän asetuskenttä | glossary, tone-of-voice, promises, products-and-services, escalation, data-handling, customer-support/ | Kopio, päivitetään samana päivänä kuin lähde |
| AG-003 | Vianetsintäagentti | käytössä | Ehdottaa vian syitä laitteiden lokeista | Sisäinen | Tukiinsinööri itse | Tukiinsinööri | Projektin ohje tekoälyavustajassa | glossary, customer-support/, 08-sources | Kansiosta |
| AG-004 | Hankinnan agentti | kokeilussa | Pyytää tarjouksia alihankkijoilta | Suora, alihankkijat | Hankintajärjestelmän toimittaja | Hankintapäällikkö | Hankintajärjestelmä | authority-limits, quality-requirements, procurement/ | Ei vielä kytketty, pelikirja on luonnos |
| AG-005 | Raporttiavustaja | käytössä | Tiivistää huoltoraportit | Välillinen, teknikon kautta | Huoltojärjestelmän toimittaja (päivitys) | PUUTTUU | Huoltojärjestelmän oma tekoälyominaisuus | Ei mitään | Ei kytketty. Löytyi kartoituksessa. |
| AG-006 | Tarjouksen tarkistaja | käytössä | Tarkistaa tarjousagentin luonnoksen ennen myyjää | Agenttien välinen, tarjousagentin jälkeen | Ohjelmistotalo | Myyntijohtaja | Skilli ohjelmistotalon ympäristössä | promises, authority-limits, glossary | Kansiosta |

*Jatka tästä: jälleenmyyjäportaalin avustaja, käyntien uudelleenjärjestely, HR:n kysymysbotti, markkinoinnin tekstiagentti.*

## Kopiot

> **Ohje.** Agentit, jotka eivät lue kansiota suoraan vaan kopiota, esimerkiksi toimittajan asetuskenttään liitettyä tekstiä. Jokainen kopio vanhenee, kun lähde muuttuu.

| Agentti | Kopioitu tiedosto | Kopion versio | Lähteen versio | Päivitetty |
|---|---|---|---|---|
| Tuotetuen chat | tone-of-voice.md | 2.1 | 2.1 | 2027-01-12 |
| Tuotetuen chat | promises.md | 1.4 | 2.0 | 2026-11-02 |

Tuotetuen chatin lupauskopio on vanhentunut: siinä pilvipalvelu sisältyy yhä laitteen hintaan. Kopio päivitetään heti.

*Jatka tästä.*

## Miten muutos tehdään

1. Vastuuhenkilö muuttaa tiedostoa. Gitissä muutos tehdään ehdotuksena (pull request), SharePointissa ja Googlessa suoraan tiedostoon.
2. Vastuuhenkilö nostaa otsakkeen versiota, päivittää `generated`-kentän ja hyväksyy muutoksen `verified`-kenttään.
3. Kansion ylläpitäjä kirjaa muutoksen [log.md](log.md)-tiedostoon ja päivittää [kartan](00-MAP.md), jos tiedosto on uusi, poistettu tai sen tila muuttui.
4. Ylläpitäjä katsoo tästä rekisteristä, mitkä agentit lukevat tiedostoa, ja päivittää kopiot samana päivänä.
5. Jokaiselta näistä agenteista kysytään kysymys, jota muutos koskee. Jos vastaus on vanha, kytkentä ei toimi.
