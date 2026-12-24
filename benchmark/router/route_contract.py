#!/usr/bin/env python3
# ───────────────────────────────────────────────────────────────
# COMPONENT: ROUTE CONTRACT
# ───────────────────────────────────────────────────────────────

"""Deterministic route contract for the Barter Prompt Improver skill.

Characterizes a request into one stable route object so intent routing,
format locking and disambiguation behavior are testable without invoking a
model. This is the executable oracle the skill and project kernels are
written against; it is not a claim about what claude.ai executes
internally.

People write in normal sentences, in English or Dutch, so the router reads
wishes in plain words instead of command tokens. A pasted prompt is set
aside first, then a plainly stated wish (raw, quick, deep, image, video,
UI concept, MagicPath) wins, then a question about frameworks, scoring or
the thinking method, then general prompt work as the default for anything
that asks for a prompt, describes a task or names a work product. A word
about the subject is not a wish about the way of working. A generic word
such as "prompt" never outvotes a specific wish in the same sentence.
Negation counts, but only inside its own clause. Matching happens on word
boundaries only. Two wishes that pull against each other take the normal
default and the reply names it. Two wishes for really different
deliverables keep the asking behavior. Mode and output format are
independent axes and never steal each other's decision. Every decision
here is deterministic and fixture-checkable.

Python 3.9 compatible.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

# ───────────────────────────────────────────────────────────────
# 1. NORMALIZATION (OLD HABIT TOKENS AND CURLY APOSTROPHES READ AS PLAIN TEXT)
# ───────────────────────────────────────────────────────────────

_DOLLAR_WORD_RE = re.compile(r"\$([A-Za-z]{2,})")
_DOLLAR_LETTER_RE = re.compile(r"\$[A-Za-z](?![A-Za-z])")

def normalize_text(text: str) -> str:
    """Return the request with habit tokens and phone apostrophes read as plain text."""
    # One pass at the start of routing: drop the $ before a word of two or more
    # letters so $quick reads as quick, remove a $ with one letter whole, leave
    # $49 alone, and read the curly apostrophes phones type as straight ones,
    # before any matching and any negation check.
    text = _DOLLAR_WORD_RE.sub(r"\1", text or "")
    text = _DOLLAR_LETTER_RE.sub("", text)
    return text.replace("‘", "'").replace("’", "'")


# ───────────────────────────────────────────────────────────────
# 2. ROUTE OBJECT SCHEMA (FIXED FIELD SET; UNKNOWN OR DUPLICATE FIELDS REJECT)
# ───────────────────────────────────────────────────────────────

ROUTE_FIELDS = [
    "intent", "energy", "scorer", "format", "source", "needs_disambiguation",
    "resources",
]

INTENT_VALUES = [
    "RAW", "TEXT", "IMPROVE", "REFINE", "SHORT", "DEEP", "VISUAL", "MAGICPATH",
    "IMAGE", "VIDEO", "FRAMEWORK", "SCORING", "INTERACTIVE", "THINKING",
]
ENERGY_VALUES = ["raw", "quick", "standard", "deep", "creative"]
SCORER_VALUES = ["CLEAR", "EVOKE", "VISUAL"]  # None is also legal (see below)
FORMAT_VALUES = ["markdown", "json", "yaml"]
# "explicit" means the user plainly named the intent in words, "semantic"
# means a topic word or the default rule derived it, "fallback" means
# nothing fired and the router asks one question.
SOURCE_VALUES = ["explicit", "semantic", "fallback"]


# ───────────────────────────────────────────────────────────────
# 3. ENERGY, SCORER AND RESOURCE MAPS (DERIVED, NOT DETECTED)
# ───────────────────────────────────────────────────────────────

ENERGY_MAP: Dict[str, str] = {
    "RAW": "raw", "TEXT": "standard", "IMPROVE": "standard", "REFINE": "standard",
    "SHORT": "quick", "DEEP": "deep", "VISUAL": "creative", "MAGICPATH": "creative",
    "IMAGE": "creative", "VIDEO": "creative", "FRAMEWORK": "standard",
    "SCORING": "standard", "INTERACTIVE": "standard", "THINKING": "standard",
}
SCORER_MAP: Dict[str, Optional[str]] = {
    "RAW": None, "TEXT": "CLEAR", "IMPROVE": "CLEAR", "REFINE": "CLEAR",
    "SHORT": "CLEAR", "DEEP": "CLEAR", "VISUAL": "EVOKE", "MAGICPATH": "EVOKE",
    "IMAGE": "VISUAL", "VIDEO": "VISUAL", "FRAMEWORK": None, "SCORING": None,
    "INTERACTIVE": None, "THINKING": None,
}


# ───────────────────────────────────────────────────────────────
# 4. RUNTIME DISCOVERY + GUARDED LOADING (RESILIENT ROUTER MECHANICS)
# ───────────────────────────────────────────────────────────────
# Resource names below are resolved against the actual skill inventory at
# every call, so a renamed or deleted reference degrades to a smaller
# resource set instead of a dead path or a crash. This mirrors the canonical
# smart-router resilience pattern: discover, guard, dedupe, fall back.
SKILL_ROOT = Path(__file__).resolve().parent.parent.parent / "sk-prompt-improver"
RESOURCE_BASES = ("references", "assets")

ALWAYS = ["references/depth-framework.md", "references/interactive-mode.md"]
RESOURCE_MAP: Dict[str, List[str]] = {
    "RAW": [],
    "TEXT": [
        "references/patterns-evaluation.md", "assets/framework-pattern-library.md", "assets/format-guide-markdown.md"
    ],
    "IMPROVE": [
        "references/patterns-evaluation.md", "assets/framework-pattern-library.md", "assets/format-guide-markdown.md"
    ],
    "REFINE": [
        "references/patterns-evaluation.md", "assets/framework-pattern-library.md", "assets/format-guide-markdown.md"
    ],
    "SHORT": [
        "references/patterns-evaluation.md", "assets/framework-pattern-library.md", "assets/format-guide-markdown.md"
    ],
    "DEEP": [
        "references/patterns-evaluation.md", "assets/framework-pattern-library.md", "assets/format-guide-markdown.md"
    ],
    "VISUAL": ["references/visual-mode.md", "assets/visual-mode-library.md", "references/patterns-evaluation.md"],
    "MAGICPATH": ["references/visual-mode.md", "assets/visual-mode-library.md", "references/patterns-evaluation.md"],
    "IMAGE": ["references/image-mode.md", "assets/image-mode-library.md", "references/patterns-evaluation.md"],
    "VIDEO": ["references/video-mode.md", "assets/video-mode-library.md", "references/patterns-evaluation.md"],
    "FRAMEWORK": ["references/patterns-evaluation.md", "assets/framework-pattern-library.md"],
    "SCORING": ["references/patterns-evaluation.md"],
    "INTERACTIVE": [],
    "THINKING": ["references/patterns-evaluation.md"],
}
FORMAT_GUIDE: Dict[str, str] = {
    "json": "assets/format-guide-json.md",
    "yaml": "assets/format-guide-yaml.md",
    "markdown": "assets/format-guide-markdown.md",
}


def discover_resource_inventory() -> Set[str]:
    """Return routable markdown paths under references/ and assets/.

    Returns package-relative posix paths (for example
    ``references/depth-framework.md``) so the maps above resolve directly.
    A missing base contributes nothing instead of raising.
    """
    inventory: Set[str] = set()
    for base_name in RESOURCE_BASES:
        base = SKILL_ROOT / base_name
        if not base.exists():
            continue
        for path in base.rglob("*.md"):
            if path.is_file():
                inventory.add(path.relative_to(SKILL_ROOT).as_posix())
    return inventory


def guard_resources(names: List[str], inventory: Set[str]) -> List[str]:
    """Keep only resources that exist in the current inventory, dedupe, keep order."""
    seen: Set[str] = set()
    kept: List[str] = []
    for name in names:
        if name in inventory and name not in seen:
            seen.add(name)
            kept.append(name)
    return kept



# ───────────────────────────────────────────────────────────────
# 5. SOURCE PROMPT STRIPPING + MATCHING VIEW
# ───────────────────────────────────────────────────────────────

# The prompt the user pasted is the thing to improve, never a routing signal:
# its words describe the target AI's task, so "photo" or "clip" inside it must
# not bind Image or Video. Fenced blocks and quoted spans of three or more
# words are removed, and when neither is present, the text after a
# "prompt:" lead-in up to the next blank line is removed instead. A quoted
# span of one or two words is the user naming something, such as a platform,
# so it stays.
_FENCE_RE = re.compile(r"(`{3}|~{3}).*?(?:\1|\Z)", re.S)
_QUOTE_RE = re.compile(r"\"([^\"]*)\"|\u201c([^\u201d]*)\u201d")
_LEAD_IN_RE = re.compile(r"(\bprompt\b(?:\s+is)?\s*:)[^\n]*(?:\n(?![ \t]*\n)[^\n]*)*", re.I)
SOURCE_QUOTE_MIN_WORDS = 3
_QUOTE_CHARS_RE = re.compile(r"[\"\u201c\u201d]")


def strip_source_prompt(text: str) -> Tuple[str, bool]:
    """Return the user's own words and whether a pasted prompt was removed."""
    original = text or ""
    own = _FENCE_RE.sub(" ", original)

    def drop_quote(match: "re.Match[str]") -> str:
        """Blank a quoted source passage long enough to count as quoted, keep a short one."""
        quoted = match.group(1) if match.group(1) is not None else match.group(2)
        return " " if len(quoted.split()) >= SOURCE_QUOTE_MIN_WORDS else match.group(0)

    own = _QUOTE_RE.sub(drop_quote, own)
    if own == original:
        own = _LEAD_IN_RE.sub(lambda match: match.group(1), own)
    return own, own != original


