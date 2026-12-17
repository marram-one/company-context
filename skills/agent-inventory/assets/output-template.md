# Output template · agent-inventory

Always use this structure. Write the headings and the content in the user's language. The Finnish headings below are the ones to use with Finnish users. The result is a Markdown file that can be saved into the context folder as `00-AGENT-REGISTER.md`.

```markdown
---
type: Register
title: "Agenttirekisteri"
description: "Kaikki yrityksen agentit: tehtävä, käyttötilanne, rakentaja, vastuuhenkilö, työohjeen sijainti, mitä kukin lukee ja onko se kansio vai kopio."
status: draft
generated:
  by: "process:agent-inventory"
  at: "[päivämäärä ja aika, jos tiedossa; muuten jätä pois]"
x-company-id: ROOT-03
x-company-owner: "[Kansion ylläpitäjä tai käyttäjän antama rooli]"
x-company-version: "0.1"
---

# Agenttirekisteri

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen. [päivämäärä tai "päivämäärä puuttuu"]. Kattaa: [koko yritys / tiimi]. Vastaajat: [roolit].*

## Kattavuus

| Toiminto tai tiimi | Vastannut | Vastaaja |
|---|---|---|
| … | kyllä / ei vielä | [rooli] |

## Agentit

| ID | Agentti | Tila | Tehtävä | Käyttötilanne | Rakentaja | Vastuuhenkilö | Työohje on | Lukee | Kansio vai kopio | Mainitsi |
|---|---|---|---|---|---|---|---|---|---|---|
| AG-001 | … | käytössä / kokeilussa / tulossa / poistettu | … | suora / välillinen / sisäinen / agenttien välinen / ei tiedossa | … | [rooli / PUUTTUU / ei tiedossa] | … | … | lähteittäin: kansio / kopio: [mistä] / järjestelmä / ei tiedossa | [roolit] |

## Kontekstin lähteet

| Lähde | Mitä siinä on | Agentit, jotka käyttävät sitä | Kopioita |
|---|---|---|---|

## Havainnot

- **Yhdistetty:** [mitkä maininnat yhdistettiin yhdeksi riviksi käyttäjän vahvistuksella]
- **Mahdollisesti sama agentti, ei yhdistetty:** [rivit, joiden samuus pitää vahvistaa]
- **Ilman vastuuhenkilöä:** …
- **Sama lähde useana kopiona:** …
- **Lähde voi olla vanhentunut:** …
- **Lähde ei tiedossa:** …
- **Välillinen, mutta lähetetään sellaisenaan:** …

## Seuraavaksi

- **Valmistui:** [mitä tässä työssä saatiin valmiiksi]
- **Auki:** [tärkeimmät avoimet asiat]
- **Seuraavan päätöksen tekee:** [rooli]
- **Päivitettävä tiedosto:** [polku tai "ei tiedostoa"]
- **Seuraava askel:** [yksi konkreettinen asia ja tarvittaessa skilli, jolla sen voi tehdä]

## Avoimet kysymykset

1. …
```

Rules:
- Leave empty sections out only if there is truly nothing to say. Never leave Open questions out.
- In the table, use "ei tiedossa" (unknown) rather than leaving a cell empty.
- If an agent has more than one use situation, list them all in the same cell.
- Coming agents are rows with status "tulossa" in the same table, not a separate list, so they keep their ID when they arrive.
