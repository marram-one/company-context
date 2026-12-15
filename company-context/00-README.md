# Yhteinen konteksti · ihmisille

> **Esimerkki.** Esimerkkiyritys ja kaikki tämän tiedoston nimet ovat kuvitteellisia.

Tämä tiedosto on ihmisille. Agentit eivät lue sitä, koska vanhojen muutosten kuvaukset sekoittaisivat niiden käsityksen siitä, mikä on nyt voimassa.

## Mikä tämä kansio on

Esimerkkiyrityksen yhteinen konteksti kaikille agenteille: miten puhumme, mitä lupaamme, mitä tuotteet ja palvelut maksavat, mitkä ovat rajat ja mitä pitää aina kirjata. Jokaisella tiedostolla on vastuuhenkilö, joka vastaa samasta asiasta jo ihmisille.

## Vastuuhenkilöt

| Kansio tai tiedosto | Vastuuhenkilö |
|---|---|
| Kansio kokonaisuutena, 00-tiedostot | Kansion ylläpitäjä: Sari Nieminen, laatu |
| 01-company/tone-of-voice.md, glossary.md | Laura Koski, markkinointijohtaja |
| 01-company/values.md, promises.md | Toimitusjohtaja |
| 01-company/authority-limits.md | Talousjohtaja |
| 01-company/escalation.md | Kunkin toiminnon vetäjä omalta osaltaan, koonnut tuotetukipäällikkö |
| 01-company/data-handling.md | Tietosuojasta vastaava |
| 01-company/quality-requirements.md | Laatupäällikkö |
| 01-company/export-control.md | Elina Rantanen, vientipäällikkö |
| 02-offering/ | Jukka Virta, myyntijohtaja, ja tuotepäällikkö teknisten tietojen osalta |
| 03-functions/sales/ | Jukka Virta, myyntijohtaja |
| 03-functions/customer-support/ | Minna Laakso, tuotetukipäällikkö |
| 03-functions/distributors/ | Elina Rantanen, vientipäällikkö |
| 03-functions/field-service/ | Huoltopäällikkö |
| 03-functions/procurement/ | Riikka Salo, hankintapäällikkö |
| 08-sources/ | Kunkin aineiston vastuuhenkilö, ks. 08-sources/00-README.md |

## Miten muutos tehdään

1. Vastuuhenkilö muuttaa tiedostoa. Gitissä muutos tehdään ehdotuksena (pull request), SharePointissa ja Googlessa suoraan tiedostoon.
2. Vastuuhenkilö nostaa otsakkeen versiota ja päivittää `effective`- ja `review_by`-päivät.
3. Jos muutos on iso, vanha versio siirretään kansioon `09-archive/` ja uuden otsakkeeseen kirjoitetaan `supersedes`.
4. Kansion ylläpitäjä lisää rivin alla olevaan muutoslokiin ja päivittää `00-MAP.md`:n, jos tiedosto on uusi, poistettu tai tila muuttui.
5. Ylläpitäjä katsoo agenttirekisteristä, mitkä agentit lukevat tiedostoa, ja päivittää kopiot samana päivänä.
6. Jokaiselta näistä agenteista kysytään kysymys, jota muutos koskee. Jos vastaus on vanha, kytkentä ei toimi.

## Muutosloki

Uusin ylimpänä. Yksi rivi jokaisesta muutoksesta.

| Päivä | Tiedosto | Versio | Mitä muuttui | Hyväksyi |
|---|---|---|---|---|
| 2027-03-15 | 02-offering/products-and-services.md | 3.0 | Pilvipalvelu siirtyy laitteen hinnasta erilliseksi vuositilaukseksi 1.4.2027 alkaen | Myyntijohtaja |
| 2027-03-15 | 01-company/promises.md | 2.0 | Pilvipalvelua ei luvata osaksi 1.4.2027 jälkeen ostettua laitetta | Toimitusjohtaja |
| 2027-03-15 | 02-offering/prices-and-terms-v3-draft.md | 3.0-luonnos | Uusi hinnasto luonnoksena, ei käytössä | – |
| 2027-03-15 | 00-MAP.md | 1.4 | Lisätty hinnastoluonnos tilassa luonnos | Kansion ylläpitäjä |
| 2027-02-20 | 01-company/data-handling.md | 1.1 | Poissaolon syytä ei kerrota asiakkaille eikä kollegoille | Tietosuojasta vastaava |
| 2027-02-01 | 00-AGENT-REGISTER.md | 1.2 | Lisätty hankinnan agentti ja käyntien uudelleenjärjestely | Kansion ylläpitäjä |
| 2027-01-12 | 01-company/tone-of-voice.md | 2.1 | Reklamaatioihin muodollisempi sävy, poikkeus hyväksytty | Markkinointijohtaja |
| 2027-01-01 | Koko kansio | 1.0 | Kansio otettu käyttöön | Toimitusjohtaja |