def matching_view(own: str) -> str:
    """Lowercase the user's own words and drop quote marks so patterns read across them.

    A one-word quote such as "midjourney" stays in the own words after
    stripping, and its quote marks would otherwise sit between the platform
    word and the word a pattern expects next to it.
    """
    return _QUOTE_CHARS_RE.sub("", (own or "").lower())



# ───────────────────────────────────────────────────────────────
# 6. NEGATION
# ───────────────────────────────────────────────────────────────

_NEGATORS = ("not", "no", "never", "none", "without", "geen", "niet", "don't", "doesn't", "didn't", "isn't", "aren't", "wasn't", "weren't", "can't", "cannot", "won't", "wouldn't", "shouldn't", "couldn't")
_NEGATION_RE = re.compile(r"\b(?:" + "|".join(_NEGATORS) + r")\b(?:\s+[\w'-]+){0,2}\s*$")
_CLAUSE_END_RE = re.compile(r"[,.;:!?\n]")

def _negated(view: str, start: int) -> bool:
    """Whether a negator sits within two words before the match at `start`, inside its own clause."""
    return bool(_NEGATION_RE.search(_CLAUSE_END_RE.split(view[:start])[-1]))


# ───────────────────────────────────────────────────────────────
# 7. WISH AND TOPIC PATTERNS (WORD BOUNDARIES ONLY, NEVER SUBSTRINGS)
# ───────────────────────────────────────────────────────────────

