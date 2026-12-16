# Open Knowledge Format tässä pohjassa

Kansio `company-context/` on Open Knowledge Format -paketti (OKF, versio 0.3). Tämä tiedosto kertoo, mikä OKF on, miten pohja sitä noudattaa ja missä pohja tekee omia ratkaisujaan.

## Mikä OKF on

Google Cloud julkaisi Open Knowledge Formatin kesäkuussa 2026 avoimeksi määrittelyksi tiedolle, jota agentit lukevat. Ajatus on yksinkertainen: tieto on kansio tavallisia Markdown-tiedostoja, ja jokaisen tiedoston alussa on YAML-otsake. Kansio on ihmisen luettavissa ilman erityistä työkalua, ja minkä tahansa toimittajan agentti voi lukea sitä ilman käännöstä.

Määrittely ei kerro, mitä tiedostoissa pitää lukea. Se määrittää vain muodon: mitä tiedostonimiä varataan, mikä kenttä on pakollinen ja miten tiedostot viittaavat toisiinsa. Sisältö on yrityksen oma.

Versio 0.3 julkaistiin marraskuussa 2026, ja määrittely siirtyi samalla omaan GitHub-organisaatioonsa `open-knowledge-format/open-knowledge-format`. Määrittely on versiossa 0.x, joten se voi vielä muuttua. Tarkista uusin versio määrittelyn reposta ennen kuin rakennat omaa työkalua sen varaan.

## Mitä OKF vaatii ja miten pohja sen tekee

| OKF:n sääntö | Pohjassa |
|---|---|
| Paketti on kansio Markdown-tiedostoja | `company-context/` |
| Jokaisessa käsitetiedostossa on otsake, jossa on kenttä `type` | Kaikissa tiedostoissa paitsi `README.md`, `index.md` ja `log.md` |
| `index.md` on varattu kansion sisällysluettelolle | Jokaisessa kansiossa, jota agentit lukevat. Arkistossa ei ole, koska agentit eivät lue sitä. |
| Juuren `index.md`:ssä on `okf_version` | [company-context/index.md](../company-context/index.md): `okf_version: "0.3"`, `title`, `description` ja `license` |
| `log.md` on varattu muutoslokille, otsikot päivämäärinä uusin ensin, ei otsaketta | [company-context/log.md](../company-context/log.md) |
| Tiedostot ilman otsaketta eivät ole käsitteitä, mutta ne saavat olla paketissa | Kansioiden `README.md`-tiedostot ovat ohjeita ihmisille |
| Linkki, joka alkaa `/`-merkillä, luetaan paketin juuresta. Muut linkit luetaan tiedoston omasta kansiosta. | Otsakkeiden `sources`- ja `superseded_by`-kentät käyttävät `/`-alkuisia polkuja. Tekstin linkit ovat suhteellisia, jotta ne toimivat myös GitHubissa. |
| Päivämäärät RFC 3339 -muodossa. Pelkkä päivä on sallittu ja tarkoittaa päivän alkua UTC-aikaa. | Tarkistus- ja voimaantulopäivät ovat pelkkiä päiviä (VVVV-KK-PP). Kirjoitus- ja hyväksyntäajoissa on kellonaika ja aikavyöhyke, koska agentti vertaa niitä keskenään. |

## Kentät

OKF:n kentät:

| Kenttä | OKF | Pohjassa |
|---|---|---|
| `type` | Pakollinen | Policy, Playbook, Reference, Register, Guide, Example, Source |
| `title`, `description`, `tags` | Suositeltu | Kaikissa tiedostoissa. `description` on kirjoitettu agentille: mitä tiedostossa on ja milloin se luetaan. |
| `status` | Vapaaehtoinen | `draft`, `stable` tai `deprecated` |
| `superseded_by` | Vapaaehtoinen, uusi versiossa 0.3 | Korvatuissa tiedostoissa |
| `stale_after` | Vapaaehtoinen | Tarkistuspäivä |
| `sources` | Vapaaehtoinen | Lähteet, joista sisältö on koottu |
| `generated` | Vapaaehtoinen | Kuka kirjoitti version ja milloin |
| `verified` | Vapaaehtoinen | Kuka hyväksyi ja milloin |

Yrityksen omat kentät ovat OKF:n sallimia laajennuksia, ja ne alkavat OKF:n suosituksen mukaisesti etuliitteellä `x-company-`: `x-company-id`, `x-company-owner`, `x-company-version`, `x-company-effective`, `x-company-applies_to` ja `x-company-confidentiality`. Kenttien selitykset ovat tiedostossa [header-fields.md](header-fields.md).

## Hyväksyntä ja muutos

Versiossa 0.3 hyväksyntä (`verified`) on voimassa vain, jos se on tehty samana päivänä tai myöhemmin kuin tiedoston uusin versio (`generated`). Jos joku muuttaa hyväksyttyä tiedostoa, hyväksyntä raukeaa, kunnes ihminen hyväksyy tiedoston uudelleen. Vanhat hyväksynnät jäävät tiedostoon historiaksi.

Sama sääntö on laatujärjestelmissä: muutettu ohje on hyväksyttävä uudelleen. OKF:ssä se näkyy suoraan otsakkeesta, ja agentti voi kertoa, että tiedostoa on muutettu hyväksynnän jälkeen.

Hyväksyjä merkitään muodossa `human:rooli`. OKF tuntee myös muodot `team:`, `process:` ja agentin nimen versioineen, mutta vain `human:`-hyväksyntä tarkoittaa, että ihminen on tarkistanut sisällön.

## Pohjan omat ratkaisut

**Kartta index.md:n lisäksi.** OKF:n `index.md` luettelee kansion tiedostot. Pohjassa on lisäksi [00-MAP.md](../company-context/00-MAP.md), joka on järjestetty sen mukaan, mitä agentti tarvitsee, ja kertoo tiedostojen tilan. Agentti, joka tuntee OKF:n, voi käyttää kumpaa tahansa.

**Omien kenttien etuliite.** OKF suosittelee, että omat kentät nimetään muodossa `x-tuottaja-nimi`, koska tulevat versiot eivät määrittele `x-`-alkuisia kenttiä. Pohjassa etuliite on `x-company-`. Sen voi korvata yrityksen lyhyellä nimellä.

**Kuvaus yhtenä virkkeenä ja hyväksyntä kellonaikoineen.** Pohja noudattaa OKF:n suosituksia: `description` on yksi virke, ja `generated.at`- ja `verified.at`-kentissä on päivämäärä, kellonaika ja aikavyöhyke, koska agentti vertaa niitä keskenään.

**Aloitustiedosto.** `00-START-HERE.md` ei ole OKF:n käsite. Se on pohjan tapa kertoa agentille, miten kansiota luetaan, ja se on tavallinen OKF-tiedosto (`type: Guide`).

## Kansion tarkistaminen

OKF:lle on tehty avoimen lähdekoodin validaattoreita, jotka tarkistavat, että jokaisessa tiedostossa on otsake ja `type`, varatut tiedostot ovat oikeassa muodossa ja linkit toimivat. Validaattori lukee juuren `index.md`:stä, minkä version sääntöjä se käyttää. Hae validaattori määrittelyn reposta tai paketinhallinnasta hakusanalla OKF.

Validointi tarkistaa muodon, ei sisältöä. Se ei kerro, onko lupaus oikein tai onko hinta ajan tasalla.

## Lähteet

- Määrittely: github.com/open-knowledge-format/open-knowledge-format
- Annotoitu opas ja versioiden muutokset: okf.md
- Google Cloud: Introducing the Open Knowledge Format, 12.6.2026
