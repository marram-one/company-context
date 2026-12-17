# Output template · write-for-agents

The output has three parts, always in this order. Only Part 1 is saved in the context folder; Parts 2 and 3 are for the owner. Write headings and content in the user's language; Finnish headings below.

## Part 1: the file

[type: Policy, Playbook, Reference or Guide, see references/folder-files.md. Defaults to be confirmed by the owner: x-company-confidentiality: internal, x-company-applies_to: [all]. List them in Open questions as unconfirmed. The header does not restrict who can read the file; access is set in the storage system. Review interval and approval: references/approval.md. Never leave a placeholder in a saved header: leave out a line whose value is unknown.]

```markdown
---
type: Policy
title: "[Nimi, jolla ihmiset tiedoston tuntevat]"
description: "[Yksi virke agentille: mitä tässä on ja milloin tämä luetaan.]"
tags: [hakusana]
status: draft
stale_after: [YYYY-MM-DD; jätä rivi pois, jos päivää ei tiedetä]
sources:
  - resource: "[polku tai osoite alkuperäiseen ohjeeseen; jos vain nimi tiedetään: nimi ja (polku ei tiedossa)]"
    title: "[nimi]"
generated:
  by: "process:write-for-agents"
  at: "[päivämäärä ja aika, jos tiedossa; muuten jätä pois]"
x-company-id: "[CO-xx / OF-xx / FN-xx-xx; jätä rivi pois, jos tunnistetta ei ole annettu]"
x-company-owner: "[vastuuhenkilö roolina]"
x-company-version: "0.1"
x-company-applies_to: [all]   # tai lista toiminnoista, aina lista
x-company-confidentiality: internal
---

# [Nimi]

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen.*

## Periaate

[1–2 virkettä. Agentti palaa tähän, kun mikään sääntö ei sovi tilanteeseen.]

## Säännöt

- [käskymuotoinen sääntö, jonka noudattamisen voi tarkistaa]

## Käyttötilanteet

[Vain jos sääntö eroaa käyttötilanteittain: suora, välillinen, sisäinen, agenttien välinen.]

## Esimerkit

| Tilanne | Hyvä | Huono |
|---|---|---|

## Rajat

- [mitä agentti ei tee koskaan]
- [rajat, jotka on asetettava myös järjestelmään, merkitään: *(asetettava myös järjestelmään)*]

## Kun et tiedä

[kenelle siirretään ja milloin "en tiedä" on oikea vastaus]
```

## Part 2: change report

```markdown
## Muutosraportti

| Kohta alkuperäisessä | Mitä tein | Miksi | Lähde |
|---|---|---|---|
| "…" | täsmensin / siirsin pois / säilytin / merkitsin | … | alkuperäinen / vastuuhenkilö [pvm] |

**Siirretty pois tiedostosta:** [järjestelmän tieto, agentin oma tehtävä]
```

## Part 3: open questions and decisions

```markdown
## Ehdotetut esimerkit

[Only examples the skill proposed. The owner accepts, changes or rejects each before it goes into the file.]

| Tilanne | Ehdotettu esimerkki | Hyvä vai huono | Vastuuhenkilön päätös |
|---|---|---|---|
| … | … | … | hyväksytty / muutettu / hylätty / avoin |

## Seuraavaksi

- **Valmistui:** [mitä tässä työssä saatiin valmiiksi]
- **Auki:** [tärkeimmät avoimet asiat]
- **Seuraavan päätöksen tekee:** [rooli]
- **Päivitettävä tiedosto:** [polku tai "ei tiedostoa"]
- **Seuraava askel:** [yksi konkreettinen asia ja tarvittaessa skilli, jolla sen voi tehdä]

## Avoimet kysymykset

1. [mitä ei tiedetty, esim. puuttuva alkuperäinen taulukko tai kohdetiedosto]

### Päätökset vastuuhenkilölle

1. [kysymys] · Miksi sillä on väliä: … · Päättää: [rooli]

```

Rules:
- Part 1 never contains a rule without a source. A rule from an owner's decision carries a footnote with the decision and date.
- Part 1 contains only examples the owner gave or accepted.
- If an answer was not given, the rule is not written. It appears in Part 3.
- Never leave a heading empty in Part 1: write "Avoin: odottaa vastuuhenkilön päätöstä" (Part 3 is not saved with the file).
