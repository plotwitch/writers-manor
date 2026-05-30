"""
exorcise.py — Prose Exorcism Engine
Ported from plotwitch.py and expanded with the full AI Writing Tics & Constraint Reference.
Vesper uses this to strip AI-isms from submitted text.
"""

import re
from dataclasses import dataclass, field
from typing import List


@dataclass
class ExorcismResult:
    original: str
    cleaned: str
    flags: List[dict] = field(default_factory=list)

    def to_dict(self):
        return {
            "original": self.original,
            "cleaned": self.cleaned,
            "flag_count": len(self.flags),
            "flags": self.flags,
            "verdict": self._verdict(),
        }

    def _verdict(self):
        n = len(self.flags)
        if n == 0:
            return "Clean. Either you're a genius or you're lying about writing this yourself."
        if n <= 3:
            return f"{n} pattern(s) flagged. Salvageable. Go fix them."
        if n <= 7:
            return f"{n} patterns flagged. This draft has a heartbeat but needs the machine scrubbed out of it."
        return f"{n} patterns flagged. We're doing last rites, not light editing. Start over and mean it this time."


# ---------------------------------------------------------------------------
# LEXICAL TICS — Tier 1 (statistically overrepresented in AI text)
# ---------------------------------------------------------------------------
TIER1_WORDS = {
    r"\bdelve\b": "dig into",
    r"\btapestry\b": "mix",
    r"\bmultifaceted\b": "complex",
    r"\bnuanced\b": "subtle",
    r"\blandscape\b": "field",       # metaphorical use
    r"\bcomprehensive\b": "thorough",
    r"\bpivotal\b": "key",
    r"\bcrucial\b": "important",
    r"\bleverage\b": "use",          # verb use
    r"\brobust\b": "solid",
    r"\bstreamline\b": "simplify",
    r"\butilize\b": "use",
    r"\bfacilitate\b": "help",
    r"\bunpack\b": "examine",
    r"\bnavigate\b": "handle",       # metaphorical
}

# Tier 2 buzzwords — flag but don't auto-replace (too context-dependent)
TIER2_WORDS = [
    "unlock", "transform", "revolutionize", "unprecedented", "seamless",
    "cutting-edge", "next-generation", "supercharge", "harness", "optimize",
    "elevate", "innovative", "scalable", "agile", "dynamic", "proactive",
    "paradigm", "realm", "endeavor", "paramount", "underscore", "propel",
    "catalyst", "cornerstone", "noteworthy", "heartfelt", "unwavering",
    "profound", "foster", "ignite", "empower", "vibrant", "testament",
    "game-changer", "future-proof",
]

# ---------------------------------------------------------------------------
# PHRASAL TICS
# ---------------------------------------------------------------------------
SYCOPHANTIC_OPENERS = [
    r"great question[!.]?",
    r"absolutely[!.]?",
    r"certainly[!,]",
    r"of course[!,]",
    r"that['']s a (really |very )?(great|good|thoughtful|interesting) (question|point|observation)",
    r"i['']d be happy to",
    r"i['']m thrilled to share",
    r"exciting news[!.]?",
    r"fascinating[!.]?",
]

THROAT_CLEARERS = [
    r"it['']s worth noting that",
    r"it['']s important to note that",
    r"it['']s important to remember that",
    r"it['']s worth mentioning",
    r"it should be noted that",
    r"this means that",
    r"this suggests that",
    r"this highlights the need for",
    r"this underscores the importance of",
    r"generally speaking",
    r"moving forward",
    r"at the end of the day",
]

TEMPORAL_OPENERS = [
    r"in today['']s fast.paced world",
    r"in today['']s rapidly evolving",
    r"as the world continues to evolve",
    r"in an increasingly \w+ world",
    r"in the dynamic landscape of",
    r"as technology continues to advance",
    r"in recent years,",
]

FAUX_INSIDER = [
    r"here['']s the thing[:\.]?",
    r"here['']s the truth[:\.]?",
    r"here['']s what nobody tells you",
    r"here['']s what most people get wrong",
    r"here['']s the secret[:\.]?",
    r"and honestly\??",
    r"hot take[:\.]?",
    r"but here['']s the thing[:\.]?",
    r"you['']re not imagining it\.",
    r"real talk[:\.]?",
    r"no fluff\.",
    r"i get it\.",
]

