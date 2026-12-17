# The ten questions (Marram checklist, book chapter 14)

Use the Finnish wording with Finnish users.

| # | English | Finnish (book) | What counts as answered |
|---|---|---|---|
| 1 | What shared context does the agent need, and does it read it from our folder or copy it into your system? | Mitä yhteistä kontekstia agentti tarvitsee, ja lukeeko se sen meidän kansiostamme vai kopioiko se sen teidän järjestelmäänne? | The documents say which shared context the agent needs (policies, terms, tone, limits), where it is stored, and whether the agent can read it from the company's own source. Only one of these is "partly". |
| 2 | When we change a policy, when does the agent start following the new version? | Kun muutamme linjausta, milloin agentti alkaa noudattaa uutta versiota? | A mechanism and a time, not "on request" |
| 3 | How can we see which instruction and source an answer was based on? | Mistä näemme, mihin ohjeeseen ja lähteeseen agentti perusti tietyn vastauksen? | Source citations or logs available to the company |
| 4 | What is in the agent's own instructions, and may we see them? | Mitä agentin omassa ohjeessa on, ja saammeko nähdä sen? | The company can read the full instructions |
| 5 | Can we get everything out as plain text: instructions, examples and corrections made during use? | Saammeko kaiken ulos tavallisena tekstinä, eli ohjeet, esimerkit ja käytön aikana tehdyt korjaukset? | Export named, with format and scope |
| 6 | What happens to corrections, examples and data stored in the agent's memory when the contract ends? | Mitä tapahtuu käytön aikana tehdyille korjauksille, esimerkeille ja agentin muistiin tallentuneille tiedoille, kun sopimus päättyy? | Handover or non-handover stated (and deletion, if stated). A clear "not handed over" is answered; missing deletion goes into "Mitä puuttuu". |
| 7 | Who at our company approves what the agent may promise before it goes live? | Kuka meillä hyväksyy, mitä agentti saa luvata, ennen kuin se otetaan käyttöön? | An approval step owned by the company |
| 8 | What does the agent do when it does not know the answer? | Mitä agentti tekee, kun se ei tiedä vastausta? | Handover or "I don't know" behaviour described |
| 9 | Which limits are set in the system and not only in the instructions, and which data can the agent access? | Mitkä rajat on asetettu järjestelmään eikä vain ohjeeseen, ja mihin tietoihin agentilla on pääsy? | Enforced limits and access scope described |
| 10 | Does this work if we change AI platform next year? | Toimiiko tämä, jos vaihdamme ensi vuonna tekoälyalustaa? | Portability of policies and corrections described |

## Vague wording and what to ask

| Phrase in the document | Why it is not enough | Ask |
|---|---|---|
| "You own your data." | Data usually means inputs and outputs, not instructions, examples or corrections | Does ownership include instructions, examples, tone settings and corrections made during use? (5, 6) |
| "Export is possible" / "in standard formats" | Format, scope and cost unknown | Which format, what exactly, at what cost, how quickly? (5) |
| "We configure the agent on our platform." | Policies end up in the vendor's system | Can the agent read our policies from our own folder? (1) |
| "The solution learns continuously." | What is learned, and where it is stored, is unknown | What is stored, where, and who owns it when the contract ends? (6) |
| "Workshop to map your knowledge and tone." | The result may stay with the vendor | Is the workshop output delivered to us as text we own? (1, 5) |
| "Inputs may be used to improve the service." | Company policies may train the vendor's product | Does this include our instructions and policies? Can we opt out? (5, 6) |
