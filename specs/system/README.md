---
title: "Prompt Improver System Spec Track"
description: "Spec folders that built and maintain the Prompt Improver system itself. They ship with the repository."
trigger_phrases:
  - "system spec track"
  - "prompt improver system specs"
---

# System

> The system's own spec track, shipped with the repository.

---

## 1. OVERVIEW

`system/` holds one numbered folder per piece of work on the Prompt Improver system. Each folder keeps the plan, the tasks and the record of that work.

| Folder | Work |
| --- | --- |
| `001-prompt-improver-interface-design/` | Visual Mode interface-design reconciliation |
| `002-prompt-improver-alignment/` | Alignment of the skill and its Project |
| `003-prompt-improver-public-repo/` | Publishing the system as its own public repository |
| `004-pi-example-pack/` | The example pack, playbook extension and scenario upgrade |
| `005-pi-complexity-rubric/` | The complexity rubric and export layout |
| `006-deal-templates-upgrades/` | User-word routing, deliver-first open items and the prompt-only copy unit |
| `007-user-guide-and-readme/` | The user guide and README alignment |

`description.json` and `graph-metadata.json` describe the track for the spec tooling.

---

## 2. USAGE

Create the next numbered folder for a new piece of work. Move a folder into `z_archive/` when its work is finished, so the track lists only live work.

---

## 3. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`z_archive/README.md`](./z_archive/README.md) | Where finished system spec folders go |
| [`../personal/README.md`](../personal/README.md) | Your own track |