FORMAL_TRANSITIONS = [
    r"\bmoreover\b",
    r"\bfurthermore\b",
    r"\bconsequently\b",
    r"\bnotwithstanding\b",
    r"\bin conclusion\b",
    r"\bin summary\b",
    r"\bto summarize\b",
    r"\bultimately\b",
    r"\bgenerally speaking\b",
    r"\bmoving forward\b",
]

CLOSING_TRAPS = [
    r"in conclusion,",
    r"the bottom line is",
    r"ultimately,\s+\w",
    r"to summarize,",
    r"in summary,",
]

HIGH_FREQ_PHRASES = [
    r"provide[sd]? a valuable insight",
    r"left an indelible mark",
    r"play[sed]* a significant role in shaping",
    r"an unwavering commitment",
    r"a stark reminder",
    r"gain a comprehensive understanding",
    r"a nuanced understanding",
    r"provide[sd]? valuable insights",
]

# ---------------------------------------------------------------------------
# STRUCTURAL TICS (from plotwitch.py + expanded)
# ---------------------------------------------------------------------------
NEGATIVE_CONTRAST = [
    (r"Not\s+[^.]+\.\s*Not\s+[^.]+\.", "[ACTION BEAT REQUIRED: Insert direct physical action]"),
    (r"Not\s+[^,]+,\s*(but|rather|instead)\s+[^.]+\.", "[ASSERTION REQUIRED: State directly what is happening]"),
    (r"It['']s not [^,]+,\s*it['']s [^.]+\.", "[CONTRAST TRAP: State the thing directly. Don't define it by what it isn't.]"),
    (r"This isn['']t about [^;]+;\s*it['']s about [^.]+\.", "[CONTRAST TRAP: Make the claim. Cut the frame.]"),
    (r"Not just [^—]+—\s*it['']s also [^.]+\.", "[CONTRAST TRAP: Pick the stronger claim and commit to it.]"),
]

# ---------------------------------------------------------------------------
# ABSOLUTE ASSERTIONS (from plotwitch.py)
# ---------------------------------------------------------------------------
ABSOLUTES = {
    r"\bwill absolutely\b": "may",
    r"\bundoubtedly\b": "perhaps",
    r"\bcertainly\b": "likely",
    r"\bis obviously\b": "appears to be",
}

# ---------------------------------------------------------------------------
# FALSE EMPATHY (from plotwitch.py)
# ---------------------------------------------------------------------------
FALSE_EMPATHY = [
    r"I (completely )?understand( your difficulty)?",
    r"I (completely )?comprehend( your difficulty)?",
    r"It makes sense that",
    r"I am here to help",
    r"I validate your",
    r"you['']re not alone in (feeling|thinking) this",
    r"I hear you",
]

# ---------------------------------------------------------------------------
# REDUCED PARTICIPIAL ENDINGS — the hidden AI syntactic fingerprint
# ---------------------------------------------------------------------------
PARTICIPIAL_ENDING = re.compile(
    r",\s+[a-z]+ing\s+[a-z\s]+\.",
    re.IGNORECASE
)

# ---------------------------------------------------------------------------
# EM DASH OVERUSE
# ---------------------------------------------------------------------------
EM_DASH = re.compile(r"—")


