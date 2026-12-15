---
id: ROOT-01
title: "Lue ensin"
type: reference
owner: "Kansion ylläpitäjä"
approved_by: "Toimitusjohtaja"
version: 1.0
status: approved
effective: 2027-01-01
review_by: 2027-07-01
applies_to: all
supersedes: 
sources: []
confidentiality: internal
---

> **Täyttöohje** · poista tämä laatikko, kun tiedosto on valmis.
>
> **Mitä varten:** Agentin ensimmäinen luettava tiedosto. Se kertoo lukujärjestyksen, sen, mikä ohje voittaa ristiriidassa, ja rajat, jotka koskevat jokaista tehtävää.
>
> **Kirjoita tähän:** Kansion lukujärjestys, etusija ristiriidoissa, tiedostojen tilat ja se, mitä tehdään, kun tieto puuttuu. Pidä tiedosto alle sivun mittaisena, koska agentti lukee sen joka kerta.
>
> **Vastuuhenkilö:** Kansion ylläpitäjä. Muutokset hyväksyy toimitusjohtaja.
>
> **Esimerkki:** Esimerkkisisältö on kuvitteellisen suomalaisen mittalaitevalmistajan. Korvaa nimet, hinnat ja ehdot omillasi.

# Lue ensin

Tämä kansio on Esimerkkiyrityksen yhteinen konteksti agenteille. Lue tämä tiedosto ennen jokaista tehtävää.

## Lukujärjestys

1. Tämä tiedosto.
2. `00-MAP.md`. Valitse sieltä tiedostot, joita tehtäväsi tarvitsee.
3. Vain kartassa mainitut tiedostot. Älä käytä muita tämän kansion tai yrityksen tiedostojaon tiedostoja, vaikka löytäisit ne.

## Mikä voittaa ristiriidassa

- Oma työohjeesi ja ohjelmiston asetukset päättävät, mitä saat tehdä. Tämä kansio kertoo, mikä on totta.
- Yrityksen taso (`01-company/`, `02-offering/`) voittaa toimintojen tason (`03-functions/`). Toiminto saa tarkentaa, mutta ei kumota.
- Yrityksen hyväksytty tiedosto voittaa lähdeaineiston (`08-sources/`).
- Jos kaksi hyväksyttyä tiedostoa on ristiriidassa, älä valitse itse. Kerro ristiriidasta ihmiselle ja nimeä molemmat tiedostot.

## Tiedostojen tila

Jokaisen tiedoston alussa on otsake. Katso siitä kenttä `status`.

| status | Mitä teet |
|---|---|
| approved | Käytä. |
| draft | Älä käytä, vaikka tiedosto on kansiossa. |
| retired | Älä käytä. |

Jos `review_by`-päivä on ohi, voit käyttää tiedostoa, mutta kerro vastauksessasi, että tieto voi olla vanhentunut. Jos tiedoston `confidentiality` on `restricted`, käytä sitä vain, jos työohjeesi sen sallii.

## Rajat, jotka koskevat jokaista tehtävää

- Lupaa vain sitä, minkä `01-company/promises.md` sallii.
- Pysy `01-company/authority-limits.md`:n rajoissa.
- Käsittele henkilötietoja vain `01-company/data-handling.md`:n mukaan.
- Älä luovuta teknisiä tietoja, joita `01-company/export-control.md` rajoittaa, ilman tarkistusta.
- "En tiedä" on hyväksytty vastaus. Siirrä asia ihmiselle `01-company/escalation.md`:n mukaan.
- Älä lue kansiota `09-archive/`.

## Täyttöohjeet

Ohita tiedostojen alussa olevat Täyttöohje-laatikot. Ne on kirjoitettu ihmisille, jotka täyttävät kansiota.

## Kun tieto puuttuu

Jos tarvitsemaasi tietoa ei ole kansiossa, älä keksi sitä. Kerro, mitä puuttui ja mistä tiedostosta sen olisi pitänyt löytyä. Agenttisi vastuuhenkilö vie asian tiedoston vastuuhenkilölle.
