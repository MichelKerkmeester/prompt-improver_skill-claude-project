---
title: "Prompt Improver Assets"
description: "The format guides, the framework library and the three mode libraries the skill loads for a routed request."
trigger_phrases:
  - "prompt improver assets"
  - "prompt improver format guides"
---

# Assets

> Lookup material the skill loads when a route needs it.

---

## 1. OVERVIEW

Each file is reference material, not workflow. The references in `../references/` say how a mode works, and these files hold the banks, tables and format rules that mode draws on. `../ROUTER.md` decides which ones a request loads.

---

## 2. CONTENTS

| File | What it holds |
| --- | --- |
| [`format-guide-markdown.md`](./format-guide-markdown.md) | Markdown output structure and formatting rules for prompt deliverables |
| [`format-guide-json.md`](./format-guide-json.md) | JSON output structure, schema guidance and syntax rules |
| [`format-guide-yaml.md`](./format-guide-yaml.md) | YAML output structure and hierarchy rules |
| [`framework-pattern-library.md`](./framework-pattern-library.md) | The framework matrix, deep dives, combinations and selection strategies |
| [`visual-mode-library.md`](./visual-mode-library.md) | Visual UI vocabulary, transformation tables, platform templates and examples |
| [`image-mode-library.md`](./image-mode-library.md) | FRAME banks, platform structures, examples and quick lookups for image prompts |
| [`video-mode-library.md`](./video-mode-library.md) | Video platform syntax, temporal banks, examples and refinement templates |

---

## 3. USAGE

Change an asset and its Claude Project mirror in `../../claude project/knowledge/` together, as `../../SYNC.md` describes. Then run `python3 benchmark/gates/rule_parity.py` from the system folder.

---

## 4. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../references/README.md`](../references/README.md) | The workflow references these assets serve |
| [`../ROUTER.md`](../ROUTER.md) | Which request loads which file |
