# Output template · context-folder-setup

Always use this structure. Write headings and content in the user's language. The Finnish headings below are used with Finnish users.

```markdown
# Kontekstikansio · [yrityksen kuvaus, esim. "mittalaitevalmistaja, noin 90 henkeä"] · runko

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen. [päivämäärä tai "päivämäärä puuttuu"]. Pohja: github.com/marram-one/company-context (CC BY 4.0). Kansio asuu: [SharePoint / Google Drive / Git / muu].*

[If built as files:] **Kansio ladattavana:** company-context.zip, [n] tiedostoa. Siirrä kansio itse säilytyspaikkaan. Kansio ei ole käytössä, ennen kuin vastuuhenkilöt hyväksyvät tiedostot. Rajaa pääsy kansioon 09-archive/ säilytyspaikan oikeuksilla.

## Kansiopuu

[tree in a code block: root files, 01-company, 02-offering, 03-functions/<the user's functions>, 08-sources, 09-archive; index.md and README.md in every folder]

## Vastuuhenkilöt

| Tiedosto | Vastuuhenkilö | Tila | Missä asia on nyt ihmisille |
|---|---|---|---|
| … | [rooli tai PUUTTUU] | ehdotus / vahvistettu | [olemassa oleva ohje tai "haastattelu"] |

## Kartta (00-MAP)

| Kun tarvitset | Lue | Tila | Kootaan lähteestä |
|---|---|---|---|
| … | [polku] | luonnos | … |

## Ylläpito

- **Kansion ylläpitäjä:** [rooli tai PUUTTUU]
- **Kun linjaus muuttuu:** …
- **Kerran kuukaudessa:** …
- **Neljännesvuosittain:** …

## Nykyiset tiedostot ja pohja

[Only if the user has an existing folder.]

| Nykyinen tiedosto | Vastaa pohjan tiedostoa | Ehdotettu otsake | Huomio |
|---|---|---|---|

**Puuttuu pohjaan verrattuna:** …

## Tiedostojen otsakkeet

[Only when files could not be created.]

[Header defaults the owner confirms: x-company-confidentiality: internal, x-company-applies_to: all. Do not write comments inside the YAML.]

[For each file: the path as a heading and its YAML header in a code block, followed by one line "Mitä varten:" and the line "*Jatka tästä. Sisällön kirjoittaa vastuuhenkilö (skilli write-for-agents).*" Existing files that already have content get the header only.]

## Päätökset, jotka teit

- [e.g. tiedostonimet englanniksi / omat nimet; export-control pois; toimintokansioiden nimet ja tunnukset (FN-XX); kansio SharePointissa]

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
- Every file's status is `draft`.
- Never fill in policy content. "Continue here" (Finnish: *Jatka tästä*) is the only body of a new file; existing files with content get the header only.
- If a file was removed from the template, say which one and why under "Päätökset, jotka teit".
