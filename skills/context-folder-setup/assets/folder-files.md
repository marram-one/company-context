# Folder files · context-folder-setup

Texts for the files the skill creates. They follow the open template (github.com/marram-one/company-context) and OKF v0.3. Write them in the user's language; the Finnish texts below are used with Finnish users and translated otherwise. Replace everything in [square brackets]. Leave out a line whose value is unknown; never save a placeholder date. Include rule lines only for files that exist in this company's folder.

Every file a skill creates is a draft. Agents do not use draft files, so the folder is not in use until owners approve files (see references/approval.md).

## Header for every file except README.md, index.md and log.md

```yaml
---
type: [Policy / Playbook / Reference / Register / Guide]
title: "[nimi]"
description: "[yksi virke agentille: mitä tässä on ja milloin tämä luetaan]"
tags: [hakusana]
status: draft
generated:
  by: "process:context-folder-setup"
  at: "[todellinen aikaleima; jätä rivi pois, jos ei tiedossa]"
x-company-id: "[tunniste]"
x-company-owner: "[rooli tai PUUTTUU]"
x-company-version: "0.1"
x-company-applies_to: [all]
x-company-confidentiality: internal
---
```

## README.md (root, for people)

```markdown
# Yhteinen konteksti · ohje ihmiselle

Tämä kansio on [yrityksen] yhteinen konteksti sen tekoälyagenteille. Agentit eivät lue tätä tiedostoa. Agentti aloittaa tiedostosta 00-START-HERE.md.

Kansio on tehty Marramin avoimesta pohjasta (github.com/marram-one/company-context, CC BY 4.0) skillillä context-folder-setup [päivämäärä]. Kaikki tiedostot ovat luonnoksia. Agentit eivät käytä luonnoksia, joten kansio ei ole käytössä ennen kuin vastuuhenkilöt hyväksyvät tiedostot.

## Näin jatkat

1. Jokainen vastuuhenkilö kirjoittaa oman tiedostonsa sisällön (skilli write-for-agents auttaa).
2. Vastuuhenkilö hyväksyy tiedoston: tila hyväksytyksi otsakkeeseen ja kartalle, rivi muutoslokiin.
3. Kansion ylläpitäjä testaa agentit, jotka lukevat muuttunutta tiedostoa (skilli shared-context-test).

## Säilytys ja pääsy

Kansio asuu: [SharePoint / Google Drive / Git / muu]. Otsakkeen luottamuksellisuuskenttä ei rajaa pääsyä. Rajaa pääsy säilytyspaikan oikeuksilla, erityisesti kansioon 09-archive/, jota agentit eivät saa lukea.

## Vastuuhenkilöt ja ylläpito

[taulukko: tiedosto, vastuuhenkilö, tila (ehdotus / vahvistettu)]
Kansion ylläpitäjä: [rooli tai PUUTTUU]. Rytmi: [kun linjaus muuttuu / kerran kuukaudessa / neljännesvuosittain].
```

## index.md (root, for agents)

```markdown
---
okf_version: "0.3"
title: "[Yrityksen] yhteinen konteksti"
description: "[Yrityksen] linjaukset, lupaukset, tarjonta ja toimintojen työtavat sen tekoälyagenteille. Aloita tiedostosta 00-START-HERE.md."
license: "[yrityksen valinta, esim. proprietary]"
---

# Yhteinen konteksti

Aloita tiedostosta [00-START-HERE.md](00-START-HERE.md).

* [Aloita tästä](00-START-HERE.md) - lukujärjestys ja ristiriitasääntö
* [Kartta](00-MAP.md) - mistä mikin asia löytyy ja saako tiedostoa käyttää
* [Agenttirekisteri](00-AGENT-REGISTER.md) - yrityksen agentit ja mitä kukin lukee
* [01-company](01-company/index.md) - koko yritystä koskevat linjaukset
* [02-offering](02-offering/index.md) - tuotteet, palvelut ja ehdot
* [03-functions](03-functions/index.md) - toimintojen työtavat
* [08-sources](08-sources/index.md) - käsikirjat ja muut isot aineistot
```

## index.md (every subfolder except 09-archive, no header)

```markdown
# [kansion nimi]

[Yksi virke: mitä tässä kansiossa on.]

* [Tiedoston nimi](tiedosto.md) - [mitä siinä on]
```

## README.md (every subfolder, for people)

```markdown
# [kansion nimi] · ohje ihmiselle

Agentit eivät lue tätä tiedostoa. Agentti löytää kansion tiedostot index.md-tiedostosta.

**Mitä tähän kansioon kuuluu:** [yksi tai kaksi virkettä pohjan mukaan]
**Ei kuulu tänne:** [mitä kuuluu muualle]
```

