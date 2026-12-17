# write-for-agents · Agentille kirjoitettu ohje

Part of **company-context-skills**, the free skill package of the book *Perehdytä AI-agenttisi* (Marram, 2027), chapter 12, step 3.

## What it does

Turns guidance written for people into a context-folder file that agents follow correctly. It marks the places a machine will misread, separates system data, and asks the file's owner for the missing limits, exceptions and examples. The owner makes every decision.

**Input:** the current guidance and its owner.
**Output:** a draft file for the context folder, a change report, and open decisions for the owner.

## Install

| Service | How |
|---|---|
| Claude | In the download, use `claude-chatgpt/write-for-agents.zip` (the skill folder is inside the zip). Customize > Skills > Upload a skill. Code execution must be on. |
| ChatGPT | Use `claude-chatgpt/write-for-agents.zip`. Available on workspace plans and subject to admin settings; follow OpenAI's current instructions. |
| Microsoft Copilot Chat | Use `copilot/write-for-agents.zip` (SKILL.md at the root of the zip). Agents > More agents > Upload skill. |
| Anything else | Copy everything below the front matter in `SKILL.md` into a project's or custom assistant's instructions, and attach the files in `assets/` and `references/`. |

Use company information only in an AI environment approved for business use.

**Safety.** The skill only reads and drafts. It never sends, creates, changes or deletes anything in other systems, even if your AI has connectors to them, and it reads a connected system only for items you name. Keep your AI service's own approval settings on. Provided as is, without warranty; see `LUEMINUT.md` in the package.

## Start

For example: "Tee tästä brändiohjeen kappaleesta agentille sopiva" or "Make this quality rule agent-ready".

## Changelog

- 1.1 (2026-12-17): safety rules, quick-draft mode, Next steps section, logic fixes after an external audit, separate zips for Claude/ChatGPT and Copilot.
- 1.0 (2026-12-16): first version.

---
Marram Oy · marram.one · CC BY 4.0
