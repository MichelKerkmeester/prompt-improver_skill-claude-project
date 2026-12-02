---
title: "Feature Specification: Prompt Improver user guide and README alignment"
description: "Prompt Improver gets a USER-GUIDE.md for anyone who cloned the public repository, and its README takes the shared front-page parts of the Muesli and HolyArrs READMEs."
trigger_phrases:
  - "prompt improver user guide"
  - "prompt improver readme alignment"
importance_tier: "normal"
contextType: "documentation"
---
<!-- SPECKIT_TEMPLATE_SOURCE: spec-core | v2.4 -->
# Feature Specification: Prompt Improver user guide and README alignment

<!-- SPECKIT_LEVEL: 1 -->
---

<!-- ANCHOR:metadata -->
## 1. METADATA

| Field | Value |
|-------|-------|
| **Level** | 1 |
| **Priority** | P2 |
| **Status** | Complete |
| **Created** | 2026-12-02 |
| **Branch** | `main` of the folder's own repository, uncommitted |
<!-- /ANCHOR:metadata -->

---

<!-- ANCHOR:problem -->
## 2. PROBLEM & PURPOSE

### Problem Statement
On 2026-12-02 the operator chose a user guide for every public repository, the README shared parts aligned and the guide in the house style. This repository had no `USER-GUIDE.md`. Its README opened on `## 1. 📝 SUMMARY`, had no nav line under the first heading, no link to a user guide and bold lines for its FAQ questions. Its section 2 was also called OVERVIEW.

### Purpose
Anyone who clones this repository finds a guide for what they do themselves: setup, opening it, everyday requests, checks, updating and troubleshooting. The README opens like the Muesli and HolyArrs front pages.
<!-- /ANCHOR:problem -->

<!-- ANCHOR:measured-behavior -->
### Measured Behavior
```text
$ ls USER-GUIDE.md   (before)
ls: USER-GUIDE.md: No such file or directory

$ grep -n '^## 1\.\|^## 2\.' README.md   (before)
11:## 1. 📝 SUMMARY
31:## 2. 🗺️ OVERVIEW

$ grep -c '^\*\*Q: ' README.md   (before)
9
```
<!-- /ANCHOR:measured-behavior -->

---

<!-- ANCHOR:scope -->
## 3. SCOPE

### In Scope
- Write `USER-GUIDE.md` in the house style of the HolyArrs and Muesli guides, from this repository's own files.
- Rename the first section to OVERVIEW and the second to HOW IT WORKS, and add a nav line under the first heading.
- Link the guide in Quick Start, the repository tree and Related Documents.
- Turn the FAQ's bold questions into `###` headings.

### Out of Scope
- A "What you get" or "Make it yours" section. The README holds no material for either that is not already in sections 1 and 2, and inventing it is barred.
- Turning the Troubleshooting bold lines into headings.
- A commit or a push.

### Files to Change

| File Path | Change Type | Description |
|-----------|-------------|-------------|
| `USER-GUIDE.md` | Create | Guide for anyone who cloned the repository |
| `README.md` | Modify | Shared front-page parts |
| `specs/system/007-user-guide-and-readme/` | Create | This packet |
<!-- /ANCHOR:scope -->

---

<!-- ANCHOR:requirements -->
## 4. REQUIREMENTS

REQ ids run in one sequence across the P0 and P1 tables. A new requirement takes the highest REQ id plus one. validate.sh does not link ids between files.

### P0 - Blockers (MUST complete)

| ID | Requirement | Acceptance Criteria |
|----|-------------|---------------------|
| REQ-001 | Every fact in the guide comes from this repository's files | Each command, path and number in `USER-GUIDE.md` appears in `README.md`, `AGENTS.md` or `claude project/README.md` |
| REQ-002 | The README keeps every existing fact, number, command, path, URL and badge | The README diff shows only the structure edits listed in scope |

### P1 - Required (complete OR user-approved deferral)

| ID | Requirement | Acceptance Criteria |
|----|-------------|---------------------|
| REQ-003 | Both files validate and carry no hard voice finding | `validate_document.py` prints `Total issues: 0` on the README and `hvr_scan.py` shows no `hard` finding on both |
| REQ-004 | Every in-page anchor matches a heading and every relative link resolves | A check script prints no missing anchor and no missing path |
<!-- /ANCHOR:requirements -->

---

<!-- ANCHOR:success-criteria -->
## 5. SUCCESS CRITERIA

- **SC-001**: `validate_document.py README.md` prints `Total issues: 0`.
- **SC-002**: An em dash and semicolon grep finds no prose written for this packet.
- **SC-003**: `bash benchmark/router/run_fixtures.sh` still prints both PASSED lines.
<!-- /ANCHOR:success-criteria -->

---

<!-- ANCHOR:risks -->
## 6. RISKS & DEPENDENCIES

| Type | Item | Impact | Mitigation |
|------|------|--------|------------|
| Risk | A guide step states something the repository does not say | Med | Each step is traced to a source file in the verification table |
| Risk | The nav anchor for an emoji with a variation selector does not match GitHub's | Low | The nav links only to headings whose emoji has none |
<!-- /ANCHOR:risks -->

---

<!-- ANCHOR:questions -->
## 7. OPEN QUESTIONS

- None. The operator chose the three directions on 2026-12-02.
<!-- /ANCHOR:questions -->

---
