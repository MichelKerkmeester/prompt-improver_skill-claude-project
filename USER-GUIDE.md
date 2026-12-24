# Prompt Improver User Guide

> Hand Prompt Improver a rough request and it hands back a scored prompt in a file. This guide covers the steps you take yourself: setup, everyday requests, checks and updates.

---

## 1. OVERVIEW

Prompt Improver writes the prompt and never the work the prompt describes. Ask it for an email and you get a prompt for that email. Run each setup step on one line in a terminal, from the repository folder.

| Part | Where | Who uses it |
|---|---|---|
| Agent CLI package | `AGENTS.md` and `sk-prompt-improver/` | Any agent CLI that reads `AGENTS.md`. Prompts are saved to `export/` |
| claude.ai Project package | `claude project/` | A Project on claude.ai. Prompts arrive in the chat as a Deliverable Block |
| Router check | `benchmark/router/run_fixtures.sh` | You, to prove the clone works. It needs no model and no network |

Pick one way to use it, or set up both. They run the same rules.

---

## 2. SET UP

### In an agent CLI

You need Git, Bash, Python 3 and an agent CLI that reads `AGENTS.md`.

1. Clone the repository and go into it:

   ```bash
   git clone https://github.com/MichelKerkmeester/prompt-improver_multi-framework-and-format.git
   cd prompt-improver_multi-framework-and-format
   ```

2. Open this folder in your agent CLI.
3. Point the model at `AGENTS.md`. It loads `sk-prompt-improver/SKILL.md` and the two references every request needs, then the rest only when a route calls for it.

### In a claude.ai Project

1. Create or open a Project named **Prompt Improver**.
2. Paste `claude project/Custom Instructions.md` into its custom instructions.
3. Upload all 13 files in `claude project/knowledge/` with their filenames unchanged.
4. Send a test request and confirm the prompt arrives as a Deliverable Block with an export-equivalent path. [The Project README](./claude%20project/README.md) has the full smoke-test list.

A claude.ai Project cannot write files. It never claims it saved, exported or verified anything.

---

## 3. THE EASIEST WAY: ASK IT

Open the folder in your agent CLI and say what you want in your own words. The system works out the rest and asks one question when it must.

- `tighten this onboarding email prompt` improves the prompt and delivers it
- `make this better` is enough. Short and vague works
- `make this shorter` gives a quicker pass
- `go deep on this strategy prompt` runs all 5 perspectives
- `just fix the typos` only cleans up grammar
- `write me a Midjourney prompt for a misty forest cabin at dawn with cinematic light.` delivers a FRAME prompt in Midjourney syntax
- `a video of our product demo` delivers a MOTION prompt. It needs camera or subject movement
- `a UI concept for our dashboard` delivers a design brief. Name the subject, the audience and the one job it does
- `tighten this onboarding email prompt and give it to me as JSON` writes a `.json` file

Formats are asked for in plain words: "as markdown", "as JSON", "as YAML". Markdown is the default. The mode table in the [README](./README.md#4--modes-and-routing) shows what each way of working delivers.

The reply opens with the saved file in `export/`, then the score and a short summary. Anything the model assumed comes after as numbered open items. Answer them in your next message to change a default.

---

## 4. YOUR PROMPTS

Each prompt lands in `export/` as its own file, numbered from `001`:

```text
export/001 - enhanced-product-strategy-prompt.md
export/003 - enhanced-api-ready-prompt.json
export/004 - enhanced-video-motion-prompt.yaml
```

1. A file holds one header line, a `---` divider and the prompt. Scores and notes stay in chat.
2. A revision you ask for is saved as a new file under the next number. The earlier file stays as it was.
3. Your prompts stay on your machine. The `.gitignore` keeps everything in `export/` out of git, except `.gitkeep` and `export/benchmark/`.

---

## 5. CHECK THAT IT WORKS

1. From the repository folder, run the router check:

   ```bash
   bash benchmark/router/run_fixtures.sh
   ```

   It should print:

   ```text
   PASSED 122/122 fixtures
   PASSED kernel router parity: Custom Instructions.md's one python fence under '## 8. ROUTER CODE' equals ROUTER.md's Smart Router Pseudocode with its comments removed
   ```

2. To see how a request routes, pass it in single quotes:

   ```bash
   python3 benchmark/router/route_contract.py 'keep it short but this needs a deep and complex multi-step strategic rewrite'
   ```

   It prints the intent, energy, scorer, format and the files the route loads. This one routes to Short with Quick energy, because a plainly stated wish wins over general prompt work.

3. In your agent CLI, send a short prompt of your own, such as `make this onboarding email prompt better`. A file should appear in `export/` and the reply should name it first.

The model-free check covers the router only. It does not prove a model follows the rules, so step 3 is the real test.

---

## 6. UPDATE

1. In the repository folder, run `git pull`.
2. Run the router check from section 5 again.
3. Read the newest file in `sk-prompt-improver/changelog/` to see what changed. The latest is `v1.0.2.0.md`.
4. If you use a claude.ai Project, replace the custom instructions with the new `claude project/Custom Instructions.md` and re-upload every changed file in `claude project/knowledge/` under the same filename. Never keep an old and a new filename together.

---

## 7. TROUBLESHOOTING

| What you see | Why | Fix |
|---|---|---|
| A request gets a question instead of a prompt | It carries no prompt, no task and no wish the router can read | Paste the prompt you want improved, or say what you want in plain words, such as "a UI concept for our dashboard" |
| The answer does not match what you wanted | The request read as a different wish | Say the wish in plain words, such as "keep it short" or "go deep" |
| A request for two deliverables gets a question back | Two wishes name really different deliverables, such as an image prompt and a video prompt | Say which one you want |
| You asked for a format and got Markdown | The format was not asked for as a wish, or the wish was negated, as in "no JSON please" | Ask for it as "as JSON", "in YAML" or "as markdown" |
| A JSON or YAML file contains Markdown | The wrong format guide ran | Repeat the request with the format named in plain words, such as "as JSON" |
| No path or score appears in the reply | The export did not verify | Treat the prompt as undelivered, check that `export/` is writable and send the request again |
| It writes the content instead of a prompt | The request read as a task | Ask for "a prompt that asks an AI to do X" |
| A Visual brief scores zero | The grounding check failed | Name a concrete subject, an audience in a specific moment and one job, then say how the design departs from its category default |
| A Video prompt fails its gate | Camera and subject motion are both missing | Add a camera move and an action verb |
| A Flux or Imagen prompt has no negative prompt | Both platforms ignore negatives | Expected. State what to avoid as a positive description |
| `run_parity.sh` says `can't open file`, or `rule_parity.py` says `no declared pairs` | Both need a shared toolkit that lives only in the parent monorepo | Skip them. The router check in section 5 runs standalone |

---

## 8. RELATED RESOURCES

- [README.md](./README.md): what this system is, how it routes and how it scores
- [AGENTS.md](./AGENTS.md): the entry point, export protocol and wish registry your agent follows
- [sk-prompt-improver/SKILL.md](./sk-prompt-improver/SKILL.md): the router, rules and delivery protocol
- [claude project/README.md](./claude%20project/README.md): upload steps and the smoke-test list for the claude.ai Project
- [SYNC.md](./SYNC.md): how the Project package is kept in step with the skill
- [benchmark/router/README.md](./benchmark/router/README.md): the route contract and its fixtures
