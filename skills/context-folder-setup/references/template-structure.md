# Template structure

The open template is at github.com/marram-one/company-context (CC BY 4.0). It follows the Open Knowledge Format (OKF) v0.3: Markdown files with a YAML header, an `index.md` in every folder for agents, a `README.md` for people, and a `log.md` at the root.

## Tree and default owners

| Path | Purpose | Default owner role |
|---|---|---|
| `README.md` | What the folder is, for people | Folder maintainer |
| `index.md` | Table of contents for agents; root has `okf_version`, `title`, `description`, `license` | Folder maintainer |
| `log.md` | Change log, newest first, no header | Folder maintainer |
| `00-START-HERE.md` | For agents: reading order, which file wins in a conflict, limits | Folder maintainer |
| `00-MAP.md` | Need → file → status | Folder maintainer |
| `00-AGENT-REGISTER.md` | All agents and what they read | Folder maintainer |
| `01-company/glossary.md` | Meanings of words and product names | Marketing or communications |
| `01-company/tone-of-voice.md` | How the company writes and speaks, per use situation | Marketing or communications |
| `01-company/values.md` | What the company does not do even if asked | CEO |
| `01-company/promises.md` | What may and may not be promised | CEO or sales director |
| `01-company/authority-limits.md` | Refund, discount and approval limits; who decides what | Finance |
| `01-company/escalation.md` | When to hand over to a human, and to whom | Each area's lead |
| `01-company/data-handling.md` | Customer and personnel data rules | Data protection lead |
| `01-company/quality-requirements.md` | Quality definitions; what must always be recorded | Quality director |
| `01-company/export-control.md` | Only if the company has export-controlled products | Export manager |
| `02-offering/products-and-services.md` | What is sold and what it includes | Product or service manager |
| `02-offering/prices-and-terms.md` | What a price includes and when one may deviate. Prices themselves stay in the system. | Sales director or finance |
| `03-functions/<function>/playbook.md` | How the function works, for agents | Function lead |
| `03-functions/<function>/…` | Optional: examples, judgement cards, source map, open decisions | Function lead |
| `08-sources/` | Large materials (manuals, specs) or a row pointing to where they live | Owner of each material |
| `09-archive/` | Old versions, out of agents' reach | Folder maintainer |

Template files also include `templates/` (policy, playbook, reference, decision, source, agent work instruction) and `docs/` (header fields, OKF, connecting agents, maintenance). The user can take these from the repository as they are.

## File header (OKF v0.3 with company extensions)

```yaml
---
type: Policy                 # Policy, Playbook, Reference, Register, Guide, Example, Source, Decision
title: "[Name people use]"
description: "[One sentence for the agent: what is here and when to read it.]"
tags: [keyword]
status: draft                # draft until the owner approves, then stable
stale_after: YYYY-MM-DD      # only a real date; leave the line out if unknown
generated:
  by: "process:context-folder-setup"
  at: "YYYY-MM-DDTHH:MM:SS+ZZ:ZZ"   # only a real timestamp; leave out if unknown
x-company-id: "[prefix-number]"
x-company-owner: "[Owner as a role]"
x-company-version: "0.1"
x-company-applies_to: [all]  # always a list
x-company-confidentiality: internal   # default, owner confirms; does not restrict access
---
```

ID prefixes: `ROOT-` root files, `CO-` 01-company, `OF-` 02-offering, `FN-<XX>-` functions (for example FN-SA sales, FN-CS customer support, FN-FS field service, FN-DI distributors, FN-PR procurement), `SRC-` 08-sources.

Suggested `type` by file: glossary, products-and-services: Reference · tone-of-voice, values, promises, authority-limits, escalation, data-handling, quality-requirements, export-control, prices-and-terms: Policy · playbooks: Playbook · 00-AGENT-REGISTER: Register · 00-START-HERE, 00-MAP: Guide.

Review intervals and the approval steps are in [approval.md](approval.md): promises, authority-limits, prices-and-terms and export-control 3 months, others 6 months.

`index.md` in subfolders and `log.md` have no YAML header. The root `index.md` has only `okf_version`, `title`, `description` and `license`. Access to `09-archive/` must be restricted in the storage system; an instruction alone does not keep agents out.
