# Agenttien kytkeminen

## Missä kansio asuu

| Paikka | Sopii, kun | Huomioi |
|---|---|---|
| SharePoint tai OneDrive | Yritys käyttää Microsoft 365:tä | Versiohistoria valmiina. Kansion voi liittää Copilotin ja agenttien tietolähteeksi. Rajaa muokkausoikeus vastuuhenkilöille. |
| Googlen jaettu asema | Yritys käyttää Google Workspacea | Pidä jaetulla asemalla, ei kenenkään omassa Drivessa. |
| Git (GitHub, GitLab, Azure DevOps) | Muutokset halutaan hyväksyttäviksi ehdotuksina | Hyväksynnät, historia ja versioiden vertailu valmiina. Yhä useampi tekoälytyökalu lukee Git-repoa suoraan. |

Kansiota ei pidetä minkään agenttityökalun sisällä, koska silloin se vaihtuu työkalun mukana.

## Neljä tapaa kytkeä agentti

| Tapa | Milloin | Mitä tehdään |
|---|---|---|
| Tietolähde | Työkalu osaa lukea kansion tai tiedoston suoraan | Liitä kansio. Agentti lukee aina tuoreimman version. |
| Skilli | Agentti toimii työkalussa, joka tukee Agent Skills -standardia | Työohje kirjoitetaan skilliin, ja se viittaa kansioon. |
| Rajapinta (API, MCP) | Toimittajan rakentama agentti | Toimittaja kytkee agentin lukemaan kansiota. Vaadi tämä sopimuksessa. |
| Merkitty kopio | Ohjelmisto hyväksyy vain oman asetuskenttänsä | Kopio merkitään agenttirekisteriin ja päivitetään samana päivänä kuin lähde. |

## Mitä agentille kerrotaan kansiosta

Agentin työohjeeseen riittää yksi rivi: lue ensin `company-context/00-START-HERE.md`. Aloitustiedosto kertoo loput. Jos työkalu tuntee Open Knowledge Formatin, se voi lukea myös kansion `index.md`-tiedostot ja otsakkeet suoraan, katso [okf.md](okf.md).

Poista ohjelaatikot ja ohjerivit tiedostoista ennen kuin kytket agentin. Agentti osaa ohittaa ne, mutta ne vievät tilaa.

## Mistä agentti ei lue

Jos agentilla on pääsy koko tiedostojakoon, vanhat hinnastot ja luonnokset siirretään arkistoon, johon agenteilla ei ole pääsyä. Muuten kansio on vain yksi lähde muiden joukossa. Rajaus tehdään käyttöoikeuksilla, ei pelkästään ohjeella.
