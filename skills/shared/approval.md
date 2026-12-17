# Approval practice (Marram model)

A skill only drafts. A file becomes the company's policy when its owner approves it. Use this practice when you tell the user what happens after the draft, and when you fill headers. Use the Finnish terms with Finnish users.

## Steps the owner takes (not the skill)

1. **Reads and corrects the draft.** Every rule must be one the owner stands behind. Open decisions are decided or left out.
2. **Sets the header:**
   - `status: stable` (Finnish: hyväksytty)
   - `verified.by`: the owner's role, and `verified.at`: date and time of the check
   - `x-company-version`: raise it (0.1 → 1.0 at first approval; 1.0 → 1.1 for a correction, 2.0 for a changed policy)
   - `stale_after`: the next review date (see below)
3. **Updates the map** (00-MAP): the file's status becomes "hyväksytty". Agents use only approved files.
4. **Writes one line in the change log** (log.md): date, file, what changed, approved by (role).
5. **Asks the folder maintainer to test** the agents that read the file (register, then `shared-context-test`). A changed policy is in use only after the agents reading it have been tested.

`verified` records that a person checked the content. The approval decision is the log line with the owner's role. In a regulated company the approval may also need to follow the quality system's own document control; the folder does not replace it.

## Review intervals

| Files | `stale_after` from approval |
|---|---|
| promises, authority-limits, prices-and-terms, export-control | 3 months |
| all other files | 6 months |

If the date is not known, leave `stale_after` out. Never write a placeholder date into a file that is saved.

## What a skill may and may not write

- May write: `status: draft`, `generated.by`, `generated.at` (only a real timestamp), `x-company-owner` (only a role the user gave), `x-company-version: "0.1"`.
- Never writes: `status: stable`, `verified`, or a version of 1.0 or higher.
