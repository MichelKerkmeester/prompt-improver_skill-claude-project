---
title: "Prompt Improver Benchmark Reports"
description: "One folder per recorded benchmark or playbook run, each with its own README of results."
trigger_phrases:
  - "prompt improver benchmark reports"
  - "prompt improver run reports"
---

# Reports

> One folder per recorded run, named by date, subject and model.

---

## 1. OVERVIEW

Each folder holds one run: its README with the results, the captured replies and the scripts that ran it. A folder name reads `<date>--<subject>--<model and effort>`. A finished run is a record and is not edited, apart from a note in its README when a later change touched its files.

---

## 2. CONTENTS

| Run | What it checked |
| --- | --- |
| [`2026-09-17--manual-testing-playbook--claude-sonnet-5-medium`](./2026-09-17--manual-testing-playbook--claude-sonnet-5-medium/README.md) | The first playbook run, 14 scenarios |
| [`2026-09-25--manual-testing-playbook--claude-sonnet-5-medium`](./2026-09-25--manual-testing-playbook--claude-sonnet-5-medium/README.md) | A second playbook run on the same model |
| [`2026-09-26--framework-coverage--claude-sonnet-5-xhigh`](./2026-09-26--framework-coverage--claude-sonnet-5-xhigh/README.md) | Every framework at several complexity tiers |
| [`2026-09-27--complexity-rubric--claude-sonnet-5-xhigh`](./2026-09-27--complexity-rubric--claude-sonnet-5-xhigh/README.md) | The scored complexity rubric |
| [`2026-09-28--header-divider--deepseek-v4.1-flash-high`](./2026-09-28--header-divider--deepseek-v4.1-flash-high/README.md) | The divider under the header |
| [`2026-10-01--router-in-kernel--deepseek-v4-1-flash-high`](./2026-10-01--router-in-kernel--deepseek-v4-1-flash-high/README.md) | The router code inside the Project kernel |

---

## 3. USAGE

Save a new playbook run with `record-playbook-run.cjs`, as the playbook explains, so each verdict lands in a new folder here. Check a finished run from the system folder:

```bash
bash benchmark/grader/check_report.sh benchmark/reports/<run folder>
```

The exit code is how many checks reported findings, and `0` means every check ran clean.

---

## 4. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`../grader/README.md`](../grader/README.md) | The checks that read a finished run |
| [`../README.md`](../README.md) | The benchmark folder |
