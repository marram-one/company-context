---
id: ROOT-03
title: "Agenttirekisteri"
type: reference
owner: "Kansion ylläpitäjä"
approved_by: "Toimitusjohtaja"
version: 1.2
status: approved
effective: 2027-02-01
review_by: 2027-05-01
applies_to: all
supersedes: ROOT-03 v1.1
sources: []
confidentiality: internal
---

> **Täyttöohje** · poista tämä laatikko, kun tiedosto on valmis.
>
> **Mitä varten:** Lista yrityksen kaikista agenteista. Siitä näkee, mitkä agentit lukevat mitäkin tiedostoa, kun jokin muuttuu.
>
> **Kirjoita tähän:** Jokaisesta agentista nimi, tehtävä, kenen kanssa se toimii (suora, välillinen tai sisäinen), mistä se lukee yrityksen tiedot, vastuuhenkilö, rakentaja ja työohjeen sijainti. Kysy jokaiselta tiimiltä erikseen. Ohjelmistojen sisäiset tekoälyt ja omat kokeilut jäävät listasta helpoimmin pois. Kirjaa myös tulossa olevat agentit.
>
> **Vastuuhenkilö:** Kansion ylläpitäjä. Jokaisen rivin tarkistaa agentin vastuuhenkilö.
>
> **Esimerkki:** Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa nimet, hinnat ja ehdot omillasi.

# Agenttirekisteri

Kaikki tekoälyt, jotka tekevät Esimerkkiyrityksessä työtä: ohjelmistojen sisäiset, toimittajien rakentamat, osastojen hankkimat ja itse rakennetut. Kun tiedosto muuttuu, tästä näkee, kenen käytös muuttuu.

**Rajapinta:** suora (toimii itse asiakkaan, jälleenmyyjän tai alihankkijan kanssa), välillinen (tuotos kulkee ihmisen kautta hänen nimissään), sisäinen (palvelee omia työntekijöitä).

| Agentti | Tehtävä | Rajapinta | Vastuuhenkilö | Rakentaja | Työohje on | Lukee kansiosta | Kansiosta vai kopio |
|---|---|---|---|---|---|---|---|
| Tarjousagentti | Tekee tarjousluonnokset | Välillinen, myyjän kautta | Jukka Virta, myyntijohtaja | Ohjelmistotalo Kvantti Oy | Skilli `tarjousagentti` Kvantin ympäristössä | promises, tone-of-voice, products-and-services, prices-and-terms, sales/playbook | Kansiosta |
| Tuotetuen chat | Vastaa asiakkaiden kysymyksiin | Suora, asiakkaat | Minna Laakso, tuotetukipäällikkö | Tikettijärjestelmän toimittaja | Toimittajan portaali, asetuskenttä | glossary, tone-of-voice, promises, products-and-services, escalation, data-handling | Kopio. Päivitetään samana päivänä kuin lähde. |
| Jälleenmyyjäportaalin avustaja | Vastaa jälleenmyyjien teknisiin kysymyksiin | Suora, jälleenmyyjät | Elina Rantanen, vientipäällikkö | Portaalin toimittaja | Toimittajan järjestelmä | glossary, products-and-services, export-control, distributors/playbook, 08-sources | Kansiosta rajapinnan kautta |
| Käyntien uudelleenjärjestely | Siirtää kalibrointi- ja huoltokäyntejä poissaolojen takia | Suora, asiakkaat | Huoltopäällikkö | HR-järjestelmän toimittaja | Toimittajan järjestelmä | data-handling, tone-of-voice, field-service/playbook | Kopio |
| Vianetsintäagentti | Ehdottaa vian syitä laitteiden lokeista | Sisäinen | Pekka Hautala, tukiinsinööri | Pekka itse | Projektin ohje Pekan tekoälyavustajassa | glossary, customer-support/playbook, 08-sources | Kansiosta |
| Hankinnan agentti | Pyytää tarjouksia alihankkijoilta | Suora, alihankkijat | Riikka Salo, hankintapäällikkö | Hankintajärjestelmän toimittaja | Toimittajan järjestelmä | authority-limits, quality-requirements, procurement/playbook (luonnos) | Ei vielä kytketty |
| Lomakysymykset | Vastaa työntekijöiden kysymyksiin | Sisäinen | HR-assistentti | HR itse | Projektin ohje | data-handling | Kansiosta |

## Kopiot

| Agentti | Kopioitu tiedosto | Kopion versio | Päivitetty |
|---|---|---|---|
| Tuotetuen chat | tone-of-voice.md | 2.1 | 2027-01-12 |
| Tuotetuen chat | products-and-services.md | 3.0 | 2027-03-15 |
| Tuotetuen chat | promises.md | 2.0 | 2027-03-15 |
| Käyntien uudelleenjärjestely | data-handling.md | 1.1 | 2027-02-20 |

Kopion versio tarkistetaan kuukausikatsauksessa. Jos se on eri kuin lähteen versio, kopio päivitetään samana päivänä.
