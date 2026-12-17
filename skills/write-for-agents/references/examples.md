# Worked example · write-for-agents

Fictional company from the book: a measuring-instrument maker. The marketing director brings a paragraph of the brand guide. The conversation is in Finnish, shortened.

## Input

> "Kirjoitamme selkeästi ja ystävällisesti. Emme lupaa liikoja."

Owner: marketing director. Target file: `01-company/tone-of-voice.md`. Use situations: direct and indirect.

## Marks shown to the owner

| Kohta | Kompastus | Kysymys |
|---|---|---|
| "selkeästi" | määrittelemätön sana | Mitä selkeys tarkoittaa käytännössä: virkkeiden pituus, ammattisanat? |
| "ystävällisesti" | määrittelemätön sana | Sinutellaanko vai teititelläänkö? Anna kolme hyvää ja kolme huonoa esimerkkiä. |
| "Emme lupaa liikoja." | vetoaminen harkintaan | Mitä ei saa luvata? Viittaus promises.md:hen riittää, jos se on olemassa. |
| (puuttuu) | ei sääntöä ihmiselle siirtämisestä | Mitä agentti tekee vihaisen asiakkaan kanssa, ja kenelle se siirtää? |

## Owner's answers (complete)

"Sinutellaan, paitsi jos asiakas teitittelee. Virkkeet lyhyitä, ei ammattislangia ilman selitystä. Vihainen asiakas siirretään asiakaspalvelupäällikölle." The owner did not give examples or say whether internal tone differs.

## Result (Part 1, excerpt)

```markdown
# Äänensävy

*Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen.*

## Periaate

Kirjoitamme selkeästi ja ystävällisesti. ("Emme lupaa liikoja": tarkentamaton, odottaa vastuuhenkilön päätöstä.)

## Säännöt

- Sinuttele asiakasta, paitsi jos asiakas teitittelee.
- Kirjoita lyhyitä virkkeitä.
- Älä käytä ammattislangia ilman selitystä.

## Esimerkit

Avoin: odottaa vastuuhenkilön päätöstä.

## Kun et tiedä

Jos asiakas on vihainen, siirrä asia asiakaspalvelupäällikölle.
```

## Result (Part 3)

```markdown
## Avoimet kysymykset

1. Kolme hyvää ja kolme huonoa esimerkkiä puuttuvat.
2. Mitä "emme lupaa liikoja" tarkoittaa? Onko promises.md jo olemassa?

### Päätökset vastuuhenkilölle

1. Eroaako sisäinen sävy ulkoisesta? · Miksi sillä on väliä: välilliset luonnokset lähtevät usein sellaisenaan · Päättää: markkinointijohtaja
```

Every rule traces to the owner's answers. The skill wrote no examples and no promise rule, because the owner gave none.