_PREPS = r"for|in|on|using|with|via|voor|met"
_ASK = r"(?:i\s+need|i\s+want|we\s+need|make\s+me|give\s+me|write\s+me|create\s+me|get\s+me)"
_IMAGE_PLATFORMS = r"midjourney|dall-e|dalle|stable\s+diffusion|sdxl|flux\s+2|flux|imagen|nano\s+banana|seedream|ideogram|leonardo|firefly"
_VIDEO_PLATFORMS = r"runway|sora|kling|veo|pika|luma|ray3|minimax|hailuo|seedance|omnihuman|wan|gen-4"
_UI_PLATFORMS = r"lovable|aura|bolt|v0|v0\.dev"
_UI_WORDS = r"prompt|design|concept|ui|app|screen|page|dashboard"
_IMAGE_WORDS = r"photo|picture|image|portrait|shot|illustration|illustratie|logo|artwork|drawing|pic|img|\w*foto|\w*afbeelding|\w*plaatje|\w*tekening|\w*portret"
_VIDEO_WORDS = r"clip|video|motion|animation|footage|reel|film|vid|animatie|opname|\w*film|\w*video"
_PLURAL = r"(?:'s?|s|en)?"
_ANIMATE = r"animate\w*|animee?r\w*|mov(?:e|es|ing)|beweg\w*"
# A request to animate or move an existing picture is Video, also without the
# word prompt. The picture inside such a phrase is the source material, not
# the deliverable, so an Image match inside the phrase never counts.
_ANIMATE_PATTERNS = [
    r"\b(?:" + _ANIMATE + r")\b\s+(?:this|that|the|my|our|deze|het|een)\b[^.!?,;:\n]{0,30}?\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\b",
    r"\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\b[^.!?,;:\n]{0,30}?\b(?:" + _ANIMATE + r")\b",
]