# ---------------------------------------------------------------------------
# MAIN FUNCTION
# ---------------------------------------------------------------------------
def exorcise_prose(text: str) -> ExorcismResult:
    result = ExorcismResult(original=text, cleaned=text)

    def flag(category, detail, replacement=None):
        result.flags.append({"category": category, "detail": detail, "replacement": replacement})

    def apply_sub(pattern, replacement, category, detail, flags=re.IGNORECASE):
        nonlocal result
        if re.search(pattern, result.cleaned, flags):
            result.cleaned = re.sub(pattern, replacement, result.cleaned, flags=flags)
            flag(category, detail, replacement)

    # --- Tier 1 lexical replacements ---
    for pattern, replacement in TIER1_WORDS.items():
        word = pattern.replace(r"\b", "")
        apply_sub(pattern, replacement, "Lexical Tic (Tier 1)",
                  f"'{word}' replaced with '{replacement}' (appears 10-48x more in AI text)")

    # --- Tier 2 buzzwords (flag only, no auto-replace) ---
    for word in TIER2_WORDS:
        if re.search(r"\b" + word + r"\b", result.cleaned, re.IGNORECASE):
            flag("Lexical Tic (Tier 2)", f"'{word}' is a high-frequency AI buzzword. Find a specific, concrete word.")

    # --- Absolute assertions ---
    for pattern, replacement in ABSOLUTES.items():
        apply_sub(pattern, replacement, "Absolute Assertion",
                  f"Replaced '{pattern}' with '{replacement}'. AI over-certifies.")

    # --- False empathy ---
    for pattern in FALSE_EMPATHY:
        apply_sub(pattern, "[FALSE EMPATHY STRIPPED]", "False Empathy",
                  "Algorithmic warmth detected. Replace with analytical friction.")

    # --- Sycophantic openers ---
    for pattern in SYCOPHANTIC_OPENERS:
        apply_sub(r"^" + pattern, "[SYCOPHANTIC OPENER CUT]", "Sycophancy",
                  "The text opened by seeking approval. Cut it. Start with the point.")

    # --- Throat-clearers ---
    for pattern in THROAT_CLEARERS:
        apply_sub(pattern, "[THROAT-CLEARER CUT]", "Throat-Clearer",
                  "This phrase announces that something is about to be said. Just say it.")

    # --- Temporal openers ---
    for pattern in TEMPORAL_OPENERS:
        if re.search(pattern, result.cleaned, re.IGNORECASE):
            flag("Temporal Opener", "Document opens by describing the world as fast-paced/evolving/dynamic. Start in medias res.")

    # --- Faux-insider hooks ---
    for pattern in FAUX_INSIDER:
        apply_sub(pattern, "[FAUX INTIMACY CUT]", "Faux-Insider Hook",
                  "This phrase simulates insider knowledge. It isn't any. Cut it.")

    # --- Negative contrast traps ---
    for pattern, replacement in NEGATIVE_CONTRAST:
        apply_sub(pattern, replacement, "Contrast Trap",
                  "Defining something by what it isn't. Make the direct claim.")

    # --- High-frequency phrases ---
    for pattern in HIGH_FREQ_PHRASES:
        apply_sub(pattern, "[FLAGGED PHRASE]", "High-Frequency AI Phrase",
                  f"This construction appears 100x+ more often in AI text than human writing.")

    # --- Closing traps ---
    for pattern in CLOSING_TRAPS:
        if re.search(pattern, result.cleaned, re.IGNORECASE):
            flag("Closing Trap", "Text ends with a summary of itself. The ending should arrive, not announce itself.")

    # --- Formal transitions (flag clusters) ---
    transition_count = sum(
        1 for p in FORMAL_TRANSITIONS
        if re.search(p, result.cleaned, re.IGNORECASE)
    )
    if transition_count >= 2:
        flag("Formal Transition Cluster",
             f"{transition_count} formal connectives found (Moreover, Furthermore, etc.). "
             "Human writers say 'also' or just start the next sentence.")

    # --- Participial endings (flag, don't replace) ---
    participial_matches = PARTICIPIAL_ENDING.findall(result.cleaned)
    if len(participial_matches) >= 2:
        flag("Reduced Participial Endings",
             f"{len(participial_matches)} sentences end with ', [verb]-ing [noun]'. "
             "This is one of the most diagnostic AI syntactic fingerprints. Vary your sentence endings.")

    # --- Em dash overuse ---
    em_count = len(EM_DASH.findall(result.cleaned))
    if em_count > 2:
        flag("Em Dash Overuse",
             f"{em_count} em dashes found. More than 2 per passage is a documented AI signal. "
             "Use periods and commas like a person.")

    return result
e a person.")

    return result
