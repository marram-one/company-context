# 03-functions · toiminnot

Tämä tiedosto on ohje ihmiselle, joka rakentaa kansiota. Agentit eivät lue sitä. Agentti löytää toimintojen tiedostot [index.md](index.md)-tiedostosta.

## Mitä tähän kansioon kuuluu

Jokaisella toiminnolla on oma kansio. Toiminto on yrityksen osa, joka tekee samaa työtä samoilla säännöillä: myynti, tuotetuki, jälleenmyyjät, huolto ja hankinta. Toiminnon kansio kertoo, miten työ tehdään. Yrityksen yhteiset säännöt ovat kansiossa [01-company](../01-company/README.md), eikä niitä toisteta täällä.

Toiminnon ohje tarkentaa yrityksen tasoa mutta ei kumoa sitä. Jos toiminto tarvitsee poikkeuksen, ylemmän tason vastuuhenkilö hyväksyy sen, ja poikkeus kirjataan ylemmän tason tiedostoon. Esimerkki: tuotetuen reklamaatioissa käyttämä muodollisempi sävy on kirjattu [äänensävytiedoston](../01-company/tone-of-voice.md) poikkeuksiin.

**Ei kuulu tänne.** Agenttien omat työohjeet kuuluvat agentin omaan ympäristöön. Toiminnon kansio kertoo, miten työ tehdään, oli tekijä ihminen tai agentti.

## Toimintojen kansiot

| Kansio | Vastuuhenkilö | Tila | Mitä kansiossa on |
|---|---|---|---|
| [customer-support/](customer-support/README.md) | Tuotetukipäällikkö | hyväksytty | Laajin esimerkki: pelikirja, harkintakortit, vastausesimerkit, lähdekartta ja avoimet päätökset |
| [sales/](sales/README.md) | Myyntijohtaja | hyväksytty | Pelikirja ja esimerkkitarjous |
| [distributors/](distributors/README.md) | Vientipäällikkö | hyväksytty | Pelikirja |
| [field-service/](field-service/README.md) | Huoltopäällikkö | hyväksytty | Pelikirja |
| [procurement/](procurement/README.md) | Hankintapäällikkö | luonnos | Keskeneräinen pelikirja: näyttää, miltä luonnos näyttää |

## Mitä toiminnon kansioon tehdään

Jokaisessa toiminnossa on vähintään pelikirja. Tuotetuen kansio näyttää, mitä muuta toiminto voi tarvita, kun agentit tekevät siinä paljon työtä:

| Tiedosto | Mitä varten | Tarvitaan, kun |
|---|---|---|
| `playbook.md` | Työn kulku ja toiminnon omat tarkennukset | Aina |
| `troubleshooting-judgement.md` | Harkintakortit: mitä kysytään ensin, mitä ei oleteta ja milloin siirretään ihmiselle | Toiminnossa tehdään vianetsintää tai muita harkintaa vaativia päätöksiä |
| `response-examples.md` | Esimerkkivastaukset tilannetyypeittäin | Toiminto kirjoittaa paljon asiakkaille |
| `source-map.md` | Mitkä lähteet koskevat mitäkin mallia, versiota tai tilannetta | Toiminto käyttää isoja lähdeaineistoja |
| `open-decisions.md` | Päätökset, joita agentti ei voi tehdä ja joita yritys ei ole vielä tehnyt | Kun kansiota rakennetaan. Lista lyhenee ajan myötä. |
| `examples/` | Malliesimerkit valmiista tuotoksista | Toiminto tuottaa dokumentteja, kuten tarjouksia |

## Valinnaiset toiminnot

Tee toiminnolle kansio, kun sillä on agentteja tai niitä on tulossa. Käytä pohjaa [templates/playbook-template.md](../../templates/playbook-template.md).

| Kansio | Milloin tarvitaan |
|---|---|
| `marketing/` | Markkinoinnin agentit kirjoittavat sisältöä tai vastaavat liideihin |
| `finance/` | Laskutuksen tai perinnän agentit viestivät asiakkaiden kanssa |
| `hr/` | Agentti vastaa työntekijöiden kysymyksiin lomista, eduista tai perehdytyksestä |
| `production/` | Tuotannon agentit raportoivat tai suunnittelevat |
| `product-development/` | Tuotekehitys käyttää agentteja vaatimusten tai julkaisutiedotteiden tekemiseen |

## Miten kansio pysyy ajan tasalla

- Toiminnon vetäjä vastaa kansiosta ja tarkistaa sen vähintään puolivuosittain.
- Kun yrityksen taso muuttuu, toiminnon vetäjä tarkistaa, onko pelikirjassa ristiriitaa.
- Kun toimintoon tulee uusi agentti, se lisätään [agenttirekisteriin](../00-AGENT-REGISTER.md).
