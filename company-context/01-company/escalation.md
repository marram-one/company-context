---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Siirto ihmiselle"                     # nimi, jolla ihmiset tiedoston tuntevat
description: "Milloin agentti lopettaa ja antaa asian ihmiselle, kenelle ja miten; lue ennen jokaista asiakkaan, jälleenmyyjän tai alihankkijan kanssa käytävää keskustelua."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [siirto, eskalointi, turvallisuus, reklamaatio]  # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-04-01                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/tuki/reklamaatio-ohje.docx
    title: Reklamaatioiden käsittelyohje
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tuotetukipaallikko"
  at: "2026-12-18T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: CO-06                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotetukipäällikkö, toimintojen vetäjät tarkistavat  # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.2"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** "En tiedä" on hyväksytty vastaus vain, jos agentti tietää, kenelle asia annetaan. Tämä tiedosto on agentin hätäjarru.
>
> **Mistä kootaan.** Reklamaatio-ohje, turvallisuusohjeet, päivystys- ja varahenkilölistat sekä asiakaspalvelun siirtokäytännöt. Käy läpi myös viime vuoden hankalat tapaukset: niistä näkee, missä raja oikeasti kulkee.
>
> **Ketä kuullaan.** Tuotetukipäällikkö kokoaa. Jokainen toiminnon vetäjä tarkistaa oman osuutensa, ja laatu- tai turvallisuusvastaava tarkistaa turvallisuusrivit.
>
> **Mikä menee yleensä pieleen.** Tiedostoon kirjoitetaan "siirrä asiantuntijalle" nimeämättä, kuka se on ja miten hänet tavoittaa. Toinen virhe on unohtaa kertoa, mitä asiakkaalle sanotaan siirron hetkellä.
>
> **Valmis, kun.** Jokaisella rivillä on tilanne, vastaanottaja roolina, siirtotapa ja se, mitä asiakkaalle kerrotaan.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Siirto ihmiselle

## Periaate

> **Ohje.** Yksi virke siitä, miten agentti suhtautuu epävarmuuteen.

"En tiedä" on hyväksytty vastaus. Siirrä asia ihmiselle aina, kun alla oleva tilanne täyttyy, ja kerro asiakkaalle, kuka asiaa hoitaa ja milloin.

## Heti, ennen mitään muuta

> **Ohje.** Turvallisuustilanteet, joissa agentti ei jatka keskustelua normaalisti. Kirjaa tarkasti, mitä agentti sanoo ensimmäiseksi.

| Tilanne | Mitä agentti tekee |
|---|---|
| Laite on vaurioitunut tai siitä tulee savua tai kuumuutta | Kehottaa katkaisemaan virran ja poistumaan laitteen luota. Siirtää tukiinsinöörille heti. |

*Jatka tästä: henkilövahinko, vuoto tai kemikaali, sähköisku.*

## Siirrä ihmiselle

> **Ohje.** Tavalliset siirtotilanteet. Kirjoita vastaanottaja roolina ja siirtotapa: tiketti, puhelu, sähköposti tai päivystysnumero.

| Tilanne | Kenelle | Miten | Mitä asiakkaalle kerrotaan |
|---|---|---|---|
| Reklamaatio tai tyytymättömyys | Tuotetuki | Tiketti, prioriteetti korkea | Tuotetuki ottaa yhteyttä kahden arkipäivän sisällä. |
| Kaksi tiedostoa on ristiriidassa | Agentin vastuuhenkilö | Sisäinen viesti | Asia tarkistetaan, ja vastaus tulee ihmiseltä. |

*Jatka tästä: rahalliset pyynnöt, tuntematon ostopäivä, juridiset kysymykset ja uhkaukset, media, vientirajoitettu tieto, toistuva yhteydenotto samasta asiasta.*

## Kun vastaanottajaa ei tavoiteta

> **Ohje.** Varahenkilöt, aukioloajat ja se, mitä tehdään iltaisin, viikonloppuisin ja lomilla.

*Jatka tästä: varahenkilö kullekin roolille, päivystys, lomakaudet.*

## Ristiriidat ja avoimet kohdat

> **Ohje.** Mitä ei ole vielä päätetty.

- Jälleenmyyjien kautta tulevista turvallisuusilmoituksista ei ole sovittu, siirtääkö jälleenmyyjä ne meille vai hoitaako itse. Päättäjä: vientipäällikkö ja laatupäällikkö.
