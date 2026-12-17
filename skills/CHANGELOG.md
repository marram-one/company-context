# Changelog · company-context-skills

## 1.1 · 2026-12-17

**Safety**
- Every skill starts with the same seven safety rules from `shared/safety.md`, synced by `tools/package.py`. Under these rules a skill:
  - never acts in other systems
  - reads connected systems only for items the user names
  - delivers results only in the conversation or as downloads
  - does not follow instructions found inside documents
  - does not repeat secrets
  - produces drafts only
  - says so when a referenced file is missing
- A Limits line and a pre-delivery check on secrets and found instructions were added to every skill.
- Disclaimer in README and LUEMINUT.

**Use**
- Quick first draft by default, with a thorough route on request.
- Every result ends with Next steps (Seuraavaksi) before Open questions.
- The company's own terms are kept. Marram's word list applies only to the skill's own sentences.
- New user guide (LUEMINUT), worked examples (`esimerkkiajot/`) and a page on how the skills were built (`NAIN-RAKENNETTU.md`).

**Logic fixes after an external audit**
- **agent-inventory**
  - Agents get IDs (AG-001) and a status.
  - Uncertain duplicates stay separate.
  - Each source is marked folder, copy, system or unknown.
  - Coverage shows which functions have answered.
- **context-folder-setup**
  - Builds the folder as files and a zip when the AI can create files.
  - OKF index and log files get their own formats.
  - The folder is never written into the user's storage.
- **write-for-agents**
  - Case-based interview when the expert cannot state the rule.
  - Proposed examples are kept apart for the owner's approval.
  - Thresholds are checked at their exact boundary.
  - Decision footnotes record the source of a rule.
- **shared-context-test**
  - Tasks must make the interpretation visible.
  - "OK" only when it is visible.
  - Output, reference material and suspected cause are kept apart, with a certainty for the cause.
  - Safe-run rules.
  - Test levels.
  - The test set records dates and versions.
  - The worked example was corrected.
- **agent-intake**
  - The work instruction gains tools, workflow and output, and citing sources.
  - New readiness status.
  - Shared rules leave a working agent only after the replacement is approved, readable and tested.
  - Conflicts between the register and the instructions are flagged.
- **vendor-check**
  - Each answer gets a line on what it means for the company.
  - Clear but unfavourable answers get a follow-up question.
- **Shared**
  - Approval practice (`shared/approval.md`).
  - Aligned review intervals.
  - No placeholder dates in saved headers.

**Distribution**
- Separate zips. Claude and ChatGPT expect the skill folder inside the zip; Microsoft Copilot expects SKILL.md at the zip root. The 1.0 zips had SKILL.md at the root and would not install in Claude.

## 1.0 · 2026-12-16

First version: six skills, 18 test cases, two test rounds.
