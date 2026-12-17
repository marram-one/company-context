# shared-context-test · Yhteisten linjausten testi

Part of **company-context-skills**, the free skill package of the book *Perehdytä AI-agenttisi* (Marram, 2027), chapter 12, step 4.

## What it does

Proposes test tasks for each agent from its own work, takes the outputs you get when you run them, and evaluates them against the company's shared policies. It shows deviations in terms, interpretations and voice, and says which file each fix starts from. The test set is kept and re-run after every change.

**Input:** the agent register and the policies in the context folder.
**Output:** a test set, an evaluation of each agent's outputs, and a fix list by file.

The skill does not run your agents. You run the tasks and paste the outputs.

## Install

| Service | How |
|---|---|
| Claude | In the download, use `claude-chatgpt/shared-context-test.zip` (the skill folder is inside the zip). Customize > Skills > Upload a skill. Code execution must be on. |
| ChatGPT | Use `claude-chatgpt/shared-context-test.zip`. Available on workspace plans and subject to admin settings; follow OpenAI's current instructions. |
| Microsoft Copilot Chat | Use `copilot/shared-context-test.zip` (SKILL.md at the root of the zip). Agents > More agents > Upload skill. |
| Anything else | Copy everything below the front matter in `SKILL.md` into a project's or custom assistant's instructions, and attach the files in `assets/` and `references/`. |

Use company information only in an AI environment approved for business use.

**Safety.** The skill only reads and drafts. It never sends, creates, changes or deletes anything in other systems, even if your AI has connectors to them, and it reads a connected system only for items you name. Keep your AI service's own approval settings on. Provided as is, without warranty; see `LUEMINUT.md` in the package.

## Start

For example: "Testataan, puhuvatko agenttimme samaa kieltä" or "Test our agents against the shared context".

## Changelog

- 1.1 (2026-12-17): safety rules, quick-draft mode, Next steps section, logic fixes after an external audit, separate zips for Claude/ChatGPT and Copilot.
- 1.0 (2026-12-16): first version.

---
Marram Oy · marram.one · CC BY 4.0