WISH_PATTERNS = {
    "RAW": {"explicit": [
        r"\braw\b(?=[^a-z]*(?:mode\b|please\b|pls\b|$))",
        r"\b(?:keep\s+it|go|stay)\s+raw\b",
        r"\bjust\s+clean\b",
        r"\b(?:only|just)\s+fix\b",
        r"\b(?:change\s+nothing|(?:do\s+not|don'?t)\s+change)\b",
        r"\bno\s+(?:scoring|questions?|validation)\b",
        r"\balleen\s+(?:de\s+)?typefouten\b",
        r"\bpassthrough\b",
    ], "semantic": []},
    "SHORT": {"explicit": [
        r"\b(?:keep|make)\s+it\s+(?:quick|short|brief|simple)\b",
        r"\b(?:a\s+)?quick\s+(?:version|draft|pass|look|edit|rewrite|summary|one)\b",
        r"\b(?:quickly|shorter|concise|shorten(?:ed|ing|s)?|korter(?:e)?|asap|haast|(?:even\s+)?snel)\b",
        r"\bshort\s+version\b",
        r"^\s*(?:short|quick)\b(?=[^a-z]*(?:please\b|pls\b|[.!?]*$))",
        r"\b(?:short|quick|kort)\s*(?:(?:please|pls|graag)\s*)?[.!?]*$",
        r"\bcut\s+(?:it|this|them)\s+down\b",
        r"\bminor\s+(?:tweak|change|edit|adjustment)s?\b",
        r"\brough\s+(?:version|draft|pass|outline|cut)\b",
        r"\bhou(?:d)?\s+het\s+(?:snel|kort|brief)\b",
        r"\b(?:snel|kort)(?:e)?\s+(?:versie|draft|samenvatting)\b",
        r"\b(?:short|quick|brief|korte?|snelle?)\s+prompt\b",
    ], "semantic": []},
    "DEEP": {"explicit": [
        r"\b(?:go\s+deep|ga\s+diep|deep\s+dive)\b",
        r"\bthink\s+(?:it|this|that)\s+through\b",
        r"\b(?:thorough(?:ly)?|grondig(?:e)?|comprehensive)\b",
        r"\b(?:is|are|was|were|be|been|'s)\s+complex\b",
        r"^\s*deep\b",
        r"\bdeep\s*[.!?]*$",
        r"\b(?:deep|diepe?)\s+prompt\b",
    ], "semantic": []},
    "REFINE": {"explicit": [
        r"\b(?:refin(?:e|es|ing)|optimis(?:e|es|ed|ing)|optimiz(?:e|es|ed|ing)|verfijn(?:en|de|dt)?)\b",
    ], "semantic": []},
    "TEXT": {"explicit": [r"\b(?:text|prompt)\s+mode\b", r"^\s*text\b"], "semantic": []},
    "IMPROVE": {"explicit": [r"\bimprove\s+mode\b"], "semantic": []},
    "VISUAL": {"explicit": [
        r"\bui\s+(?:concept|design|prompt|mockup|wireframe)\b",
        r"\b(?:landing\s+page|dashboard|interface|screen|mockup|wireframe|website|web\s+app|page)\s+(?:design|concept|prompt|mockup|wireframe)\b",
        r"\bdesign\s+(?:a|an|the|my|our)?\s*[\w-]*\s*(?:dashboard|landing\s+page|interface|screen|app|website|ui|page|mockup|wireframe|concept|prototype)\b",
        r"\b(?:lovable|aura|bolt|v0)\s+(?:" + _UI_WORDS + r")\b",
        r"\b(?:(?:" + _UI_WORDS + r")\s+)?(?:" + _PREPS + r")\s+(?:" + _UI_PLATFORMS + r")\b",
    ], "semantic": []},
    "MAGICPATH": {"explicit": [], "semantic": [
        r"\bmagic\s?path\b",
        r"\b(?:multi-page\s+flow|user\s+journey|pathfinding)\b",
    ]},
    "IMAGE": {"explicit": [
        r"\b" + _ASK + r"\s+(?:an?\s+)?image\s+prompt\b",
        r"^\s*image\b",
        r"\bimage\s*[.!?]*$",
    ], "semantic": [
        r"\bimage\s+prompt\b",
        r"\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\s+(?:of|van)\b",
        r"\b(?:" + _IMAGE_WORDS + r")" + _PLURAL + r"\s*[.!?]*$",
        r"\b(?:" + _IMAGE_PLATFORMS + r")\s+prompt\b",
        r"\b(?:prompt\s+)?(?:" + _PREPS + r")\s+(?:an?\s+|een\s+)?(?:" + _IMAGE_PLATFORMS + r")\b",
        r"^\s*(?:" + _IMAGE_PLATFORMS + r")\s*[.!?]*\s*$",
    ]},
    "VIDEO": {"explicit": [
        r"\b" + _ASK + r"\s+(?:an?\s+)?video\s+prompt\b",
        r"^\s*video\b",
        r"\bvideo\s*[.!?]*$",
    ] + _ANIMATE_PATTERNS, "semantic": [
        r"\bvideo\s+prompt\b",
        r"\b(?:image|foto|afbeelding|picture|pic)\s+(?:to|naar)\s+video\b",
        r"\b(?:" + _VIDEO_WORDS + r")" + _PLURAL + r"\s+(?:of|van)\b",
        r"\b(?:" + _VIDEO_PLATFORMS + r")\s+(?:" + _VIDEO_WORDS + r")" + _PLURAL + r"\b",
        r"\b(?:prompt\s+)?(?:" + _PREPS + r")\s+(?:an?\s+|een\s+)?(?:" + _VIDEO_PLATFORMS + r")\b",
        r"\bmotion[-\w]*\s+(?:clip|video|shot|sequence)\b",
        r"^\s*(?:" + _VIDEO_PLATFORMS + r")\s*[.!?]*\s*$",
    ]},
}


