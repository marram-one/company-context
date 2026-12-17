# Output template · agent-intake

Always use this structure. Write headings and content in the user's language; Finnish headings below.

```markdown
# [Agentin nimi] · käyttöönotto · [päivämäärä]

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen.*

## Seitsemän kysymystä

| # | Kysymys | Vastaus | Lähde |
|---|---|---|---|
| 1 | Käyttötilanne | suora / välillinen / sisäinen / agenttien välinen | käyttäjä / rekisteri / ohje |
| 2 | Mitä yhteisiä tiedostoja se lukee, kansiosta vai kopiona | … | … |
| 3 | Mitä se saa luvata ja mitä ei | … | … |
| 4 | Milloin se siirtää ihmiselle ja kenelle, saako vastata "en tiedä" | … | … |
| 5 | Vastuuhenkilö ja ensimmäisen kuukauden tarkistaja | [rooli / PUUTTUU / ei tiedossa] | … |
| 6 | Mitä sen ohjeessa kuuluu kansioon | ks. siirtolista | … |
| 7 | Mitkä rajat on asetettu järjestelmään | … / vain ohjeessa / ei tiedossa | … |

## Siirtolista

| Virke nykyisessä ohjeessa | Luokka | Kohdetiedosto | Onko jo kansiossa | Poistetaan agentin ohjeesta, kun | Huomio |
|---|---|---|---|---|---|
| "…" (tai 1a, 1b) | agentin oma / yhteinen linjaus / järjestelmän tieto | [polku tai –; "ehdotettu", jos kartta ei vahvista] | kyllä / ei / ristiriidassa / ei tiedossa | [yhteinen linjaus: tiedosto hyväksytty, agentti lukee sen ja testattu; muuten –] | … |

## Työohje (luonnos)

[If the owner is missing: write "Ei valmis: vastuuhenkilö puuttuu" and stop the work instruction here.]

    # [Agentin nimi] · työohje

    Vastuuhenkilö: [rooli] · Käyttötilanne: [arvo] · Versio 0.1 (luonnos)

    ## Tehtävä
    [Mitä agentti tekee, mitä se saa syötteenä ja kuka tarkistaa tuotoksen.]

    ## Lue ennen jokaista tehtävää
    [only if the folder exists and the agent can read it:] company-context/00-START-HERE.md ja kartan mukaan:
    [otherwise:] Kansiota ei vielä lueta. Yhteiset säännöt pysyvät tässä merkinnällä "siirtyy kansioon".
    - [tiedostot, joita tehtävä tarvitsee; "(ehdotettu)", jos kartta ei vahvista nimeä]
    - [säännöt, jotka odottavat siirtoa kansioon, pysyvät tässä merkinnällä "siirtyy kansioon"]

    ## Työkalut ja sallitut toimenpiteet
    - [mitä järjestelmiä se lukee ja mitä se saa niissä tehdä; vain käyttäjän antamat]

    ## Työnkulku ja tuotos
    1. [vaiheet ja päätöspisteet nykyisestä ohjeesta tai käyttäjältä]
    - Tuotos: [muoto ja mitä siinä on aina]
    - Kerro jokaisessa tuotoksessa, mihin tiedostoon ja kohtaan johtopäätös perustuu.

    ## Et saa
    - [rajat, jotka koskevat vain tätä agenttia; jos niitä ei ole: "Ei agentin omia rajoja. Yhteiset rajat: [tiedosto]."]

    ## Siirrä ihmiselle, kun
    - [tilanne ja kenelle, vain jos käyttäjä nimesi]
    - [vain jos kysymys 4 sallii:] Et ole varma. "En tiedä" on hyväksytty vastaus.

    ## Ristiriidat
    [jos kansiossa on aloitustiedosto:] Jos ohjeet ovat ristiriidassa, noudata yrityksen tasoa ja kerro ristiriidasta [kenelle].
    [muuten:] Ei kansiota annettu. Lisää, kun aloitustiedosto on olemassa.

## Valmius

**Tila:** luonnos / valmis tarkistettavaksi / ei valmis käyttöönottoon

| Edellytys | Tilanne |
|---|---|
| Vastuuhenkilö | [rooli / PUUTTUU] |
| Agentti pääsee lukemaan yhteiset tiedostot | vahvistettu / ei vahvistettu |
| Mitä saa luvata | määritelty / puuttuu |
| Järjestelmään asetetut rajat | vahvistettu / vain ohjeessa / ei tiedossa |
| shared-context-test ajettu | kyllä / ei |

*Käyttöönotosta päättää vastuuhenkilö. Tämä luonnos ei hyväksy agenttia käyttöön.*

## Rekisterin rivi

| ID | Agentti | Tila | Tehtävä | Käyttötilanne | Rakentaja | Vastuuhenkilö | Työohje on | Lukee | Kansio vai kopio | Mainitsi |
|---|---|---|---|---|---|---|---|---|---|---|

## Seuraavaksi

- **Valmistui:** [mitä tässä työssä saatiin valmiiksi]
- **Auki:** [tärkeimmät avoimet asiat]
- **Seuraavan päätöksen tekee:** [rooli]
- **Päivitettävä tiedosto:** [polku tai "ei tiedostoa"]
- **Seuraava askel:** [yksi konkreettinen asia ja tarvittaessa skilli, jolla sen voi tehdä]

## Avoimet kysymykset

1. [Vastuuhenkilö puuttuu, if so: always first]
2. …
```
