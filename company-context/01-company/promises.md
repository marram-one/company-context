---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Lupaukset"                            # nimi, jolla ihmiset tiedoston tuntevat
description: "Mitä agentti saa luvata asiakkaalle, jälleenmyyjälle tai alihankkijalle ja mitä ei; lue ennen kuin kerrot aikataulun, hinnan tai sen, mitä tuotteeseen kuuluu."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [lupaukset, vasteaika, pilvipalvelu]    # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-15                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/myynti/myyntiehdot-2027.pdf
    title: Myynti- ja toimitusehdot 2027
  - resource: /02-offering/products-and-services.md
    title: Tuotteet ja palvelut
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:toimitusjohtaja"
  at: "2027-03-10T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2027-03-15T12:00:00+02:00"
x-company-id: CO-04                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Toimitusjohtaja                        # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "2.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-15                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Agentti puhuu yrityksen nimissä, ja yritys vastaa siitä, mitä agentti lupaa. Tämä tiedosto on yleensä ensimmäinen, joka tehdään, koska väärä lupaus näkyy suoraan asiakkaalle ja maksaa rahaa.
>
> **Mistä kootaan.** Myynti- ja toimitusehdot, palvelutasot (SLA), takuuehdot, verkkosivujen ja esitteiden lupaukset sekä asiakaspalvelun vakiovastaukset. Vertaa niitä keskenään: ne ovat harvoin samassa linjassa.
>
> **Ketä kuullaan.** Myynti, tuotetuki ja tuotanto. Kysy erikseen, mitä on luvattu käytännössä, vaikka sitä ei lue missään.
>
> **Mikä menee yleensä pieleen.** Kirjataan vain viralliset ehdot. Käytännössä myyjät ja tuki lupaavat muutakin, ja agentti tekee samoin, jos sille ei kerrota rajaa. Toinen yleinen virhe on unohtaa voimaantulopäivät, kun lupaus muuttuu.
>
> **Valmis, kun.** Jokaisella lupauksella on täsmällinen sisältö, voimaantulopäivä ja raja, ja ei saa luvata -lista on vähintään yhtä pitkä kuin saa luvata -lista.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Lupaukset

## Periaate

> **Ohje.** Yksi tai kaksi virkettä siitä, miten lupauksiin suhtaudutaan. Agentti palaa tähän, kun kysytty asia ei ole kummassakaan listassa.

Lupaamme vain sen, mikä on tässä tiedostossa. Kaikesta muusta päättää ihminen.

## Saa luvata

> **Ohje.** Jokainen lupaus omalle rivilleen: mitä luvataan, täsmällinen sisältö ja mistä lähtien. Kirjoita mitattava lupaus, kuten "kahden arkipäivän sisällä". Pelkkä "nopeasti" ei riitä.

| Asia | Lupaus | Voimassa |
|---|---|---|
| Tuotetuen vastaus, laite ei mittaa | Tukiinsinööri vastaa saman arkipäivän aikana. | 2026-01-01 alkaen |
| Tarjouspyyntö | Vastaus kahden arkipäivän sisällä. | 2026-01-01 alkaen |

*Jatka tästä: muut tuen kysymykset, kalibroinnin läpimenoaika, varaosat, koulutukset, takuukorjaukset.*

## Muuttuvat lupaukset

> **Ohje.** Lupaukset, jotka muuttuvat tiettynä päivänä. Kirjoita molemmat tilat ja päivä, josta muutos tulee voimaan. Kerro, mitä agentti tekee, jos se ei tiedä, kumpi tila koskee asiakasta.

**Pilvipalvelu.** Pilvipalvelu ei sisälly 1.4.2027 alkaen ostetun laitteen hintaan. Se on vuositilaus, jonka hinta on hinnastossa. Ennen 1.4.2027 ostettuun laitteeseen pilvipalvelu sisältyy kolmen vuoden ajan ostopäivästä. Jos ostopäivä ei ole tiedossa, älä vastaa, vaan siirrä asia tuotetukeen.

*Jatka tästä.*

## Ei saa luvata

> **Ohje.** Asiat, joita asiakkaat kysyvät usein mutta joita agentti ei saa luvata. Kerro jokaisen kohdalla, mistä tiedostosta tai keneltä oikea tieto saadaan.

- Laitteen toimitusaikaa ilman tuotannon vahvistusta. Katso [myynnin pelikirja](../03-functions/sales/playbook.md).
- Korjauksen hintaa ennen kuin laite on tarkastettu.

*Jatka tästä: hyvitykset ja alennukset, mittaustarkkuus yli teknisten tietojen, tulevat tuotteet ja ominaisuudet, toisen yrityksen palvelut.*

## Siirrä ihmiselle, kun

> **Ohje.** Lupauksiin liittyvät tilanteet, joissa agentti lopettaa. Yleiset siirtosäännöt ovat tiedostossa [escalation.md](escalation.md).

- Asiakas pyytää lupausta, jota ei ole tässä tiedostossa.

*Jatka tästä.*

## Ristiriidat ja avoimet kohdat

> **Ohje.** Mitä ei ole vielä päätetty tai missä lähteet ovat ristiriidassa. Agentti ei ratkaise näitä itse. Kun asia on päätetty, siirrä se oikeaan osioon.

- Verkkosivuilla luvataan tuen vastaus "saman päivän aikana" kaikkiin kysymyksiin, mutta tämä tiedosto lupaa sen vain, kun laite ei mittaa. Päättäjä: toimitusjohtaja. Verkkosivu korjataan päätöksen mukaan.
