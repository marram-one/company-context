# Testiraportti · company-context-skills 1.0 · 16.12.2026

Tämä raportti kertoo, miten kuusi skilliä testattiin ja mitä testaus jätti tekemättä.

## Miten testattiin

1. **Testitapaukset ensin.** Kirjoitin 18 testitapausta, kolme jokaiselle skillille, ennen kuin kirjoitin yhtään skilliä (ks. tämän kansion muut tiedostot).
2. **Koneellinen tarkistus.** Skripti `tools/package.py` tarkistaa Agent Skills -määrittelyn säännöt:
   - otsakkeen kentät
   - name-kentän muoto ja vastaavuus kansion nimeen
   - kuvauksen pituus
   - SKILL.md:n rivimäärä
   - suhteelliset viittaukset yhden tason syvyydellä
   - että skillissä ei ole skriptejä
   - Marramin standardin kentät ja kieltosanat

   Ensimmäinen ajo löysi oikean virheen: kuvaukset sisälsivät kaksoispisteitä ilman lainausmerkkejä, jolloin YAML ei kelvannut. Virallista `skills-ref`-tarkistinta en voinut asentaa, koska asennus estettiin tässä ympäristössä. Skripti tarkistaa samat määrittelyn säännöt.
3. **Riippumaton testaus, kierros 1.** Kaksi testaajaa (Claude Sonnet, pienempi malli kuin kirjoittajalla) ajoi kaikki 18 tapausta. Kumpikin pelasi skillin ja käyttäjän, joka vastaa vain syötteen tiedoilla. Testaajat löysivät noin 60 puutetta. Tärkeimmät:
   - Tulos-osio puuttui.
   - Luonnosmerkintä puuttui.
   - "Vastuuhenkilö puuttuu" ja "ei tiedossa" sekoittuivat.
   - Pienen yrityksen kansio jäi liian isoksi.
   - Olemassa olevalle kansiolle ei ollut paikkaa tuloksessa.
   - Regressiotehtäviä ei pyydetty.
   - Write-for-agentsin esimerkki keksi sääntöjä, joita vastuuhenkilö ei antanut.
   - Agent-intaken pohjassa oli valmiiksi kirjoitettuja päätöksiä.

   Kaikki puutteet korjattiin.
4. **Kierros 2.** Kolmas testaaja ajoi uudelleen kymmenen tapausta, joissa oli ollut hylättyjä kohtia. Jäljelle jäi 11 pientä puutetta, ja ne korjattiin. Kolmen testitapauksen syötteestä puuttui tieto, jota odotettu tulos vaati, joten syötteitä täydennettiin.

## Mitä ei vielä testattu

- **ChatGPT ja Microsoft Copilot.** Skillejä ei ole ladattu niihin. Tämä on tehtävä ennen julkaisua sillä tilillä, jolla niihin on pääsy.
- **Oikea käyttäjä.** Skillejä ei ole kokeiltu oikealla käyttäjällä oikeassa keskustelussa. Testaajat simuloivat käyttäjän.
- **Kolmas testikierros** korjausten jälkeen jäi tekemättä. Viimeiset korjaukset olivat sanamuotoja ja pohjien yksityiskohtia.
