---
title: "Tasks: Prompt Improver user guide and README alignment"
description: "Task Format: T### [P?] Description (file path). Verify: <command> prints <expected output>"
trigger_phrases:
  - "prompt improver user guide tasks"
importance_tier: "normal"
contextType: "documentation"
---
<!-- SPECKIT_TEMPLATE_SOURCE: tasks-core | v2.4 -->
# Tasks: Prompt Improver user guide and README alignment

<!-- SPECKIT_LEVEL: 1 -->

---

<!-- ANCHOR:notation -->
## Task Notation

| Prefix | Meaning |
|--------|---------|
| `[ ]` | Pending |
| `[x]` | Completed |
| `[P]` | Parallelizable |
| `[B]` | Blocked |

**Task Format**: `T### [P?] Description (file path). Verify: <command> prints <expected output>`
<!-- /ANCHOR:notation -->

---

<!-- ANCHOR:phase-1 -->
## Phase 1: Setup

- [x] T001 Read the model guides, the model READMEs and this README (`README.md`, `AGENTS.md`, `claude project/README.md`, `SYNC.md`). Verify: every guide fact traces to one of these files.
<!-- /ANCHOR:phase-1 -->

---

<!-- ANCHOR:phase-2 -->
## Phase 2: Implementation

- [x] T002 Write the guide (`USER-GUIDE.md`). Verify: `ls USER-GUIDE.md` prints the file and the guide has sections 1 to 8.
- [x] T003 Align the README (`README.md`). Verify: `grep -n '^## 1\.\|^## 2\.' README.md` prints `OVERVIEW` and `HOW IT WORKS`, and `grep -c '^### ' README.md` counts the FAQ headings.
- [x] T010 Correct the router figures and make the troubleshooting entries headings (`README.md`). Verify: `grep -c '25/25\|25 fixtures' README.md` prints `0`, `run_fixtures.sh` prints `PASSED 32/32 fixtures`, and `validate_document.py` prints `Total issues: 0`.
- [x] T004 Write the packet (`specs/system/007-user-guide-and-readme/`). Verify: `ls` prints the four files.
<!-- /ANCHOR:phase-2 -->

---

<!-- ANCHOR:phase-3 -->
## Phase 3: Verification

- [x] T005 Validate both files (`README.md`, `USER-GUIDE.md`). Verify: `validate_document.py` prints `Total issues: 0` for the README and only the `document_type_fallback` warning for the guide.
- [x] T006 Scan the voice (`README.md`, `USER-GUIDE.md`). Verify: `hvr_scan.py --json` shows no `hard` finding on either file.
- [x] T007 Check anchors and links (`README.md`, `USER-GUIDE.md`). Verify: the check script prints only `check done`.
- [x] T008 Scan for em dashes and semicolons (`USER-GUIDE.md`, the README diff). Verify: an em dash and semicolon grep prints nothing.
- [x] T009 Run the repository's own check. Verify: `bash benchmark/router/run_fixtures.sh` prints `PASSED 32/32 fixtures` and the kernel parity line.
<!-- /ANCHOR:phase-3 -->

---

<!-- ANCHOR:completion -->
## Completion Criteria

- [x] All tasks marked `[x]`
- [x] No `[B]` blocked tasks remaining
- [x] Manual verification passed: both files validate and the router fixtures pass
<!-- /ANCHOR:completion -->

---

<!-- ANCHOR:cross-refs -->
## Cross-References

- **Specification**: See `spec.md`
- **Plan**: See `plan.md`
<!-- /ANCHOR:cross-refs -->

---
