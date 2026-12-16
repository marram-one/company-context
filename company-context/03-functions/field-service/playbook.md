---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Playbook                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Kalibroinnin ja huollon pelikirja"    # nimi, jolla ihmiset tiedoston tuntevat
description: "Miten kalibrointi- ja huoltokäynti siirretään ja miten raportti kirjoitetaan asiakkaalle; lue, kun käsittelet käyntiä tai kirjoitat raporttia."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [huolto, kalibrointi, raportti]         # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-07-01                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/laatu/laatukasikirja-v6.pdf
    title: Laatukäsikirja v6
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:huoltopaallikko"
  at: "2026-12-15T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:huoltopaallikko"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: FN-FS-01                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Huoltopäällikkö                        # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [field-service]                   # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Huollossa agentti siirtää käyntejä ja kirjoittaa raportteja. Molemmissa on riski: siirrossa paljastuu helposti työntekijän poissaolon syy, ja raportissa mittaustuloksia voidaan tulkita.
>
> **Mistä kootaan.** Huollon työohjeet, raporttipohja, hyvät raportit ja asiakkaiden palautteet raporteista.
>
> **Ketä kuullaan.** Huoltopäällikkö ja kaksi teknikkoa.
>
> **Mikä menee yleensä pieleen.** Raportin malli kopioidaan, mutta ei kerrota, mitä asiakkaan pitää ymmärtää raportista.
>
> **Valmis, kun.** Siirto ja raportti on kuvattu askelina, ja rajat on kirjattu.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Kalibroinnin ja huollon pelikirja

## Periaate

Asiakas saa kalibroinnista sertifikaatin ja raportin, josta hän ymmärtää, mitä tehtiin ja milloin seuraava kalibrointi on.

## Kun käynti siirtyy

> **Ohje.** Mitä asiakkaalle kerrotaan ja mitä ei.

- Kerro asiakkaalle uusi aika ja kuka käynnin tekee.
- Älä kerro, miksi alkuperäinen teknikko ei pääse. Poissaolon syytä ei kerrota, katso [data-handling.md](../../01-company/data-handling.md).

## Raportti asiakkaalle

> **Ohje.** Raportin osat järjestyksessä.

1. Mitä tehtiin ja mitä osia vaihdettiin.
2. Mittaustulokset ennen kalibrointia ja sen jälkeen, sellaisinaan.
3. Seuraava kalibrointi.

*Jatka tästä: myöhemmin korjattavat asiat ja mitä ne tarkoittavat asiakkaalle.*

## Siirrä ihmiselle, kun

- Mittaustulos on toleranssin ulkopuolella kalibroinnin jälkeenkin.

*Jatka tästä.*
