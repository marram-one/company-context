# agent-intake · Uuden agentin käyttöönotto

Part of **company-context-skills**, the free skill package of the book *Perehdytä AI-agenttisi* (Marram, 2027), chapter 13.

## What it does

Takes a new or existing agent through Marram's seven questions and finds the things in its own instructions that belong in the shared context folder. Finally it drafts the agent's work instruction.

**Input:** the agent's current instructions and its register row.
**Output:** answers to the seven questions, a list of items to move to the folder, a draft work instruction and a register row.

## Install

| Service | How |
|---|---|
| Claude | In the download, use `claude-chatgpt/agent-intake.zip` (the skill folder is inside the zip). Customize > Skills > Upload a skill. Code execution must be on. |
| ChatGPT | Use `claude-chatgpt/agent-intake.zip`. Available on workspace plans and subject to admin settings; follow OpenAI's current instructions. |
| Microsoft Copilot Chat | Use `copilot/agent-intake.zip` (SKILL.md at the root of the zip). Agents > More agents > Upload skill. |
| Anything else | Copy everything below the front matter in `SKILL.md` into a project's or custom assistant's instructions, and attach the files in `assets/` and `references/`. |

Use company information only in an AI environment approved for business use.

**Safety.** The skill only reads and drafts. It never sends, creates, changes or deletes anything in other systems, even if your AI has connectors to them, and it reads a connected system only for items you name. Keep your AI service's own approval settings on. Provided as is, without warranty; see `LUEMINUT.md` in the package.

## Start

For example: "Otetaan tämä uusi agentti käyttöön" or "Run the intake for our ticket agent".

## Changelog

- 1.1 (2026-12-17): safety rules, quick-draft mode, Next steps section, logic fixes after an external audit, separate zips for Claude/ChatGPT and Copilot.
- 1.0 (2026-12-16): first version.

---
Marram Oy · marram.one · CC BY 4.0
