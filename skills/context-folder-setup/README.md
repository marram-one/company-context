# context-folder-setup · Oma kontekstikansio pohjasta

Part of **company-context-skills**, the free skill package of the book *Perehdytä AI-agenttisi* (Marram, 2027), chapters 9 and 10.

## What it does

Asks which functions your company has, which written guidance and agents already exist, and turns the open template (github.com/marram-one/company-context) into the skeleton of your own context folder. It proposes an owner for every file, builds the map with statuses and sources, and proposes a maintenance rhythm. Writing the policies stays with each file's owner.

**Input:** the open template and basic information about your company.
**Output:** folder tree, owner table, map, maintenance rhythm and a header for every file (draft).

## Install

| Service | How |
|---|---|
| Claude | In the download, use `claude-chatgpt/context-folder-setup.zip` (the skill folder is inside the zip). Customize > Skills > Upload a skill. Code execution must be on. |
| ChatGPT | Use `claude-chatgpt/context-folder-setup.zip`. Available on workspace plans and subject to admin settings; follow OpenAI's current instructions. |
| Microsoft Copilot Chat | Use `copilot/context-folder-setup.zip` (SKILL.md at the root of the zip). Agents > More agents > Upload skill. |
| Anything else | Copy everything below the front matter in `SKILL.md` into a project's or custom assistant's instructions, and attach the files in `assets/` and `references/`. |

Use company information only in an AI environment approved for business use.

**Safety.** The skill only reads and drafts. It never sends, creates, changes or deletes anything in other systems, even if your AI has connectors to them, and it reads a connected system only for items you name. Keep your AI service's own approval settings on. Provided as is, without warranty; see `LUEMINUT.md` in the package.

## Start

For example: "Rakennetaan meille kontekstikansio pohjasta" or "Set up our context folder from the template".

## Changelog

- 1.1 (2026-12-17): safety rules, quick-draft mode, Next steps section, logic fixes after an external audit, separate zips for Claude/ChatGPT and Copilot.
- 1.0 (2026-12-16): first version.

---
Marram Oy · marram.one · CC BY 4.0
