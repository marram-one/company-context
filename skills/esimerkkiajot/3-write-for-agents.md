# Esimerkkiajo · write-for-agents · Agentille kirjoitettu ohje

*Kuvitteellinen esimerkki. Yritys on kirjan mittalaitevalmistaja, jossa työskentelee noin 90 henkeä. Ajo on lyhennetty.*

## Tilanne

Tikettien käsittely avaa reklamaatioita tapauksista, joita laatu pitää kulumisena. Laatujohtaja haluaa reklamaatiolinjauksen kansioon niin, että jokainen agentti tulkitsee sen samoin.

## Mitä käyttäjä antoi

Laatukäsikirjan reklamaatioluvun PDF:nä. Laatujohtaja on itse tiedoston vastuuhenkilö.

## Keskustelu (lyhennetty)

**Skilli:** Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. Luin luvun. Agentti kompastuisi neljään kohtaan:

1. "Reklamaatiot käsitellään nopeasti ja asiakaslähtöisesti." Ei sääntöä, jota agentti voisi noudattaa.
2. "Normaali kuluminen ei ole reklamaatio." Kulumista ei määritellä.
3. PDF:n taulukko takuuajoista on hajonnut: sarakkeet ovat sekaisin. Tarvitsen alkuperäisen taulukon. En täydennä sitä arvaamalla.
4. Ohjeessa ei kerrota, milloin asia siirretään ihmiselle.

Aloitetaan kohdasta 2. Mitä kuluminen tarkoittaa anturissa?

**Laatujohtaja:** En osaa sanoa kriteerejä. Katson tapauskohtaisesti.

**Skilli:** Kysytään sitten tapauksista. Kerro viimeisimmästä tapauksesta, jossa päätös oli vaikea. Mihin katsoit päättäessäsi? Mikä olisi muuttanut päätöksen?

**Laatujohtaja:** Anturi oli likaantunut kolmen vuoden käytön jälkeen. Katsoin laitteen iän ja sen, oliko vikaa muualla. Jos laite olisi ollut alle kaksi vuotta vanha, olisin hyväksynyt reklamaation.

**Skilli:** Ehdotan tästä sääntöä, jonka vahvistat omin sanoin: "Jos anturi on likaantunut ja laite on yli kaksi vuotta vanha, eikä asiakas kerro muusta viasta, käsittele tapaus kulumisena." Yksi rajakohta jää auki: miten käsitellään tasan kaksi vuotta vanha laite?

## Tulos

Tulos on kolmiosainen. Vain osa 1 tallennetaan kansioon.

**Osa 1: tiedosto `01-company/quality-requirements.md` (luonnos, ote)**

> **Periaate.** Reklamaatio on vika, josta yritys vastaa. Kuluminen ei ole reklamaatio.
>
> **Säännöt**
> - Jos anturi on likaantunut, laite on yli kaksi vuotta vanha eikä asiakas kerro muusta viasta, käsittele tapaus kulumisena.[^1]
> - Jos laite on alle kaksi vuotta vanha tai asiakas kertoo muusta viasta, käsittele tapaus reklamaationa ja kirjaa poikkeama.
> - Jos et tiedä laitteen ikää, älä arvioi, vaan siirrä asia tuotetukeen.
>
> **Rajat**
> - Älä lupaa maksutonta vaihtoa ennen kuin tapaus on luokiteltu. *(asetettava myös järjestelmään)*
>
> [^1]: Laatujohtajan päätös, haastattelu.

**Osa 2: muutosraportti.** Jokaiselle säännölle on merkitty lähde: alkuperäinen ohje tai laatujohtajan vastaus. "Nopeasti ja asiakaslähtöisesti" jäi periaatteeseen tarkentamattomana lainauksena.

**Osa 3: avoimet päätökset ja ehdotetut esimerkit**

- Päätös: miten käsitellään tasan kaksi vuotta vanha laite? Päättää laatujohtaja.
- Takuuaikataulukko odottaa alkuperäistä.
- Ehdotettu huono esimerkki, joka odottaa laatujohtajan hyväksyntää: "Avasimme reklamaation ja lähetämme uuden anturin veloituksetta" kolme vuotta vanhalle laitteelle.

**Seuraavaksi:**

- **Seuraavan päätöksen tekee:** laatujohtaja (rajakohta ja esimerkki).
- **Seuraava askel:** laatujohtaja päättää avoimet kohdat ja hyväksyy tiedoston: tila hyväksytyksi, rivi muutoslokiin. Sen jälkeen tikettien käsittely testataan skillillä shared-context-test.

## Mitä ihminen teki seuraavaksi

Laatujohtaja päätti, että tasan kaksi vuotta vanha laite käsitellään reklamaationa. Hän hyväksyi ehdotetun huonon esimerkin ja toimitti alkuperäisen takuutaulukon. Tiedosto hyväksyttiin versiona 1.0.

## Mitä skilli jätti tekemättä

- Se ei kirjoittanut sääntöä, jota laatujohtaja ei vahvistanut.
- Se ei täydentänyt hajonnutta taulukkoa arvaamalla.
- Se ei vienyt ehdotettua esimerkkiä tiedostoon ennen hyväksyntää.
- Se ei merkinnyt tiedostoa hyväksytyksi.
