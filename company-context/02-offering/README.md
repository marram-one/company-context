# 02-offering · tarjonta

Tämä tiedosto on ohje ihmiselle, joka rakentaa kansiota. Agentit eivät lue sitä. Agentti löytää kansion tiedostot [index.md](index.md)-tiedostosta.

## Mitä tähän kansioon kuuluu

Mitä yritys myy, mitä siihen kuuluu ja mitä se maksaa. Tarjonta on agentille tärkein faktalähde: jos tuote, palvelu tai hinta ei ole täällä, agentti ei saa puhua siitä.

**Ei kuulu tänne.** Lupaukset kuuluvat tiedostoon [01-company/promises.md](../01-company/promises.md), myyntityön tapa myynnin pelikirjaan ja tarkat tekniset tiedot käyttöohjeisiin kansiossa `08-sources/`. Jälleenmyyjien hinnat ovat jälleenmyyjäsopimuksissa eivätkä tässä kansiossa.

## Ydintiedostot ja tekojärjestys

| # | Tiedosto | Mitä siinä on | Vastuuhenkilö | Työmäärä |
|---|---|---|---|---|
| 1 | [products-and-services.md](products-and-services.md) | Tuotteet, mallit, ohjelmistot ja palvelut sekä se, mitä emme tee | Myyntijohtaja, tekniset tiedot tuotepäällikkö | Mallit ja versiot ovat usein hajallaan. Kokoaminen vie päivän. |
| 2 | [prices-and-terms.md](prices-and-terms.md) | Voimassa oleva hinnasto ja ehdot | Myyntijohtaja | Hinnasto on yleensä valmis. Ehdot pitää poimia sopimuksista. |
| – | [prices-and-terms-v3-draft.md](prices-and-terms-v3-draft.md) | Esimerkki luonnoksesta: tuleva hinnasto, jota agentti ei vielä käytä | Myyntijohtaja | Näyttää, miten luonnos ja voimassa oleva versio elävät rinnakkain |

## Valinnaiset tiedostot

Tee tiedosto, jos asia koskee yritystäsi. Käytä pohjaa [templates/reference-template.md](../../templates/reference-template.md).

| Tiedosto | Milloin tarvitaan |
|---|---|
| `product-compatibility.md` | Kun mallien, laiteohjelmistoversioiden ja lisävarusteiden yhteensopivuus on usein kysytty asia |
| `discontinued-products.md` | Kun asiakkailla on vielä käytössä tuotteita, joita ei enää myydä. Kerro, mitä niistä saa luvata. |
| `warranty.md` | Kun takuuehdot ovat niin monimutkaiset, etteivät ne mahdu hinnaston ehtoihin |
| `service-levels.md` | Kun eri asiakkailla on eri palvelutasot (SLA) |
| `partners.md` | Kun asiakkaat ohjataan kumppaneille, esimerkiksi mittauspalveluun |
| `faq.md` | Usein kysytyt kysymykset, jos niihin on hyväksytyt vastaukset |

## Luonnos ja voimassa oleva versio

Kun hinnasto tai tuotevalikoima muuttuu tiettynä päivänä, uusi versio tehdään luonnokseksi (`status: draft`) voimassa olevan rinnalle. Agentti ei käytä luonnosta. Kun uusi versio tulee voimaan:

1. Luonnoksen tila muutetaan arvoon `stable`, ja vastuuhenkilö hyväksyy sen.
2. Vanha versio siirretään kansioon `09-archive/`, ja sen tila muutetaan arvoon `deprecated`. Otsakkeeseen lisätään `superseded_by`.
3. Kartta ja [index.md](index.md) päivitetään, ja muutos kirjataan juuren [log.md](../log.md)-tiedostoon.

## Miten kansio pysyy ajan tasalla

- Hinnasto tarkistetaan aina, kun hinnat muuttuvat, ja vähintään neljännesvuosittain.
- Tuotetiedosto päivitetään, kun uusi malli tai laiteohjelmistoversio julkaistaan.
- Kun hinta tai tuote muuttuu, katso [agenttirekisteristä](../00-AGENT-REGISTER.md), mitkä agentit lukevat tiedostoa, ja päivitä niiden kopiot samana päivänä.
