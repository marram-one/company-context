---
# Otsake: Open Knowledge Format v0.3. Kenttien selitykset: docs/header-fields.md

type: Playbook                                # pakollinen OKF-kenttä · Policy, Playbook, Reference, Register, Guide, Decision, Source, Example
title: "Harkintakortit"                       # nimi, jolla ihmiset tiedoston tuntevat
description: "Harkintakortit tuotetuen tavallisimpiin oireisiin: mitä kysytään ensin, mitä ei saa olettaa, todennäköiset syyt ja milloin siirretään ihmiselle; lue, kun asiakas kuvaa vian tai oireen."
# ↑ yksi virke agentille: mitä tässä on ja milloin tämä luetaan
tags: [vianetsintä, harkinta, tuotetuki]      # hakusanat, samat sanat kuin sanastossa
status: stable                                # draft = ei käytössä · stable = käytössä · deprecated = korvattu
stale_after: 2027-06-30                       # tarkista viimeistään tänä päivänä, muuten agentti varoittaa vanhasta tiedosta
sources:                                      # mistä sisältö on koottu · /-alkuinen polku luetaan kansion juuresta
  - resource: /08-sources/customer-support/kb-0142-e12-error.md
    title: Vanha tietopankkiartikkeli virhekoodista E12
  - resource: /03-functions/customer-support/source-map.md
    title: Lähdekartta
generated:                                    # kuka kirjoitti tämän version ja milloin
  by: "human:tukiinsinoori"
  at: "2027-03-01T12:00:00+02:00"
verified:                                     # kuka hyväksyi · hyväksyntä raukeaa, kun tiedostoa muutetaan
  - by: "human:tuotetukipaallikko"
    at: "2027-03-05T12:00:00+02:00"
x-company-id: FN-CS-02                                  # oma kenttä · lyhyt tunniste, jolla ihmiset viittaavat tiedostoon
x-company-owner: Tuotetukipäällikkö                     # oma kenttä · vastuuhenkilö roolina, ei nimenä
x-company-version: "1.0"                                # oma kenttä · iso numero = sääntö muuttui, pieni = sanamuoto muuttui
x-company-effective: 2027-03-05                         # oma kenttä · päivä, josta tämä versio on voimassa
x-company-applies_to: [customer-support]                # oma kenttä · all tai lista toiminnoista
x-company-confidentiality: internal                     # oma kenttä · public, internal, confidential tai restricted
---

> **Ohje · poista tämä laatikko, kun tiedosto on valmis**
>
> **Mitä varten.** Käyttöohje kertoo, miten laite toimii. Harkintakortti kertoo, miten kokenut tukiinsinööri ajattelee, kun asiakas kuvaa oireen: mitä hän kysyy ensin, mitä hän ei oleta ja milloin hän lopettaa. Juuri tämä tieto puuttuu agentilta.
>
> **Mistä kootaan.** Tikettihistoria (yleisimmät oireet), vanhat tietopankkiartikkelit, käyttöohjeiden vianetsintäosiot ja kokeneiden tukiinsinöörien haastattelut. Tikettihistoriasta näkee myös, missä agentti tai uusi työntekijä on mennyt vikaan.
>
> **Ketä kuullaan.** Kaksi kokenutta tukiinsinööriä ja tuotekehitys. Haastattele yksi oire kerrallaan: kerro oire ja pyydä tukiinsinööriä ajattelemaan ääneen.
>
> **Mikä menee yleensä pieleen.** Kortti kirjoitetaan ratkaisuohjeeksi. Ratkaisu on käyttöohjeessa. Kortin tärkein osa on Älä oleta ja Siirrä ihmiselle, koska ne estävät väärät neuvot. Toinen virhe on yrittää tehdä kortti jokaisesta oireesta. Aloita kymmenestä yleisimmästä.
>
> **Valmis, kun.** Kymmenellä yleisimmällä oireella on kortti, jokainen kortti viittaa lähteeseen ja tukiinsinööri on tarkistanut kortit.
>
> *Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa se omallasi.*

# Harkintakortit

## Kortin muoto

> **Ohje.** Jokainen kortti noudattaa samaa muotoa. Kopioi alla oleva runko uudelle kortille. Pidä kortti lyhyenä: jos se kasvaa yli sivun, jaa se kahdeksi oireeksi.

```
### [Oire asiakkaan sanoin]
Koskee: [mallit ja laiteohjelmistoversiot]
Kysy ensin: [1–3 kysymystä, joiden vastaus muuttaa neuvon]
Älä oleta: [mitä ei saa päätellä ilman tietoa]
Todennäköiset syyt: [järjestyksessä, yleisin ensin, ja lähde jokaiselle]
Ehdota asiakkaalle: [mitä asiakas voi turvallisesti tarkistaa itse]
Siirrä ihmiselle, kun: [ehdot]
Lähde: [tiedosto tai lähteen kohta]
```

## Kortit

### Laite näyttää virhekoodin E12

**Koskee:** mallit 200 ja 200-S, laiteohjelmisto 4.x.

**Kysy ensin:** Mikä on laitteen malli ja laiteohjelmistoversio? Onko laite asennettu ulos vai sisätiloihin? Milloin koodi tuli ensimmäisen kerran?

**Älä oleta:** Älä oleta, että anturi on rikki. Useimmiten syy on näytteenottolinjan lämpötila. Älä oleta, että vanha tietopankkiartikkeli koskee laiteohjelmistoa 4.x, koska raja-arvo muuttui versiossa 4.2.

**Todennäköiset syyt:** 1) Näytteenottolinjan lämmitys ei toimi tai on pois päältä. 2) Ympäristön lämpötila on käyttöalueen ulkopuolella. 3) Anturi on vaurioitunut. Lähde: käyttöohje, luku 7.

**Ehdota asiakkaalle:** Tarkista, että näytteenottolinjan lämmitys on päällä ja sen merkkivalo palaa.

**Siirrä ihmiselle, kun:** koodi ei poistu lämmityksen tarkistamisen jälkeen, laite on mallia 200-S ulkoasennuksessa tai asiakas kertoo kosteudesta laitteen sisällä.

**Lähde:** [kb-0142-e12-error.md](../../08-sources/customer-support/kb-0142-e12-error.md) ja sen tarkistusmuistio.

### Mittausarvo heittelee

> **Ohje.** Toinen esimerkkikortti on kesken tarkoituksella. Se näyttää, miltä kortti näyttää, kun haastattelu on tehty vain osittain.

**Koskee:** malli 300.

**Kysy ensin:** Heitteleekö yksi suure vai kaikki kolme?

**Älä oleta:** [täytetään tukiinsinöörin haastattelun jälkeen]

*Jatka tästä: yhteys pilvipalveluun katkeilee, laite ei käynnisty, kalibrointisertifikaatti on vanhentunut, laiteohjelmiston päivitys keskeytyi, analyysiohjelmisto ei tunnista laitetta, akku tyhjenee nopeasti, hälytys ei tule perille.*

## Ristiriidat ja avoimet kohdat

- Vanha tietopankkiartikkeli ja käyttöohje kertovat virhekoodin E12 raja-arvon eri tavalla. Katso [open-decisions.md](open-decisions.md).
