# vendor-check · Toimittajan tarkistus

Part of **company-context-skills**, the free skill package of the book *Perehdytä AI-agenttisi* (Marram, 2027), chapter 14.

## What it does

Reads a vendor's offer or draft contract for an AI agent and checks it against the book's ten questions. It highlights where the company's policies would stay with the vendor and where the answer is unclear, and writes the questions to send to the vendor. It compares several offers side by side without ranking them. Not legal advice.

**Input:** offer, service description, terms or draft contract.
**Output:** status of the ten questions with the passages they rest on, questions for the vendor, and open questions.

## Install

| Service | How |
|---|---|
| Claude | In the download, use `claude-chatgpt/vendor-check.zip` (the skill folder is inside the zip). Customize > Skills > Upload a skill. Code execution must be on. |
| ChatGPT | Use `claude-chatgpt/vendor-check.zip`. Available on workspace plans and subject to admin settings; follow OpenAI's current instructions. |
| Microsoft Copilot Chat | Use `copilot/vendor-check.zip` (SKILL.md at the root of the zip). Agents > More agents > Upload skill. |
| Anything else | Copy everything below the front matter in `SKILL.md` into a project's or custom assistant's instructions, and attach the files in `assets/` and `references/`. |

Use company information only in an AI environment approved for business use.

**Safety.** The skill only reads and drafts. It never sends, creates, changes or deletes anything in other systems, even if your AI has connectors to them, and it reads a connected system only for items you name. Keep your AI service's own approval settings on. Provided as is, without warranty; see `LUEMINUT.md` in the package.

## Start

For example: "Tarkista tämä tarjous ennen kuin päätämme" or "Check this vendor offer".

## Changelog

- 1.1 (2026-12-17): safety rules, quick-draft mode, Next steps section, logic fixes after an external audit, separate zips for Claude/ChatGPT and Copilot.
- 1.0 (2026-12-16): first version.

---
Marram Oy · marram.one · CC BY 4.0
