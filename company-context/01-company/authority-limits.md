---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Valtuusrajat"                         # nimi, jolla ihmiset tiedoston tuntevat
description: "Kuka saa päättää hyvityksistä, alennuksista ja muista rahallisista myönnytyksistä ja kuinka paljon; agentti ei päätä niistä itse; lue, kun joku pyytää rahaa, alennusta tai poikkeusta."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [valtuudet, hyvitys, alennus, reklamaatio]  # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-01                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/talous/valtuusohje-2026.pdf
    title: Valtuusohje 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:talousjohtaja"
  at: "2026-12-15T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: CO-05                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Talousjohtaja                          # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.1"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Rahalliset päätökset ovat paikka, jossa agentin virhe tulee kalliiksi nopeasti. Tiedosto kertoo, kuka päättää mistäkin ja mitä agentti saa tehdä sillä välin.
>
> **Mistä kootaan.** Valtuusohje tai hyväksymismatriisi, hinnoitteluohjeet, reklamaatio-ohje ja jälleenmyyjäsopimukset. Usein rajat ovat olemassa vain ihmisten muistissa.
>
> **Ketä kuullaan.** Talousjohtaja, myyntijohtaja ja tuotetukipäällikkö. Kysy myös, mitä myönnytyksiä tehdään käytännössä ilman kirjattua lupaa.
>
> **Mikä menee yleensä pieleen.** Rajat kirjoitetaan tähän, mutta niitä ei aseteta järjestelmiin. Ohje ei estä mitään, jos agentilla on oikeus kirjata hyvitys laskutukseen. Kirjaa tähän myös, missä järjestelmässä raja on asetettu.
>
> **Valmis, kun.** Jokaisella rahallisella päätöksellä on päättäjä ja euroraja, agentin sarakkeessa lukee "ei saa" ja samat rajat on asetettu järjestelmiin.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Valtuusrajat

## Periaate

> **Ohje.** Mitä agentti saa tehdä rahallisissa asioissa. Useimmissa yrityksissä vastaus on: valmistella, ei päättää.

Agentti ei anna hyvitystä eikä alennusta. Se kokoaa tiedot, ja ihminen päättää.

## Kuka päättää

> **Ohje.** Taulukko, jossa rivit ovat päätöksiä ja sarakkeet päättäjiä. Rajat ovat kuvitteellisia esimerkkejä. Käytä yrityksesi omia rajoja.

| Päätös | Tuotetuki | Myyjä | Myyntijohtaja | Agentti |
|---|---|---|---|---|
| Hyvitys reklamaatiosta | enintään 500 € | – | yli 500 € | ei saa |
| Alennus tarjouksesta | – | enintään 10 % | yli 10 % | ei saa |

*Jatka tästä: maksuton kalibrointi, varalaite korjauksen ajaksi, maksuaikojen poikkeukset, jälleenmyyjien hinnat.*

## Mitä agentti tekee, kun rahaa pyydetään

> **Ohje.** Askeleet, joilla agentti valmistelee päätöksen ihmiselle. Kerro, mitä tietoja ihminen tarvitsee päätökseen.

1. Kirjaa, mitä pyydetään ja millä perusteella, asiakkaan omin sanoin.
2. Kerro asiakkaalle, että pyyntö on viety eteenpäin, kuka siitä päättää ja milloin hän kuulee päätöksestä.

*Jatka tästä: mitkä tiedot liitetään (tilaus, laite, aiemmat reklamaatiot), mihin järjestelmään asia kirjataan.*

## Missä rajat on asetettu järjestelmiin

> **Ohje.** Ohje ei riitä, jos järjestelmä sallii enemmän. Kirjaa jokaisen järjestelmän kohdalla, mitä agentti siellä voi tehdä.

| Järjestelmä | Agentin oikeus |
|---|---|
| Laskutus | Lukuoikeus. Ei oikeutta kirjata hyvitystä. |

*Jatka tästä: tikettijärjestelmä, CRM, verkkokauppa.*

## Ristiriidat ja avoimet kohdat

> **Ohje.** Mitä ei ole vielä päätetty. Agentti siirtää nämä aina ihmiselle.

- Jälleenmyyjäsopimuksissa on eri alennusrajat kuin tässä tiedostossa. Päätetään, viitataanko sopimuksiin vai kootaanko rajat tähän. Päättäjä: talousjohtaja.
