# Glossary

## Fixed sentences (use word for word)

| Purpose | English | Finnish |
|---|---|---|
| Privacy, at the start | Use company information only in an AI environment approved for business use. | Käytä yrityksen tietoja vain yrityskäyttöön hyväksytyssä tekoälyympäristössä. |
| Legal note (vendor-check) | This check is not legal advice. | Tämä tarkistus ei ole oikeudellista neuvontaa. |
| Draft mark on every output | Draft. Approved only when the owner approves it. | Luonnos. Hyväksytty vasta, kun vastuuhenkilö hyväksyy sen. |
| Last section of every output | Open questions | Avoimet kysymykset |

Terms from the book *Perehdytä AI-agenttisi* (Marram, 2027). When you write to the user in Finnish, use the Finnish term in the right column, never your own translation.

## Core

| English | Finnish (use this) | Meaning |
|---|---|---|
| shared context | yhteinen konteksti | The company's own interpretations that every agent needs: quality definitions, promises, terms, tone of voice, limits, values. Not system data. |
| system data | järjestelmän tieto | Customer records, orders, tickets, price lists. Stays in the systems; agents fetch it with their access rights. Never goes into the context folder. |
| policy (a written interpretation) | linjaus | One decision or interpretation the company has made, e.g. "sensor fouling after two years is wear, not a complaint". |
| context folder | kontekstikansio | One folder of Markdown files where the shared context is written once and every agent reads it. |
| open template | avoin pohja | github.com/marram-one/company-context, the reference structure for the folder (CC BY 4.0). |
| owner (responsible person) | vastuuhenkilö | The person who approves a file and keeps it current. Always recorded as a role, e.g. "quality director". |
| folder maintainer | kansion ylläpitäjä | Keeps the register, the change log and the review rhythm. Does not decide content. |
| copy | kopio | Shared context pasted into one agent's own settings. Copies drift. |

## Agents

| English | Finnish (use this) | Meaning |
|---|---|---|
| agent | agentti | AI that does work: reads information, uses systems and moves a task forward without a human steering every step. Includes fixed workflows. |
| agent register | agenttirekisteri | Table of every agent: task, use situation, builder, owner, where its work instruction is, what it reads, folder or copy. |
| work instruction | agentin työohje | The agent's own task, tools and limits. Lives in the agent's own environment, not in the folder. |
| use situation | käyttötilanne | Who receives the agent's output. Four values below. |
| direct | suora | Agent communicates outside the company (customer, reseller, supplier, job applicant). |
| indirect | välillinen | Agent drafts; a person sends it on in their own name. In practice often sent as is. |
| internal | sisäinen | Agent serves the company's own employees. |
| agent-to-agent | agenttien välinen | Agent serves another agent or system; no human reads its output. |
| automation bias | automaatioharha | People approve an agent's output with less and less attention over time. |

## Structure (Marram model)

| English | Finnish (use this) | Meaning |
|---|---|---|
| company level | yritys (yritystaso) | Same for all: tone of voice, glossary, quality definitions, promises, authority limits, data handling, values. |
| function level | toiminto (toimintotaso) | A function's playbook, e.g. how sales makes a quote. |
| agent level | agentin työohje | The agent's own task. |
| playbook | pelikirja | A function's way of working, written for agents. |
| start file | aloitustiedosto (00-START-HERE) | Tells an agent in which order to read and which file wins in a conflict. |
| map | kartta (00-MAP) | Need → file → status. Agents use only approved files. |
| status draft / stable / deprecated | luonnos / hyväksytty / korvattu | OKF status values. A skill's output is always a draft. |

## Error categories (Marram model, chapter 13)

| English | Finnish (use this) | Where the fix starts |
|---|---|---|
| invented information | keksitty tieto | Limits and checks |
| old or garbled information | vanha tai sekaisin mennyt tieto | The folder file and keeping it current |
| missing policy | puuttuva linjaus | Writing the policy down |
| silent assumption | hiljainen oletus | Permission to answer "I don't know" (lupa vastata "en tiedä") |
| wrong reference point | väärä vertailukohta | The reviewer's own material |