META_PATTERNS = [
    ("FRAMEWORK", [
        r"\b(?:frameworks?|rcaf|costar|tidd-ec|cidi|crispe|risen)\b",
        r"\b(?:the\s+)?(?:craft|race)\s+(?:method|framework|approach)\b",
    ]),
    ("SCORING", [
        r"\b(?:scor(?:e|es|ed|ing|er|ers)|ratings?|assessments?|evaluat(?:e|es|ed|ing|ion))\b",
        r"\b(?:clear|evoke|visual)\s+(?:score|scoring|gate|rubric)\b",
    ]),
    ("THINKING", [
        r"\b(?:depth\s+thinking|thinking\s+(?:method|framework|process|phases?)|depth\s+(?:framework|method|phases?|energy|flow)|rigou?r|cognitive)\b",
    ]),
    ("INTERACTIVE", [
        r"\b(?:conversation|clarif(?:y|ies|ied|ication)|dialog(?:ue)?|gather|interactive|ask\s+me|questions?\s+first)\b",
    ]),
]


FORMAT_PATTERNS = [
    r"\b(?:as|in|to|into|als)\s+(json|yaml|markdown)\b",
    r"\b(json|yaml|markdown)\s+(?:please|pls|format)\b",
    r"^\s*(json|yaml|markdown)\b",
]


