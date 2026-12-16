---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Policy                                  # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Arvot ja mitä emme tee"               # nimi, jolla ihmiset tiedoston tuntevat
description: "Mitä yritys ei tee, vaikka asiakas pyytäisi tai se olisi kannattavaa; lue, kun pyyntö tuntuu oudolta tai kun säännöt eivät kerro, mitä tehdä."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [arvot, rajat]                          # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-12-31                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: https://example.sharepoint.com/sites/hallinto/toimintaperiaatteet-2024.pdf
    title: Toimintaperiaatteet 2024
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:toimitusjohtaja"
  at: "2026-12-01T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:toimitusjohtaja"
    at: "2026-12-20T12:00:00+02:00"
x-company-id: CO-03                                     # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Toimitusjohtaja                        # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-01-01                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: all                               # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Arvot ovat agentille hyödyllisiä vain rajoina. "Asiakaslähtöisyys" ei kerro agentille mitään, mutta "emme myy laitetta, joka ei sovi asiakkaan käyttötarkoitukseen" kertoo.
>
> **Mistä kootaan.** Toimintaperiaatteet, eettinen ohjeistus ja johtoryhmän päätökset vaikeista tapauksista. Paras lähde on tilanteet, joissa yritys on sanonut kaupalle ei.
>
> **Ketä kuullaan.** Toimitusjohtaja ja johtoryhmä. Tämä on johtoryhmän keskustelu, ei markkinoinnin tekstityö.
>
> **Mikä menee yleensä pieleen.** Arvot kirjoitetaan adjektiiveina. Kirjoita jokainen arvo teoksi, jota yritys ei tee, ja anna esimerkki.
>
> **Valmis, kun.** Jokainen kohta on teko, jonka voi tunnistaa, ja kohtia on alle kymmenen.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Arvot ja mitä emme tee

## Periaate

> **Ohje.** Yksi virke: mikä on yrityksen tärkein sitoumus asiakkaalle.

Asiakkaan mittauksen pitää onnistua. Emme myy laitetta, joka ei sovi asiakkaan käyttötarkoitukseen.

## Mitä emme tee, vaikka asiakas pyytäisi

> **Ohje.** Teot, joista yritys kieltäytyy. Kerro lyhyesti, miksi, jos syy ei ole ilmeinen.

- Emme ohita valmistajan turvallisuus- tai kalibrointiohjetta.
- Emme kerro toisen asiakkaan tietoja tai mittaustuloksia, emme edes esimerkkinä.

*Jatka tästä: mittaustarkkuus, kilpailijoiden arvostelu, myyntipaine.*

## Esimerkkejä rajatapauksista

> **Ohje.** Tilanteita, joissa arvo on ratkaissut asian. Nämä opettavat agentille enemmän kuin säännöt.

*Jatka tästä: esimerkiksi tilanne, jossa myimme halvemman mallin kuin asiakas pyysi, koska se sopi käyttöön paremmin.*

## Siirrä ihmiselle, kun

- Asiakas pyytää jotain, mikä on ristiriidassa näiden kanssa.
