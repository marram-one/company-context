# agent-inventory · Agenttirekisteri

Part of **company-context-skills**, the free skill package of the book *Perehdytä AI-agenttisi* (Marram, 2027), chapter 12, step 1.

## What it does

Interviews you or your team leads and builds an agent register. The register lists every AI agent that works in your company, where each one gets its knowledge of the company and who is responsible for it. The skill asks separately about AI inside existing software, purchased agentic systems, self-built agents and agents that are coming, because these are the ones most often missed.

**Input:** answers from teams, or their emails and lists.
**Output:** an agent register (draft), a list of context sources, observations and open questions. The register follows the open template's `00-AGENT-REGISTER.md`.

The skill asks, collects and challenges. Decisions stay with you.

## Install

| Service | How |
|---|---|
| Claude | In the download, use `claude-chatgpt/agent-inventory.zip` (the skill folder is inside the zip). Customize > Skills > Upload a skill. Code execution must be on. |
| ChatGPT | Use `claude-chatgpt/agent-inventory.zip`. Available on workspace plans and subject to admin settings; follow OpenAI's current instructions. |
| Microsoft Copilot Chat | Use `copilot/agent-inventory.zip` (SKILL.md at the root of the zip). Agents > More agents > Upload skill. |
| Anything else | Open `SKILL.md`, copy everything below the front matter into a project's or custom assistant's instructions, and attach `assets/output-template.md` and `references/glossary.md` as files. |

Use company information only in an AI environment approved for business use.

**Safety.** The skill only reads and drafts. It never sends, creates, changes or deletes anything in other systems, even if your AI has connectors to them, and it reads a connected system only for items you name. Keep your AI service's own approval settings on. Provided as is, without warranty; see `LUEMINUT.md` in the package.

## Start

Write, for example: "Tehdään meidän agenttirekisteri" or "Make an agent register for our company".

## Files

- `SKILL.md`: instructions for the AI
- `assets/output-template.md`: the exact output format
- `references/examples.md`: a worked example
- `references/glossary.md`: the book's terms in English and Finnish

## Changelog

- 1.1 (2026-12-17): safety rules, quick-draft mode, Next steps section, logic fixes after an external audit, separate zips for Claude/ChatGPT and Copilot.
- 1.0 (2026-12-16): first version.

---
Marram Oy · marram.one · CC BY 4.0
