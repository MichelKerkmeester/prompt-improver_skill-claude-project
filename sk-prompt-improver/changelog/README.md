---
title: "Prompt Improver Changelog"
description: "Release notes for the sk-prompt-improver skill, one file per version."
trigger_phrases:
  - "prompt improver changelog"
  - "sk-prompt-improver release notes"
---

# Changelog

> Release notes for the `sk-prompt-improver` skill, one file per version.

---

## 1. OVERVIEW

Each release gets one file named after its version, such as `v1.0.1.0.md`. Releases before `v1.0.0.0` are pre-releases, renumbered when the first stable release shipped. The files follow `sk-create-changelog` in the Skilled repository: a short summary, a list of changes and an upgrade note.

---

## 2. CONTENTS

| File | Release |
| --- | --- |
| [`v1.0.3.0.md`](./v1.0.3.0.md) | A plain opening for `AGENTS.md` |
| [`v1.0.2.0.md`](./v1.0.2.0.md) | Plain words are the only way in |
| [`v1.0.1.0.md`](./v1.0.1.0.md) | Deliver first, and route on the user's own words |
| [`v1.0.0.0.md`](./v1.0.0.0.md) | The first stable release: the docs say what the router does |
| [`v0.6.3.0.md`](./v0.6.3.0.md) | Valid JSON only keeps the framing |
| [`v0.6.2.0.md`](./v0.6.2.0.md) | A divider under the header |
| [`v0.6.1.0.md`](./v0.6.1.0.md) | Prompts drop the company name |
| [`v0.6.0.0.md`](./v0.6.0.0.md) | Complexity ratings follow a scored rubric |
| [`v0.5.0.0.md`](./v0.5.0.0.md) | Defaults fill gaps, and revisions are new exports |
| [`v0.4.0.0.md`](./v0.4.0.0.md) | Exact tokens harden smart routing |
| [`v0.3.1.0.md`](./v0.3.1.0.md) | The kernel and sources match the skill |
| [`v0.3.0.0.md`](./v0.3.0.0.md) | The layout matches the sk-doc convention |
| [`v0.2.2.0.md`](./v0.2.2.0.md) | Visual Mode grounds its subject first |
| [`v0.2.1.0.md`](./v0.2.1.0.md) | One brain and extracted mode libraries |
| [`v0.1.0.0.md`](./v0.1.0.0.md) | Two packagings from one skill |

---

## 3. USAGE

Add a file for each release. Check the shape from the Skilled repository root:

```bash
python3 .skilled/skills/sk-doc/sk-create-changelog/scripts/check_changelog_shape.py "<path to this folder>"/v*.md
```

Expected output: one `PASS` line per file and `fail=0` in the summary.

---

## 4. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../README.md`](../README.md) | The skill README |
| [Skilled](https://github.com/MichelKerkmeester/skilled-agent-harness_spec-driven-loops) | The framework whose changelog standard these files follow |