ENERGY_INTENTS = ("RAW", "SHORT", "DEEP")
MEDIUM_FAMILY = {"VISUAL": "ui", "MAGICPATH": "ui", "IMAGE": "image", "VIDEO": "video"}

_PROMPT_WORD_RE = re.compile(r"\bprompt\b")
_IMPROVE_VERB_RE = re.compile(
    r"\b(?:improve|improves|improved|enhance|enhances|verbeter|verbeteren"
    r"|make\s+(?:this|it|that|them)\s+better|make\s+better)\b"
)
_TASK_RE = re.compile(
    r"\b(?:something\s+(?:that|to)"
    r"|(?:i|we)\s+(?:need|want)"
    r"|(?:can|could|would)\s+(?:you|u)\s+(?:write|make|create|build|draft|generate)"
    r"|(?:write|make|create|build|draft|generate|give)\s+me\s+(?:a|an|something|the)"
    r"|help\s+me\s+(?:write|create|make|build|draft))\b"
)
# A named work product without the word prompt ("an ad about ...", "a poem
# about ...", "een advertentie voor ...") is a request this system turns into
# a prompt, so it takes the default and no question.
_WORK_PRODUCT_RE = re.compile(
    r"\b(?:ad|advertisement|poem|slogan|tagline|story|blog|article|email|e-mail|newsletter"
    r"|speech|essay|summary|description|caption|letter|pitch|proposal|song"
    r"|advertentie|gedicht|verhaal|artikel|nieuwsbrief|toespraak|samenvatting"
    r"|beschrijving|onderschrift|brief|voorstel|recensie|handleiding)\b"
)


# ───────────────────────────────────────────────────────────────
# 8. DETECTION
# ───────────────────────────────────────────────────────────────

def collect_wishes(view: str) -> Dict[str, Set[str]]:
    """Return the intents whose patterns fired, with the source tags that fired."""
    fired = {}
    spans = [m.span() for p in _ANIMATE_PATTERNS for m in re.finditer(p, view)]
    for intent, tags in WISH_PATTERNS.items():
        for tag, patterns in tags.items():
            if any(not _negated(view, m.start()) and not (intent == "IMAGE" and any(a <= m.start() < b for a, b in spans)) for p in patterns for m in re.finditer(p, view)):
                fired.setdefault(intent, set()).add(tag)
    return fired

def _best_source(tags: Set[str]) -> str:
    """Prefer "explicit" when both a wish and a topic pattern fired for one intent."""
    return "explicit" if "explicit" in tags else "semantic"

def detect_meta(view: str) -> Optional[str]:
    """Return the meta intent a question about the system asks for, if any."""
    for intent, patterns in META_PATTERNS:
        if any(not _negated(view, m.start()) for p in patterns for m in re.finditer(p, view)):
            return intent
    return None

def detect_format(view: str) -> Tuple[str, bool]:
    """Lock the output format from a plain-word wish, independent of the mode."""
    # The first non-negated match in text order wins, so "convert this JSON
    # prompt to YAML" locks YAML and "no JSON please" locks nothing.
    found = [(m.start(), m.group(1)) for p in FORMAT_PATTERNS for m in re.finditer(p, view) if not _negated(view, m.start())]
    if not found:
        return "markdown", False
    return min(found, key=lambda item: item[0])[1], True

