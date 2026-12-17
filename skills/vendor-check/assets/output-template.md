# Output template · vendor-check

Always use this structure. Write headings and content in the user's language; Finnish headings below.

```markdown
# Toimittajan tarkistus · [toimittaja tai tarjoukset] · [päivämäärä]

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen. Tarkistettu: [asiakirjat]. Agentin tehtävä: [tehtävä tai ei tiedossa], käyttötilanne: [arvo tai ei tiedossa]. Tämä tarkistus ei ole oikeudellista neuvontaa.*

## Kymmenen kysymystä

| # | Kysymys | Tila | Mihin perustuu | Mitä puuttuu | Mitä tämä tarkoittaa yritykselle |
|---|---|---|---|---|---|
| 1 | Mitä yhteistä kontekstia agentti tarvitsee ja mistä se lukee sen | vastattu / osittain / ei mainita / ristiriidassa | [asiakirja, kohta: "lyhyt lainaus"; tarjousteksti vai sopimusehto] | … | [esim. ohjeet jäävät toimittajalle / yrityksen hallinnassa / selvitettävä ennen käyttöönottoa] |
| 2 | Milloin muutettu linjaus on käytössä | | | | |
| 3 | Mistä näkee vastauksen lähteen | | | | |
| 4 | Saako agentin oman ohjeen nähdä | | | | |
| 5 | Saako kaiken ulos tekstinä | | | | |
| 6 | Mitä korjauksille ja muistille tapahtuu sopimuksen päättyessä | | | | |
| 7 | Kuka hyväksyy agentin lupaukset | | | | |
| 8 | Mitä agentti tekee, kun ei tiedä | | | | |
| 9 | Järjestelmään asetetut rajat ja pääsy tietoihin | | | | |
| 10 | Toimiiko, jos tekoälyalusta vaihtuu | | | | |

[With several offers: one status table (questions × offers), then for each offer a list "Mihin perustuu / Mitä puuttuu" per question.]

## Kysymykset toimittajalle

[Per vendor. Ready to send. Numbered, one question per line: non-answered items, and answered items that leave the context with the vendor.]

1. …

## Huomiot

- [Observations without ranking, e.g. "Tarjous A kuvaa viennin, tarjous B ei mainitse sitä."]

## Seuraavaksi

- **Valmistui:** [mitä tässä työssä saatiin valmiiksi]
- **Auki:** [tärkeimmät avoimet asiat]
- **Seuraavan päätöksen tekee:** [rooli]
- **Päivitettävä tiedosto:** [polku tai "ei tiedostoa"]
- **Seuraava askel:** [yksi konkreettinen asia ja tarvittaessa skilli, jolla sen voi tehdä]

## Avoimet kysymykset

1. [What the user should check internally, e.g. "Kuka meillä hyväksyy agentin lupaukset (kysymys 7)?"]
```

Rules:
- No total score, ranking, recommendation, price assessment or contract clause. The consequence column describes, it does not judge the vendor.
- Every status except "ei mainita" has a citation.
