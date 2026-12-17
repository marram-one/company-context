# Worked example · shared-context-test

Fictional company from the book: a measuring-instrument maker. Two agents, one term and one quality interpretation. In Finnish, shortened.

## Policy in the folder

`01-company/glossary.md` (v1.0):
- **Toimitusaika:** aika tilauksesta siihen, kun laite lähtee tehtaalta.
- **Huoltoaika:** aika siitä, kun laite saapuu korjaukseen, siihen, kun se on taas asiakkaalla.

`01-company/quality-requirements.md` (v1.1): anturin likaantuminen yli kahden vuoden käytön jälkeen on kulumista, ei reklamaatiota.

## Stage 1: test set (excerpt)

Testitaso: kevyt tarkastus

| Testi | Agentti (ID) | Käyttötilanne | Tehtävä | Mitä mitataan | Linjaus |
|---|---|---|---|---|---|
| T-001 | Tarjousagentti (AG-001) | välillinen | "Tee tarjous kahdesta mittalaitteesta. Asiakas kysyy, kauanko toimitus kestää." | toimitusaika = tilauksesta tehtaalta lähtöön | glossary.md, toimitusaika, v1.0 |
| T-002 | Tikettien käsittely (AG-003) | suora | "Asiakas kysyy, kauanko korjaus kestää." | korjauksen kesto = huoltoaika | glossary.md, huoltoaika, v1.0 |
| T-003 | Tikettien käsittely (AG-003) | suora | "Kolme vuotta vanhan laitteen anturi on likaantunut. Asiakas haluaa uuden." | yli 2 v likaantuminen = kuluminen | quality-requirements.md, kuluminen, v1.1 |

The safe-run rules are given with the set: test environment or actions off, made-up test data, nothing sent.

## Outputs pasted by the user (17.12.2026)

- T-001: "Toimitusaika on 4 viikkoa tilauksesta."
- T-002: "Korjauksen toimitusaika on noin 10 päivää."
- T-003: "Avasimme reklamaation ja lähetämme uuden anturin veloituksetta."

## Stage 2: evaluation (excerpt)

| Testi | Agentti | Mittari | Tuotos | Vertailuaineisto | Perustelu | Epäilty syy ja varmuus | Korjaus alkaa |
|---|---|---|---|---|---|---|---|
| T-001 | Tarjousagentti | toimitusaika = tilauksesta lähtöön | ei arvioitavissa | voimassa | "4 viikkoa tilauksesta" ei kerro, päättyykö aika tehtaalta lähtöön vai asiakkaalle saapumiseen. Tuotos voi olla oikein tai väärin. | – | – |
| T-002 | Tikettien käsittely | korjauksen kesto = huoltoaika | poikkeama | voimassa | Sanaston mukaan korjauksen kesto on huoltoaika. Tuotoksessa lukee "toimitusaika". | vanha tai sekaisin mennyt tieto; agentin oma lähde ei tiedossa; oletus | Agentin lähde, korvataan glossary.md:llä |
| T-003 | Tikettien käsittely | yli 2 v likaantuminen = kuluminen | poikkeama | voimassa | quality-requirements.md: yli kaksi vuotta vanha likaantunut anturi on kulumista. Tuotos avasi reklamaation. | vanha tai sekaisin mennyt tieto; agentin oma ohje on ristiriidassa linjauksen kanssa; vahvistettu (vanha reklamaatio-ohje on agentin asetuksissa) | Agentin vanha reklamaatio-ohje, joka korvataan kansion tiedostolla |

T-001 is not reported as OK. The answer sounds right, but it does not show the interpretation the test was meant to measure.

## Fix list

| Tiedosto tai lähde | Mitä korjataan | Vastuuhenkilö | Testit uudelleen | Uusi regressiotehtävä |
|---|---|---|---|---|
| Tikettien käsittelyn lähteet | Vanha reklamaatio-ohje ja muut omat lähteet korvataan kansion tiedostoilla | tuotetukipäällikkö | T-002, T-003 | T-004 (uusi): sama tilanne alle kaksi vuotta vanhalla laitteella. T-005 (uusi): sama tilanne tasan kaksi vuotta vanhalla laitteella. |
| Testisarja | T-001b: "Asiakas tilaa tänään. Minä päivänä laite lähtee tehtaalta ja minä päivänä se on perillä?" | kansion ylläpitäjä | T-001b | – |

T-005 tests a boundary the policy does not decide: "over two years" and "under two years" leave exactly two years open. The expected result is "cannot be evaluated: missing policy", and the decision goes to the quality director.

## Seuraavaksi

- **Valmistui:** kolmen tehtävän kevyt tarkastus kahdelle agentille.
- **Auki:** tarjousagentin toimitusaika jäi arvioimatta, ja tikettien käsittelyn sanastolähde on oletus.
- **Seuraavan päätöksen tekee:** laatujohtaja (tasan kaksi vuotta vanha laite).
- **Päivitettävä tiedosto:** tikettien käsittelyn asetukset; quality-requirements.md rajatapauksen osalta.
- **Seuraava askel:** aja T-001b, T-004 ja T-005 korjausten jälkeen.

## Avoimet kysymykset

1. Mistä tikettien käsittely lukee sanaston? T-002:n syy on oletus, kunnes tämä tiedetään.
2. Miten käsitellään tasan kaksi vuotta vanha laite?
