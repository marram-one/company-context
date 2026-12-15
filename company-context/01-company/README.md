# 01-company · yrityksen perusta

Tämä tiedosto on ohje ihmiselle, joka rakentaa kansiota. Agentit eivät lue sitä. Agentti löytää kansion tiedostot [index.md](index.md)-tiedostosta.

## Mitä tähän kansioon kuuluu

Asiat, jotka pätevät koko yrityksessä ja koskevat jokaista agenttia riippumatta siitä, mitä agentti tekee: miten puhumme, mitä lupaamme, mitä emme tee, kuinka paljon kukin saa päättää ja milloin asia annetaan ihmiselle.

Kansio on kirjaston tärkein osa. Toimintojen pelikirjat saavat tarkentaa näitä sääntöjä mutta eivät kumota niitä. Jos myynnin pelikirja ja yrityksen lupaukset ovat ristiriidassa, lupaukset ovat voimassa, ja agentti kertoo ristiriidasta ihmiselle.

**Ei kuulu tänne.** Toimintokohtaiset työtavat kuuluvat kansioon `03-functions/`, tuotteet ja hinnat kansioon `02-offering/` ja käsikirjat kansioon `08-sources/`. Agentin oma tehtävä ja työkalut kuuluvat agentin omaan työohjeeseen eivätkä tähän kansioon.

## Ydintiedostot ja tekojärjestys

Tee tiedostot tässä järjestyksessä. Kolme ensimmäistä estävät pahimmat virheet, eli väärät lupaukset, väärät hyvitykset ja tilanteet, jotka olisi pitänyt antaa ihmiselle.

| # | Tiedosto | Mitä siinä on | Vastuuhenkilö | Työmäärä |
|---|---|---|---|---|
| 1 | [promises.md](promises.md) | Mitä saa luvata ja mitä ei | Toimitusjohtaja | Yksi palaveri myynnin ja tuen kanssa |
| 2 | [authority-limits.md](authority-limits.md) | Hyvitys-, alennus- ja poikkeusrajat | Talousjohtaja | Nykyiset rajat ovat usein jo olemassa, mutta ne pitää kirjoittaa auki |
| 3 | [escalation.md](escalation.md) | Milloin asia siirretään ihmiselle ja kenelle | Tuotetukipäällikkö, toimintojen vetäjät tarkistavat | Jokainen toiminto omalta osaltaan |
| 4 | [tone-of-voice.md](tone-of-voice.md) | Miten kirjoitamme ja puhumme | Markkinointijohtaja | Esimerkkien keruu vie eniten aikaa |
| 5 | [glossary.md](glossary.md) | Sanojen merkitykset, tuotenimet ja kielletyt ilmaukset | Markkinointijohtaja | Kasvaa koko ajan |
| 6 | [data-handling.md](data-handling.md) | Mitä tietoa saa käyttää, yhdistää ja kertoa | Tietosuojasta vastaava | Pohjana tietosuojaseloste |
| 7 | [quality-requirements.md](quality-requirements.md) | Mitä pitää aina kirjata | Laatupäällikkö | Pohjana laatukäsikirja |
| 8 | [values.md](values.md) | Mitä emme tee, vaikka se olisi kannattavaa | Toimitusjohtaja | Johtoryhmän keskustelu |
| 9 | [export-control.md](export-control.md) | Mitä teknisiä tietoja saa luovuttaa ja kenelle | Vientipäällikkö | Vain, jos yritys vie tuotteita |

## Valinnaiset tiedostot

Näitä ei ole pohjassa valmiina. Tee tiedosto, jos asia koskee yritystäsi. Käytä pohjaa [/templates/policy-template.md](../../templates/policy-template.md) ja lisää tiedosto [index.md](index.md)-tiedostoon.

| Tiedosto | Milloin tarvitaan |
|---|---|
| `company-facts.md` | Perustiedot, joita agentti kysyy usein: y-tunnus, toimipaikat, aukioloajat, laskutusosoite |
| `customers-and-segments.md` | Kun eri asiakasryhmille luvataan tai vastataan eri tavalla |
| `competitors.md` | Kun asiakkaat kysyvät kilpailijoista. Kerro, mitä kilpailijoista saa sanoa ja mitä ei |
| `safety.md` | Kun tuotteisiin liittyy turvallisuusriski, jonka tunnistaminen ei voi odottaa ihmistä |
| `regulatory.md` | Toimialan sääntely, joka rajaa vastauksia: sertifikaatit, kalibrointivaatimukset, lääkinnälliset laitteet |
| `brand-names.md` | Kun tuotenimiä, tavaramerkkejä ja kirjoitusasuja on niin paljon, että sanasto paisuu |
| `ai-use-policy.md` | Mitä agentti kertoo itsestään asiakkaalle ja milloin sen pitää sanoa olevansa tekoäly |
| `crisis-communication.md` | Mitä sanotaan, kun tuotteessa on laajempi vika tai yritys on uutisissa |

## Miten kansio pysyy ajan tasalla

- Jokaisella tiedostolla on vastuuhenkilö, joka hyväksyy muutokset. Muutoksen voi ehdottaa kuka tahansa.
- Otsakkeen `stale_after`-päivä kertoo, milloin tiedosto pitää tarkistaa. Lupaukset ja valtuusrajat tarkistetaan neljännesvuosittain, muut puolivuosittain.
- Kun tiedosto muuttuu, merkitse muutos kansion juuren [log.md](../log.md)-tiedostoon ja päivitä [kartta](../00-MAP.md), jos tiedoston tila muuttuu.
- Kun tiedostoa muutetaan, vanha hyväksyntä lakkaa olemasta voimassa. Vastuuhenkilö hyväksyy uuden version.

## Mihin kansio liittyy

- **03-functions/** tarkentaa näitä sääntöjä jokaiselle toiminnolle. Toimintojen poikkeukset kirjataan tämän kansion tiedostoihin, ja niiden vastuuhenkilö hyväksyy ne.
- **00-START-HERE.md** käskee agentin lukemaan tämän kansion ennen toimintokohtaisia ohjeita.
- **Agentin työohje** ei toista näitä sääntöjä. Se viittaa tähän kansioon.
