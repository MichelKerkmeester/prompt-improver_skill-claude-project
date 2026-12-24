---
title: "Prompt Improver Benchmark"
description: "The checks that prove the skill and its Claude Project still behave, and the folder where recorded runs land."
trigger_phrases:
  - "prompt improver benchmark"
  - "prompt improver checks"
---

# Benchmark

> The checks that prove Prompt Improver still routes, scores and delivers as its rules say.

---

## 1. OVERVIEW

`benchmark/` holds four groups of checks and the recorded runs they read. Each check runs from the command line and exits non-zero when it finds a problem.

---

## 2. STRUCTURE

```text
benchmark/
├── router/    the route contract, its fixtures and the kernel parity gate
├── gates/     rule parity between the skill and its Project mirrors
├── grader/    after-the-fact checks over a finished run report
├── parity/    wrappers into the shared Claude Project Sync Loop checks
└── reports/   one folder per recorded run
```

---

## 3. USAGE

Run the route fixtures after any change to routing, from the system folder:

```bash
bash benchmark/router/run_fixtures.sh
```

Expected output: `PASSED 122/122 fixtures` and a `PASSED kernel router parity` line. Each group's README names its own commands.

---

## 4. RELATED RESOURCES

| Resource | What it is |
| --- | --- |
| [`router/README.md`](./router/README.md) | The route contract and its fixtures |
| [`gates/README.md`](./gates/README.md) | The rule parity gate |
| [`grader/README.md`](./grader/README.md) | The run report checks |
| [`parity/README.md`](./parity/README.md) | The Sync Loop wrappers |
| [`reports/README.md`](./reports/README.md) | The recorded runs |
