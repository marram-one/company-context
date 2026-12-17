# Worked example · context-folder-setup

Fictional company: an HVAC service company of eight people (Finnish: talotekniikkayritys). Functions: installation and service, remote monitoring, customer service. Almost nothing is written down. Shortened.

## Conversation (excerpt)

**User:** Rakennetaan meille kontekstikansio pohjasta. Meitä on kahdeksan.

**Skill:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Kolme kysymystä aluksi: missä toiminnoissa tekoäly tekee tai tulee tekemään työtä, mitä kirjallisia ohjeita teillä on jo ihmisille, ja missä yrityksen tiedostot ovat?

**User:** Asennus ja huolto, etävalvonta ja asiakaspalvelu. Ohjeita ei oikeastaan ole, kaikki on huoltopäällikön päässä. Tiedostot ovat SharePointissa.

**Skill:** Onko teillä tuotteita tai teknisiä tietoja, joita koskevat vientirajoitukset? Pienelle yritykselle ehdotan yrityskansioon ydinjoukon: sanasto, äänensävy, lupaukset, valtuudet, ihmiselle siirtäminen ja tiedonkäsittely. Arvot ja laatuvaatimukset voi lisätä myöhemmin. Myynnille ja hankinnalle en tee omia kansioita. Sopiiko?

**User:** Ei vientirajoituksia. Ydinjoukko riittää, mutta laatuvaatimukset mukaan.

## Result (excerpt)

```markdown
# Kontekstikansio · talotekniikkayritys, 8 henkeä · runko

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen. 16.12.2026. Pohja: github.com/marram-one/company-context (CC BY 4.0). Kansio asuu: SharePoint.*

**Kansio ladattavana:** company-context.zip, 33 tiedostoa. Siirrä kansio itse SharePointiin. Kansio ei ole käytössä, ennen kuin vastuuhenkilöt hyväksyvät tiedostot. Rajaa pääsy kansioon 09-archive/ SharePointin oikeuksilla.

## Kansiopuu

company-context/
├── README.md
├── index.md
├── log.md
├── 00-START-HERE.md
├── 00-MAP.md
├── 00-AGENT-REGISTER.md
├── 01-company/   glossary, tone-of-voice, promises, authority-limits,
│                 escalation, data-handling, quality-requirements
├── 02-offering/  products-and-services, prices-and-terms
├── 03-functions/
│   ├── installation-and-service/   (FN-IS)
│   ├── remote-monitoring/          (FN-RM)
│   └── customer-service/           (FN-CS)
│       (jokaisessa playbook.md, index.md ja README.md)
├── 08-sources/
└── 09-archive/

## Vastuuhenkilöt

| Tiedosto | Vastuuhenkilö | Tila | Missä asia on nyt ihmisille |
|---|---|---|---|
| promises.md | toimitusjohtaja | vahvistettu | haastattelu |
| quality-requirements.md | huoltopäällikkö | vahvistettu | haastattelu |
| remote-monitoring/playbook.md | huoltopäällikkö | ehdotus | haastattelu |
| tone-of-voice.md | toimitusjohtaja | ehdotus | haastattelu |

## Päätökset, jotka teit

- export-control.md jätettiin pois, koska yrityksellä ei ole vientirajoitettuja tuotteita.
- Yrityskansioon tuli ydinjoukko ja laatuvaatimukset. values.md jätettiin myöhemmäksi.
- Toimintokansiot: installation-and-service (FN-IS), remote-monitoring (FN-RM), customer-service (FN-CS).
- Toimitusjohtaja ja huoltopäällikkö hoitavat useampaa roolia. Kansion ylläpitäjä on toimistopäällikkö, ja kuukausikatsaus pidetään osana viikkopalaveria kerran kuussa.

## Seuraavaksi

- **Valmistui:** kansion runko tiedostoina, vastuuhenkilöt ehdotettuina ja kartta.
- **Auki:** kahden tiedoston vastuuhenkilö on ehdotus.
- **Seuraavan päätöksen tekee:** toimitusjohtaja (vastuuhenkilöiden vahvistus).
- **Päivitettävä tiedosto:** 01-company/promises.md ensimmäisenä.
- **Seuraava askel:** toimitusjohtaja kirjoittaa lupaukset skillillä write-for-agents ja hyväksyy tiedoston: tila hyväksytyksi otsakkeeseen ja kartalle, rivi muutoslokiin.

## Avoimet kysymykset

1. Kuka päättää etävalvonnan hälytysten rajoista, jos huoltopäällikkö on lomalla?
2. Vahvistatko oletukset x-company-confidentiality: internal ja x-company-applies_to: [all] kaikille tiedostoille?
```