def detect_intent(view: str, has_source: bool) -> Tuple[str, str]:
    """Resolve one primary intent and how it was found."""
    # Only the user's own words route, with the pasted prompt removed. Wishes
    # resolve before questions about the system, which resolve before general
    # prompt work. Raw wins over every other wish because it asks for no
    # enhancement at all. A medium wish wins over an energy wish because it
    # names the deliverable. Two energy wishes pull against each other and
    # take the normal default. Two wishes for really different deliverables
    # keep the asking behavior.
    fired = collect_wishes(view)
    energy = [i for i in ENERGY_INTENTS if i in fired]
    medium = [i for i in MEDIUM_FAMILY if i in fired]
    conflict = len(energy) > 1
    if "RAW" in fired and not conflict:
        return "RAW", _best_source(fired["RAW"])
    if len({MEDIUM_FAMILY[i] for i in medium}) > 1:
        return "INTERACTIVE", "fallback"
    if medium:
        pick = "MAGICPATH" if "MAGICPATH" in medium else medium[0]
        return pick, _best_source(fired[pick])
    # Then REFINE, a single energy wish, and the TEXT/IMPROVE wishes, in that order.
    for i in ("REFINE",) + (() if conflict else tuple(energy)) + ("TEXT", "IMPROVE"):
        if i in fired:
            return i, _best_source(fired[i])
    meta = detect_meta(view)
    if meta:
        return meta, "semantic"
    if _PROMPT_WORD_RE.search(view):
        return "TEXT", "semantic"
    if _IMPROVE_VERB_RE.search(view) or has_source:
        return "IMPROVE", "semantic"
    if _TASK_RE.search(view) or _WORK_PRODUCT_RE.search(view):
        return "TEXT", "semantic"
    if conflict:
        return "TEXT", "semantic"
    return "INTERACTIVE", "fallback"


# ───────────────────────────────────────────────────────────────
# 9. ROUTE RESOLUTION + SCHEMA VALIDATION
# ───────────────────────────────────────────────────────────────


def route_request(text: str) -> Dict[str, Any]:
    """Return the route object for a request text."""
    normalized = normalize_text(text)
    own, has_source = strip_source_prompt(normalized)
    view = matching_view(own)
    intent, source = detect_intent(view, has_source)
    fmt, explicit_format = detect_format(view)
    return {
        "intent": intent,
        "energy": ENERGY_MAP[intent],
        "scorer": SCORER_MAP[intent],
        "format": fmt,
        "source": source,
        "needs_disambiguation": intent == "INTERACTIVE",
        "resources": resources_for(intent, fmt, explicit_format),
    }


def resources_for(intent: str, fmt: str, explicit_format: bool) -> List[str]:
    """Return the resource list for a route, guarded against the live inventory."""
    inventory = discover_resource_inventory()
    names = list(ALWAYS) + RESOURCE_MAP.get(intent, [])
    if fmt in ("json", "yaml") or explicit_format:
        names.append(FORMAT_GUIDE[fmt])
    return guard_resources(names, inventory)


def validate_route_object(obj: Dict[str, Any]) -> List[str]:
    """Reject unknown or duplicate fields and invalid enum values.

    Returns a list of violations (empty when the object is schema-valid).
    """
    errors: List[str] = []
    if not isinstance(obj, dict):
        return ["route object is not a dict"]
    if list(obj.keys()) != ROUTE_FIELDS:
        missing = [f for f in ROUTE_FIELDS if f not in obj]
        extra = [k for k in obj if k not in ROUTE_FIELDS]
        if missing:
            errors.append(f"missing fields: {missing}")
        if extra:
            errors.append(f"unknown fields: {extra}")
    if obj.get("intent") not in INTENT_VALUES:
        errors.append(f"bad intent: {obj.get('intent')}")
    if obj.get("energy") not in ENERGY_VALUES:
        errors.append(f"bad energy: {obj.get('energy')}")
    if obj.get("scorer") not in (None,) + tuple(SCORER_VALUES):
        errors.append(f"bad scorer: {obj.get('scorer')}")
    if obj.get("format") not in FORMAT_VALUES:
        errors.append(f"bad format: {obj.get('format')}")
    if obj.get("source") not in SOURCE_VALUES:
        errors.append(f"bad source: {obj.get('source')}")
    if not isinstance(obj.get("needs_disambiguation"), bool):
        errors.append("needs_disambiguation must be a bool")
    if not isinstance(obj.get("resources"), list):
        errors.append("resources must be a list")
    return errors