## log.md (root, no header)

```markdown
# Muutosloki

Uusin ylimpänä. Yksi rivi jokaisesta muutoksesta: tiedosto, versio, mitä muuttui ja kuka hyväksyi.

## [VVVV-KK-PP]

- Kansion runko tehty pohjasta skillillä context-folder-setup. Kaikki tiedostot luonnoksia. Ei vielä hyväksytty.
```

## 00-START-HERE.md (type Guide, ID ROOT-01, owner folder maintainer)

```markdown
# Aloita tästä

Tämä kansio on yrityksen yhteinen konteksti agenteille. Lue tämä tiedosto ennen jokaista tehtävää.

## Lukujärjestys

1. Tämä tiedosto.
2. 00-MAP.md. Valitse sieltä tiedostot, joita tehtäväsi tarvitsee.
3. Vain kartassa mainitut tiedostot. Älä käytä muita tiedostoja, vaikka löytäisit ne.

## Mikä on voimassa ristiriidassa

- Oma työohjeesi päättää, mitä saat tehdä. Tämä kansio kertoo, mikä on totta.
- Yrityksen taso (01-company/, 02-offering/) on voimassa ennen toimintojen tasoa (03-functions/).
- Hyväksytty tiedosto on voimassa ennen lähdeaineistoa (08-sources/).
- Jos kaksi hyväksyttyä tiedostoa on ristiriidassa, älä valitse itse. Kerro ristiriidasta ihmiselle ja nimeä molemmat tiedostot.

## Tiedoston tila

| status | Mitä teet |
|---|---|
| stable | Käytä. |
| draft | Älä käytä. |
| deprecated | Älä käytä. Käytä tiedostoa, joka on kentässä superseded_by. |

Jos stale_after-päivä on ohi, kerro vastauksessasi, että tieto voi olla vanhentunut.

## Rajat, jotka koskevat jokaista tehtävää

- [Only lines for files that exist:] Lupaa vain sitä, minkä 01-company/promises.md sallii. · Pysy 01-company/authority-limits.md:n rajoissa. · Käsittele henkilötietoja 01-company/data-handling.md:n mukaan. · Älä luovuta 01-company/export-control.md:n rajoittamia tietoja ilman tarkistusta.
- "En tiedä" on hyväksytty vastaus. Siirrä asia ihmiselle [01-company/escalation.md:n mukaan].
- Älä lue kansiota 09-archive/.

## Kun tieto puuttuu

Älä keksi sitä. Kerro, mitä puuttui ja mistä tiedostosta sen olisi pitänyt löytyä.
```

## 00-MAP.md (type Reference, ID ROOT-02, owner folder maintainer)

```markdown
# Kartta

Lue vain tässä mainittuja tiedostoja. Käytä vain tiedostoja, joiden tila on hyväksytty.

## Yritys

| Kun tarvitset | Lue | Tila |
|---|---|---|
| [tarve] | [01-company/tiedosto.md](01-company/tiedosto.md) | luonnos, älä käytä |

[Sama taulukko osioille Tarjonta, Toiminnot ja Lähdeaineisto.]
```

## 00-AGENT-REGISTER.md (type Register, ID ROOT-03, owner folder maintainer)

If an agent register (from `agent-inventory`) was given, put its table here unchanged. Otherwise:

```markdown
# Agenttirekisteri

Kaikki tekoälyt, jotka tekevät yrityksessä työtä. Täytä skillillä agent-inventory.

| ID | Agentti | Tila | Tehtävä | Käyttötilanne | Rakentaja | Vastuuhenkilö | Työohje on | Lukee | Kansio vai kopio | Mainitsi |
|---|---|---|---|---|---|---|---|---|---|---|
```

## Content files (01-company, 02-offering, 03-functions playbooks)

Header, then:

```markdown
# [nimi]

**Mitä varten:** [yksi virke pohjan mukaan]
**Kootaan lähteestä:** [olemassa oleva ohje tai "haastattelu"]
**Vastuuhenkilö:** [rooli] ([ehdotus / vahvistettu])

*Jatka tästä. Sisällön kirjoittaa vastuuhenkilö (skilli write-for-agents).*
```

## 08-sources/ and 09-archive/

08-sources gets index.md and README.md only. 09-archive gets README.md only ("Vanhat versiot. Agentit eivät lue tätä kansiota. Rajaa pääsy säilytyspaikan oikeuksilla.").
