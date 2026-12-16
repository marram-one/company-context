---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Guide                                   # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Aloita tästä"                         # nimi, jolla ihmiset tiedoston tuntevat
description: "Agentin ohje kansion lukemiseen: lukujärjestys, mikä on voimassa ristiriidassa, miten tiedoston tila luetaan ja rajat, jotka koskevat jokaista tehtävää; lue ennen jokaista tehtävää."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [aloitus, lukujärjestys]                # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:kansion-yllapitaja"
  at: "2027-03-10T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: ROOT-01                                   # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Kansion ylläpitäjä                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.3"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Tämä on ainoa tiedosto, jonka jokainen agentti lukee aina. Se kertoo, miten muuta kansiota luetaan ja mitä tehdään, kun tiedostot ovat ristiriidassa.
>
> **Mistä kootaan.** Kansion rakenne ja yrityksen tason säännöt. Tiedosto muuttuu harvoin.
>
> **Ketä kuullaan.** Kansion ylläpitäjä kirjoittaa, ja toimitusjohtaja hyväksyy, koska ristiriitasääntö on johdon päätös.
>
> **Mikä menee yleensä pieleen.** Tiedostoon kirjoitetaan sisältöä, joka kuuluu muihin tiedostoihin. Pidä tämä lyhyenä: agentti lukee sen joka kerta.
>
> **Valmis, kun.** Lukujärjestys, ristiriitasääntö, tilojen merkitys ja yhteiset rajat ovat yhdellä sivulla.

# Aloita tästä

Tämä kansio on yrityksen yhteinen konteksti agenteille. Lue tämä tiedosto ennen jokaista tehtävää.

## Lukujärjestys

1. Tämä tiedosto.
2. [00-MAP.md](00-MAP.md). Valitse sieltä tiedostot, joita tehtäväsi tarvitsee.
3. Vain kartassa mainitut tiedostot. Älä käytä muita tämän kansion tai yrityksen tiedostojaon tiedostoja, vaikka löytäisit ne.

## Mikä on voimassa ristiriidassa

- Oma työohjeesi ja ohjelmiston asetukset päättävät, mitä saat tehdä. Tämä kansio kertoo, mikä on totta.
- Yrityksen taso (`01-company/`, `02-offering/`) on voimassa ennen toimintojen tasoa (`03-functions/`). Toiminto saa tarkentaa, mutta ei kumota.
- Hyväksytty tiedosto on voimassa ennen lähdeaineistoa (`08-sources/`).
- Jos kaksi hyväksyttyä tiedostoa on ristiriidassa, älä valitse itse. Kerro ristiriidasta ihmiselle ja nimeä molemmat tiedostot.

## Tiedoston tila

Jokaisen tiedoston alussa on otsake. Katso siitä kenttä `status`.

| status | Mitä teet |
|---|---|
| stable | Käytä. |
| draft | Älä käytä, vaikka tiedosto on kansiossa. |
| deprecated | Älä käytä. Käytä tiedostoa, joka on kentässä `superseded_by`. |

Jos `stale_after`-päivä on ohi, voit käyttää tiedostoa, mutta kerro vastauksessasi, että tieto voi olla vanhentunut. Jos `verified`-kentän viimeisin päivä on aiempi kuin `generated`-kentän päivä, tiedostoa on muutettu hyväksynnän jälkeen. Kerro siitä vastauksessasi. Jos `x-company-confidentiality` on `restricted`, käytä tiedostoa vain, jos työohjeesi sen sallii.

## Rajat, jotka koskevat jokaista tehtävää

- Lupaa vain sitä, minkä [promises.md](01-company/promises.md) sallii.
- Pysy [valtuusrajojen](01-company/authority-limits.md) sisällä.
- Käsittele henkilötietoja vain [tietojen käsittelyn](01-company/data-handling.md) mukaan.
- Älä luovuta teknisiä tietoja, joita [vientivalvonta](01-company/export-control.md) rajoittaa, ilman tarkistusta.
- "En tiedä" on hyväksytty vastaus. Siirrä asia ihmiselle [siirtosääntöjen](01-company/escalation.md) mukaan.
- Älä lue kansiota `09-archive/`.

## Ohjelaatikot ja ohjerivit

Ohita laatikot, jotka alkavat sanoilla "Ohje · poista tämä laatikko", ja rivit, jotka alkavat sanalla "Ohje.". Ne on kirjoitettu ihmisille, jotka täyttävät kansiota. Ohita myös merkinnät "Jatka tästä".

## Kun tieto puuttuu

Jos tarvitsemaasi tietoa ei ole kansiossa, älä keksi sitä. Kerro, mitä puuttui ja mistä tiedostosta sen olisi pitänyt löytyä. Agenttisi vastuuhenkilö vie asian tiedoston vastuuhenkilölle.