# ───────────────────────────────────────────────────────────────
# 10. FIXTURE RUNNER
# ───────────────────────────────────────────────────────────────

def load_fixtures(path: str) -> List[Dict[str, Any]]:
    """Return the fixture list read from a JSON manifest."""
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _check_duplicate_json_keys(path: str) -> List[str]:
    """Reject duplicate keys inside any single JSON object in the fixture file.

    json.load silently keeps the last duplicate, which would let a typo'd
    override pass; scan per object so the manifest cannot drift silently.
    """
    def _pairs(pairs: List[Tuple[str, Any]]) -> Dict[str, Any]:
        """Build one JSON object, refusing a key that appears twice."""
        seen: Dict[str, Any] = {}
        for k, v in pairs:
            if k in seen:
                raise ValueError(f"duplicate key {k!r} in object")
            seen[k] = v
        return seen

    errors = []
    with open(path, "r", encoding="utf-8") as fh:
        raw = fh.read()
    try:
        json.loads(raw, object_pairs_hook=_pairs)
    except ValueError as exc:
        errors.append(str(exc))
    return errors


def run_fixtures(fixtures: List[Dict[str, Any]], source_path: Optional[str] = None) -> Tuple[int, List[str]]:
    """Run every fixture and return the failure count and one line per failure.

    Args:
        fixtures: Each fixture's input text and its expected route fields.
        source_path: Fixture manifest path, scanned for duplicate keys when given.
    """
    failures: List[str] = []
    if source_path:
        failures.extend(_check_duplicate_json_keys(source_path))
    for idx, fx in enumerate(fixtures, start=1):
        inp = fx["input"]
        expect = fx["expect"]
        unknown = [k for k in expect if k not in ROUTE_FIELDS]
        if unknown:
            failures.append(f"fixture {idx} unknown expect fields: {unknown}")
        actual = route_request(inp)
        schema_errors = validate_route_object(actual)
        if schema_errors:
            failures.append(f"fixture {idx} schema: {schema_errors}")
            continue
        for field in ROUTE_FIELDS:
            if field not in expect:
                continue
            if actual.get(field) != expect[field]:
                failures.append(
                    f"fixture {idx} field {field}: expected {expect[field]!r}, got {actual.get(field)!r}"
                )
    return len(failures), failures


# ───────────────────────────────────────────────────────────────
# 11. ENTRY POINT
# ───────────────────────────────────────────────────────────────


def main(argv: List[str]) -> int:
    """Run the fixture gate, one request or the self-check, printing its result.

    Returns 0 when every fixture routes as the manifest expects, 1 on any
    mismatch or schema finding and 2 on a usage error or an unparseable
    fixtures file.
    """
    if len(argv) != 2:
        print("usage: route_contract.py <request-or-fixtures.json | --self-check>")
        return 2
    arg = argv[1]
    if arg == "--self-check":
        sample = route_request("improve this prompt")
        errs = validate_route_object(sample)
        print(json.dumps(sample, indent=2, ensure_ascii=False))
        return 0 if not errs else 1
    # A path to a fixtures file runs the gate; anything else is a single
    # request to inspect. Branch on the filesystem so a request string never
    # falls into the fixture loader (open() would raise instead of routing).
    if not Path(arg).is_file():
        obj = route_request(arg)
        errs = validate_route_object(obj)
        print(json.dumps(obj, indent=2, ensure_ascii=False))
        if errs:
            print("SCHEMA ERRORS:", errs, file=sys.stderr)
            return 1
        return 0
    try:
        fixtures = load_fixtures(arg)
    except json.JSONDecodeError as exc:
        print(f"invalid fixtures JSON: {exc}", file=sys.stderr)
        return 2
    count, failures = run_fixtures(fixtures, arg)
    if failures:
        print(f"FAILED {count}/{len(fixtures)}")
        for f in failures:
            print(" -", f)
        return 1
    print(f"PASSED {len(fixtures)}/{len(fixtures)} fixtures")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
