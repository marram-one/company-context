---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Playbook                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Tuotetuen pelikirja"                  # nimi, jolla ihmiset tiedoston tuntevat
description: "Miten tuotetuki käsittelee asiakkaan kysymyksen, vianetsinnän ja reklamaation; lue ennen kuin vastaat asiakkaan tukipyyntöön."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [tuotetuki, reklamaatio, vianetsintä]   # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-12                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/tuki/tukiohje-2026.docx
    title: Tuotetuen työohje 2026
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tuotetukipaallikko"
  at: "2027-01-10T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:tuotetukipaallikko"
    at: "2027-01-12T12:00:00+02:00"
x-company-id: FN-CS-01                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotetukipäällikkö                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.1"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-12                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [customer-support]                # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Pelikirja kertoo, missä järjestyksessä tuotetuki tekee työnsä. Agentti seuraa samaa kulkua kuin kokenut tukiinsinööri.
>
> **Mistä kootaan.** Tuen nykyinen työohje, tikettijärjestelmän kategoriat, reklamaatio-ohje ja kokeneimman tukiinsinöörin tapa tehdä työ. Viimeinen on tärkein, koska se on harvoin kirjoitettu mihinkään.
>
> **Ketä kuullaan.** Tuotetukipäällikkö ja kaksi kokenutta tukiinsinööriä. Pyydä heitä käymään läpi kolme viime viikon tikettiä ääneen ja kirjaa, mitä he tekivät missäkin järjestyksessä.
>
> **Mikä menee yleensä pieleen.** Pelikirjaan kopioidaan yrityksen tason säännöt. Viittaa niihin. Toinen virhe on kirjoittaa kulku, jota kukaan ei oikeasti noudata.
>
> **Valmis, kun.** Jokainen päätyyppi (kysymys, vianetsintä, reklamaatio) on kirjoitettu askelina, ja jokainen askel viittaa tiedostoon, josta tieto tulee.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Tuotetuen pelikirja

## Periaate

> **Ohje.** Yksi virke: missä järjestyksessä asiat tärkeysjärjestyksessä tehdään.

Ensin turvallisuus, sitten asiakkaan mittaus, sitten seuraava askel.

## Kysymys

> **Ohje.** Askeleet, joilla tavallinen kysymys käsitellään. Jokainen askel viittaa tiedostoon, josta tieto tulee.

1. Tarkista tiedostosta [escalation.md](../../01-company/escalation.md) kohta Heti, ennen mitään muuta.
2. Selvitä laitemalli, sarjanumero ja laiteohjelmistoversio. Mallit 200 ja 200-S neuvotaan eri ohjeilla.
3. Etsi [lähdekartasta](source-map.md) käyttöohje, joka koskee juuri tätä mallia ja versiota.

*Jatka tästä: vastauksen muotoilu, vasteajan kertominen, kirjaus.*

## Vianetsintä

> **Ohje.** Miten vianetsintä etenee ja milloin käytetään harkintakortteja.

1. Hae [harkintakorteista](troubleshooting-judgement.md) oiretta vastaava kortti.
2. Kysy kortin Kysy ensin -kysymykset ennen kuin ehdotat ratkaisua.

*Jatka tästä.*

## Reklamaatio

> **Ohje.** Reklamaation askeleet. Muista laatuvaatimukset ja sävyn poikkeus.

1. Kirjaa asiakkaan kuvaus hänen omin sanoin. Reklamaatio kirjataan myös poikkeamaksi, katso [quality-requirements.md](../../01-company/quality-requirements.md).
2. Teitittele ja käytä muodollisempaa sävyä, katso [äänensävyn poikkeukset](../../01-company/tone-of-voice.md).
3. Älä arvioi, kenen vika on, äläkä lupaa hyvitystä.

*Jatka tästä: siirto tuotetukeen, mitä asiakkaalle kerrotaan.*

## Tarkennukset yrityksen tasoon

> **Ohje.** Toiminnon omat tarkennukset, jotka eivät kumoa yrityksen tasoa.

*Jatka tästä: esimerkiksi tuen omat vastausajat eri kanaviin, jos ne ovat tiukemmat kuin yrityksen lupaus.*

## Siirrä ihmiselle, kun

- Asiakas on ottanut yhteyttä samasta asiasta jo kahdesti.
- Laiteohjelmistoversio ei ole tiedossa, eikä asiakas osaa kertoa sitä.

*Jatka tästä.*
