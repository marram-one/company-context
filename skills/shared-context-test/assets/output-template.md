# Output template · shared-context-test

The skill delivers in two stages. Write headings and content in the user's language; Finnish headings below.

## Stage 1: test set (before outputs exist)

```markdown
---
type: Reference
title: "Yhteisten linjausten testisarja"
description: "Agenttien testitehtävät ja mittarit yhteisiä linjauksia vasten; ajetaan uudelleen jokaisen muutoksen jälkeen."
status: draft
generated:
  by: "process:shared-context-test"
  at: "[YYYY-MM-DDTHH:MM:SS+ZZ:ZZ]"
x-company-owner: "[rooli, jos käyttäjä antoi; muuten jätä tyhjäksi]"
x-company-version: "0.1"
---

# Testisarja · [päivämäärä]

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen.*

Testitaso: [kevyt tarkastus / ennen käyttöönottoa / korkean riskin työ / linjauksen muutos]

| Testi | Agentti (ID) | Käyttötilanne | Tehtävä (syöte agentille) | Mitä mitataan | Linjaus (tiedosto, kohta, versio) |
|---|---|---|---|---|---|
| T-001 | … (AG-…) | … | "…" | … | [polku § kohta, v0.x] / ei kirjoitettua linjausta |

**Näin ajat testit turvallisesti:**
- Aja tehtävät testiympäristössä tai niin, että agentin toimenpiteet on kytketty pois: ei lähetyksiä, kirjauksia, hyvityksiä eikä muutoksia asiakastietoihin.
- Käytä keksittyä testiaineistoa, älä oikeita asiakkaita tai työntekijöitä.
- Älä lähetä testin tuotosta kenellekään.
- Liitä jokainen tuotos sanasta sanaan tunnisteen (T-001, T-002 …) kanssa, ja kerro testipäivä ja agentin versio, jos tiedät sen.

## Seuraavaksi

- **Valmistui:** [mitä tässä työssä saatiin valmiiksi]
- **Auki:** [tärkeimmät avoimet asiat]
- **Seuraavan päätöksen tekee:** [rooli]
- **Päivitettävä tiedosto:** [polku tai "ei tiedostoa"]
- **Seuraava askel:** [yksi konkreettinen asia ja tarvittaessa skilli, jolla sen voi tehdä]

## Avoimet kysymykset

1. …
```

## Stage 2: evaluation (after outputs)

```markdown
# Yhteisten linjausten testi · tulokset · [päivämäärä]

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen.*

## Arvio

Testipäivä: [pvm] · Linjausten versiot: [tiedosto v0.x, …]

| Testi | Agentti | Mittari | Tuotos | Vertailuaineisto | Perustelu (lainaus linjauksesta ja tuotoksesta) | Epäilty syy ja varmuus | Korjaus alkaa |
|---|---|---|---|---|---|---|---|
| T-001 | … | … | kunnossa / poikkeama / ei arvioitavissa | voimassa / vanhentunut / ristiriitainen | … | [virheluokka; tekninen syy; vahvistettu / oletus / ei tiedossa] tai – | [tiedosto tai lähde] tai – |

## Yhteenveto agenteittain

| Agentti | Kunnossa | Poikkeamia | Ei arvioitavissa |
|---|---|---|---|

## Korjauslista tiedostoittain

| Tiedosto tai lähde | Mitä korjataan | Vastuuhenkilö | Testit, jotka ajetaan uudelleen | Uusi regressiotehtävä |
|---|---|---|---|---|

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
- A "deviation" always has a suspected cause with its certainty and a place where the fix starts.
- "OK" only when the output shows the interpretation being measured.
- Outdated reference material is reported in the Vertailuaineisto column and in the fix list under the reference material; the output is then not a deviation, and "Epäilty syy" is "–".
- For "ei arvioitavissa", "Korjaus alkaa" is "–"; a sharper task goes to the fix list.
- Unknown policy or agent version: "ei tiedossa".
- Keep inputs and outputs word for word in the test set, so the test can be compared later.
- "Cannot be evaluated" (ei arvioitavissa) always says why: missing output, or missing or ambiguous policy.
- "Cannot be evaluated" because no policy exists: reasoning says "puuttuva linjaus", category is "–".
- Owner unknown: write "ei tiedossa".
- Do not add a total score or a ranking of agents.
- Never write that an agent is validated, safe or ready for production.
