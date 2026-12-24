# Route Contract (executable)

Deterministic characterization of how Prompt Improver routes a request to an
intent, locks the output format and decides whether to ask one comprehensive
question, so routing behavior is testable without invoking a model. The
skill and project kernels are written against this contract; claude.ai still
interprets prose stochastically, so live adherence testing remains
mandatory.

## Files

- `route_contract.py` — the deterministic router (plain-word wishes, topic
  questions, one primary intent, independent format lock, disambiguation,
  resources, schema).
- `fixtures.json` — the expected route objects (test oracle).
- `kernel_parity.py`: the kernel-copy gate, proving the kernel's one python
  fence under `## 8. ROUTER CODE` equals `ROUTER.md`'s Smart Router
  Pseudocode with its comments removed.
- `run_fixtures.sh`: gate runner, exiting 0 only when the fixtures and the
  kernel parity gate both pass.

## Run

```bash
bash run_fixtures.sh
# or directly:
python3 route_contract.py fixtures.json
python3 kernel_parity.py
# or inspect a single request:
python3 route_contract.py 'keep it short but this needs a deep and complex multi-step strategic rewrite'
```

## Kernel parity

The Claude Project kernel ends with `## 8. ROUTER CODE`, one python fence
holding the skill's Smart Router Pseudocode with its comments removed,
because a Project reads its kernel on every turn and retrieves Knowledge
only by relevance. `kernel_parity.py` proves the fence equals the `ROUTER.md`
block byte for byte after the strip and keeps the same syntax tree, so a
hand edit to either copy fails `run_fixtures.sh` with the first differing
line named.

## Route object

Every request resolves to one stable object:

```json
{
  "intent": "SHORT",
  "energy": "quick",
  "scorer": "CLEAR",
  "format": "markdown",
  "source": "explicit",
  "needs_disambiguation": false,
  "resources": [
    "references/depth-framework.md",
    "references/interactive-mode.md",
    "references/patterns-evaluation.md",
    "assets/framework-pattern-library.md",
    "assets/format-guide-markdown.md"
  ]
}
```

The schema rejects unknown or duplicate fields, so the manifest cannot
drift silently from the contract. `source` records how the route was found:
`explicit` when the user plainly named the intent in words, `semantic` when
a topic word or the default rule derived it, `fallback` when nothing fired.

## Decision rules (durable rationale)

- **Plain-word wishes**: a wish in the user's own words selects an intent.
  "keep it short", "go deep", "just clean it up", "a prompt for a photo of
  ...", "a UI concept for v0" and "as JSON" all route. Patterns match on
  word boundaries, never as substrings, so "quick" is not in "quicksand".
  English and Dutch count the same, short forms people type (pic, img, vid,
  pls, u, asap) read as the words they stand for, and a negator within two
  words cancels a match, but only inside its own clause, so "this is not a
  quick one" and "no JSON please" switch nothing on.
- **A word about the subject is not a wish**: "raw data" is a subject, not a
  raw wish, and "our quick checkout" is ordinary prompt work. An energy word
  right before "prompt" ("a deep prompt", "korte prompt") is the wish.
  Behind "prompt" with its own noun ("a prompt for short stories") it is
  the subject.
- **One primary intent, a stated wish wins**: a plainly stated wish beats
  general prompt work, so `keep it short but this needs a deep and complex
  multi-step strategic rewrite` binds SHORT. Raw wins over every other wish
  because it asks for no enhancement at all. A medium wish (image, video,
  UI concept) wins over an energy wish (quick, deep) because it names the
  deliverable. No second intent loads a second resource lane.
- **Wishes that pull against each other take the default**: two wishes on
  the energy axis (quick and thorough) are not silently resolved to either
  one. They take the normal default and the reply names it as an open item.
- **Conflicting deliverables ask, they do not guess**: two wishes for really
  different deliverables in the same request (an image prompt and a video
  prompt) route to INTERACTIVE so the user names the one they meant.
- **Questions about the system come next**: with no wish fired, a question
  about frameworks, scoring or the thinking method routes to its meta
  intent. With nothing fired, anything that asks for a prompt, improves
  one, describes a task or names a work product takes the default text lane.
- **Format is an independent axis**: "as JSON", "in YAML" and "as markdown"
  lock the output format on their own axis and never compete with the mode
  intent for the primary route. A bare "as JSON" with no work named still
  falls back to INTERACTIVE for the intent while `format` stays `"json"`
  and the JSON guide still loads. "no JSON please" locks nothing, and "for
  our API" names no format and stays Markdown with an open item.
- **Only the user's own words route**: `strip_source_prompt()` sets a pasted
  prompt aside before wish and topic detection: fenced blocks, quoted
  spans of three or more words and, when neither is present, the text after a
  `prompt:` style lead-in. A one-word quote such as `"midjourney"` stays, so
  it still routes. A request whose only content is a pasted prompt, with no
  other signal left, routes to IMPROVE through `semantic`.
- **Disambiguation gate**: a request with no wish, no topic question and no
  pasted prompt routes to INTERACTIVE with `needs_disambiguation=true`, so
  the router asks one comprehensive question in plain words instead of
  inventing the mode.
- **Energy and scorer are derived, not detected**: each intent carries one
  fixed DEPTH energy level and one fixed scorer (`CLEAR` for the text
  family, `EVOKE` for Visual/MagicPath, `VISUAL` for Image/Video, `None`
  for Raw and the meta/topic intents Framework, Scoring, Interactive and
  Thinking, which are informational routes, not a gated deliverable).
- **Runtime discovery + guarded loading**: every routing call resolves
  resource names against the live `references/*.md` and `assets/*.md`
  inventory (discover, existence-check, dedupe). A renamed or deleted
  reference degrades to a smaller resource set instead of a dead path or
  crash. Missing bases contribute nothing without failing.
