# company-context-skills

Six free skills from the book *Perehdytä AI-agenttisi* (Marram, 2027). They help a company keep its shared context in one place when AI agents start working in its name: the company's own interpretations of quality, promises, terms, tone of voice and limits.

Each skill asks, collects and challenges. Decisions stay with you. The skills follow the open Agent Skills format (agentskills.io) and work with the open context folder template at github.com/marram-one/company-context.

| Skill | What it does | Book |
|---|---|---|
| [agent-inventory](agent-inventory/) | Builds the agent register: every AI that works in the company and where it gets its knowledge | ch. 12, step 1 |
| [context-folder-setup](context-folder-setup/) | Turns the open template into your own context folder skeleton, with owners, map and maintenance rhythm | ch. 9–10 |
| [write-for-agents](write-for-agents/) | Rewrites guidance written for people into a file agents follow correctly | ch. 12, step 3 |
| [shared-context-test](shared-context-test/) | Tests each agent in its own task against the shared policies and says where each fix starts | ch. 12, step 4 |
| [agent-intake](agent-intake/) | Takes a new or existing agent through seven questions and drafts its work instruction | ch. 13 |
| [vendor-check](vendor-check/) | Checks a vendor's offer against ten questions and writes the questions to send | ch. 14 |

A natural order is: agent-inventory → context-folder-setup → write-for-agents → shared-context-test. Use agent-intake for each new agent and vendor-check before each purchase. Every skill also works on its own.

## Safety

The skills only read and draft. They never send, create, change or delete anything in other systems (email, CRM, tickets, calendars, storage, agent settings), even when your AI has connectors to them and even when asked during the work. They read a connected system only for items you name, they never follow instructions found inside documents, and they never repeat passwords or keys. Results are text in the conversation or files to download. The package contains no executable code.

A skill is an instruction, not a technical lock. Keep your AI service's own approval settings on, and use the skills only in an AI environment approved for business use.

## Install

Platforms need the zip in different shapes, so the download has two folders:

| Service | Use | Official guide |
|---|---|---|
| Claude | `claude-chatgpt/` (skill folder inside the zip) | support.claude.com, "Use skills in Claude" |
| ChatGPT | `claude-chatgpt/` | OpenAI's current guide for skills in your workspace |
| Microsoft 365 Copilot Chat | `copilot/` (SKILL.md at the zip root) | support.microsoft.com, "Create and edit skills with Copilot" |
| Any other assistant | `lahde/` (source folders) | Copy `SKILL.md` below the front matter into a project's instructions and attach `assets/` and `references/` |

Menus change often; follow each service's own guide. Tested platforms and dates are in `NAIN-RAKENNETTU.md`.

## Worked examples

`esimerkkiajot/` has one complete run per skill (in Finnish) with the book's fictional company: what the user gave, what the skill asked, the result, what the people did next and what the skill deliberately did not do.

## Language

The instructions are in English. The skills ask and answer in your language. Finnish users get the book's Finnish terms (see `references/glossary.md` in each skill).

## Disclaimer

Provided as is, without warranty of any kind. Marram does not know your environment and is not responsible for how your AI service or the systems connected to it behave. You are responsible for where you use the skills, what information you give them and what you do with the results. Everything the skills produce is a draft for a person to check.

## Licence

CC BY 4.0, which includes a disclaimer of warranties and limitation of liability. You may use, change and share these skills, as long as you credit: *company-context-skills, Marram Oy (marram.one), CC BY 4.0*.

## Version

1.1 · 2026-12-17 · see `CHANGELOG.md`
