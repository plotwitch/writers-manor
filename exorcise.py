"""
exorcise.py — Prose Exorcism Engine for Vesper Manor
Ported from plotwitch.py and expanded from the AI Writing Tics & Constraint Reference.

Contract: exorcise_prose(text) -> ExorcismResult
  .to_dict() produces:
  {
    "original": str,
    "cleaned":  str,
    "flag_count": int,
    "flags": [{"phrase": str, "category": str, "note": str, "suggestion": str}, ...],
    "verdict": str
  }
"""

import re
from dataclasses import dataclass, field
from typing import List


# ---------------------------------------------------------------------------
# Result type
# ---------------------------------------------------------------------------

@dataclass
class ExorcismResult:
    original: str
    cleaned: str
    flags: List[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "original": self.original,
            "cleaned": self.cleaned,
            "flag_count": len(self.flags),
            "flags": self.flags,
            "verdict": _verdict(len(self.flags)),
        }


def _verdict(n: int) -> str:
    """Vesper's snarky GenX verdict, scaled to flag count."""
    if n == 0:
        return (
            "Clean. Either you're a genius or you're lying about writing this yourself. "
            "I'll allow it. For now."
        )
    if n == 1:
        return "One flag. You got lucky. Fix it before I change my mind."
    if n <= 3:
        return (
            f"{n} flags. Salvageable, barely. Scrub the machine-smell out and call me back."
        )
    if n <= 7:
        return (
            f"{n} patterns flagged. This draft has a heartbeat under all that algorithmic spackle. "
            "Exorcise it properly, then we'll talk."
        )
    if n <= 12:
        return (
            f"{n} flags. I've seen murder scenes with less evidence. "
            "Did you just copy-paste from a chatbot and call it writing?"
        )
    return (
        f"{n} flags. We're doing last rites, not light editing. "
        "Start over, mean it this time, and do not waste my evening again."
    )


# ---------------------------------------------------------------------------
# Pattern tables
# Each entry produces one flag dict: {phrase, category, note, suggestion}
# ---------------------------------------------------------------------------

# ── Filler openers that can be safely stripped (auto-remove) ──────────────
# These add zero meaning. We just cut them and stitch the remainder.
FILLER_OPENERS = [
    (r"\bit is important to note that\b",    "Throat-Clearer"),
    (r"\bit's important to note that\b",     "Throat-Clearer"),
    (r"\bit is worth noting that\b",         "Throat-Clearer"),
    (r"\bit's worth noting that\b",          "Throat-Clearer"),
    (r"\bit is important to remember that\b","Throat-Clearer"),
    (r"\bit's important to remember that\b", "Throat-Clearer"),
    (r"\bit is worth mentioning that\b",     "Throat-Clearer"),
    (r"\bit's worth mentioning\b",           "Throat-Clearer"),
    (r"\bit should be noted that\b",         "Throat-Clearer"),
    (r"\bneedless to say[,]?\b",             "Throat-Clearer"),
    (r"\bgenerally speaking[,]?\b",          "Throat-Clearer"),
    (r"\bthis means that\b",                 "Filler Transition"),
    (r"\bthis suggests that\b",              "Filler Transition"),
]
_FILLER_NOTE = (
    "This phrase announces that something is about to be said instead of just saying it. "
    "Pure filler — automatically removed."
)
_FILLER_SUGGESTION = "Delete the opener entirely and start the sentence with the actual claim."


# ── Flag-only patterns (judgment required, not auto-rewritten) ────────────

# Negative-contrast / antithesis traps — from plotwitch.py + tics doc
NEGATIVE_CONTRAST = [
    {
        "pattern": r"\bnot\s+[^.!?]+\.\s*not\s+[^.!?]+\.",
        "category": "Negative-Contrast Trap",
        "note": (
            "'Not X. Not Y.' staccato defines the thing by absence. "
            "It sounds dramatic but commits to nothing concrete."
        ),
        "suggestion": "Insert a direct action beat or state exactly what IS happening.",
    },
    {
        "pattern": r"\bnot\s+[^,]+,\s*(?:but|rather|instead)\s+[^.!?]+\.",
        "category": "Negative-Contrast Trap",
        "note": "'Not X, but Y' frames the claim as a correction of something never asserted.",
        "suggestion": "State Y directly without the 'Not X' setup.",
    },
    {
        "pattern": r"\bit'?s not (?:just )?[^,—;]+[,—;]\s*it'?s [^.!?]+\.",
        "category": "Negative-Contrast Trap",
        "note": (
            "'It's not X, it's Y' — one of the top-ranked AI writing tells. "
            "Appears in nearly every other paragraph in AI prose."
        ),
        "suggestion": "State Y directly. Cut the 'it's not X' frame entirely.",
    },
    {
        "pattern": r"\bthis isn'?t about [^;.!?]+[;]\s*it'?s about [^.!?]+\.",
        "category": "Negative-Contrast Trap",
        "note": "Binary-opposition framing. Sounds like a LinkedIn carousel slide.",
        "suggestion": "Make the claim. Cut the frame.",
    },
    {
        "pattern": r"\bnot just [^—]+—\s*(?:it'?s )?also [^.!?]+\.",
        "category": "Negative-Contrast Trap",
        "note": "'Not just X — also Y' tries to have the contrast and dodge it simultaneously.",
        "suggestion": "Pick the stronger claim and commit to it.",
    },
]

# LLM-tell vocabulary (Tier 1 — highest statistical frequency)
TIER1_LEXICAL = [
    {
        "words": [r"\bdelve\b", r"\bdelves\b", r"\bdelved\b", r"\bdelving\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'delve' appears 48x more often in AI text than human writing (GPTZero, 3.3M texts).",
        "suggestion": "Use: dig into, explore, examine, look at.",
    },
    {
        "words": [r"\btapestry\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'tapestry' (metaphorical) is 35x more common in AI text.",
        "suggestion": "Use: mix, combination, blend, web.",
    },
    {
        "words": [r"\bmultifaceted\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'multifaceted' appears 28x more often in AI output.",
        "suggestion": "Use: complex, layered, varied.",
    },
    {
        "words": [r"\bnuanced\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'nuanced' is 22x more common in AI text. Has lost all meaning.",
        "suggestion": "Use: subtle, fine-grained, detailed — or name the actual nuance.",
    },
    {
        "words": [r"\blandscape\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'landscape' (metaphorical) is 19x more frequent in AI writing.",
        "suggestion": "Use: field, space, world, area.",
    },
    {
        "words": [r"\bcomprehensive\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'comprehensive' appears 17x more often in AI text.",
        "suggestion": "Use: full, complete, thorough.",
    },
    {
        "words": [r"\bpivotal\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'pivotal' is 16x more common in AI text.",
        "suggestion": "Use: key, critical, turning-point.",
    },
    {
        "words": [r"\bcrucial\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'crucial' appears 14x more often in AI text.",
        "suggestion": "Use: important, key, necessary — or just cut it.",
    },
    {
        "words": [r"\bleverage\b", r"\bleverages\b", r"\bleveraged\b", r"\bleveraging\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'leverage' (verb) is 13x more common in AI text.",
        "suggestion": "Use: use, apply, take advantage of.",
    },
    {
        "words": [r"\brobust\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'robust' appears 12x more often in AI writing.",
        "suggestion": "Use: strong, solid, reliable.",
    },
    {
        "words": [r"\bstreamline\b", r"\bstreamlines\b", r"\bstreamlined\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'streamline' is 11x more common in AI text.",
        "suggestion": "Use: simplify, speed up, cut.",
    },
    {
        "words": [r"\butilize\b", r"\butilizes\b", r"\butilized\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'utilize' is 10x more common in AI text. 'Use' is always better.",
        "suggestion": "Use: use.",
    },
    {
        "words": [r"\bfacilitate\b", r"\bfacilitates\b", r"\bfacilitated\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'facilitate' appears 10x more often in AI writing.",
        "suggestion": "Use: help, enable, support, allow.",
    },
    {
        "words": [r"\bunpack\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'unpack' (meaning 'examine') is a discovery-verb AI reaches for compulsively.",
        "suggestion": "Use: examine, break down, look at.",
    },
    {
        "words": [r"\bnavigate the complexities\b", r"\bnavigating the complexities\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'navigate the complexities' is a complete AI phrase-unit, not a real idiom.",
        "suggestion": "Name the actual complexities instead.",
    },
    {
        "words": [r"\bunderscore\b", r"\bunderscores\b", r"\bunderscored\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'underscore' (meaning emphasize) is an AI academic register tell.",
        "suggestion": "Use: emphasize, highlight, show, prove.",
    },
    {
        "words": [r"\bin the realm of\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'in the realm of' is formulaic padding.",
        "suggestion": "Use: in, within, in the world of — or cut entirely.",
    },
    {
        "words": [r"\bembark on a journey\b", r"\bembark on this journey\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'embark on a journey' is the most clichéd AI motivational phrase in existence.",
        "suggestion": "Delete. Say what actually happens.",
    },
    {
        "words": [r"\bstands as\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'stands as' is filler. The thing just IS.",
        "suggestion": "Use: is, serves as — or restructure the sentence.",
    },
    {
        "words": [r"\btestament to\b"],
        "category": "LLM-Tell Vocabulary (Tier 1)",
        "note": "'testament to' is an AI emotional-filler tell.",
        "suggestion": "Use: proof of, evidence of — or rewrite the sentence.",
    },
]

# Tier 2 buzzwords (flag only — one flag per word, not per occurrence)
TIER2_WORDS = [
    "unlock", "transform", "revolutionize", "unprecedented", "seamless",
    "cutting-edge", "next-generation", "supercharge", "harness", "optimize",
    "elevate", "innovative", "scalable", "agile", "dynamic", "proactive",
    "paradigm", "realm", "endeavor", "paramount", "propel", "catalyst",
    "cornerstone", "noteworthy", "heartfelt", "unwavering", "profound",
    "foster", "ignite", "empower", "vibrant", "game-changer", "future-proof",
    "synergy", "disrupt", "impactful",
]

# False empathy / sycophancy (from plotwitch.py)
FALSE_EMPATHY = [
    {
        "pattern": r"\bgreat question\b[!.]?",
        "category": "Sycophancy",
        "note": "Seeking approval before answering. AI training artifact.",
        "suggestion": "Delete. Start with the answer.",
    },
    {
        "pattern": r"\babsolutely[!,]\s",
        "category": "Sycophancy",
        "note": "'Absolutely!' as opener is a documented sycophancy tell.",
        "suggestion": "Delete. Start with the actual point.",
    },
    {
        "pattern": r"\bof course[!,]\s",
        "category": "Sycophancy",
        "note": "'Of course!' implies the question was obvious. Condescending and hollow.",
        "suggestion": "Delete and start the sentence with the answer.",
    },
    {
        "pattern": r"\bi'?d be happy to\b",
        "category": "Sycophancy",
        "note": "Performative willingness. You're already doing it.",
        "suggestion": "Cut the phrase. Do the thing.",
    },
    {
        "pattern": r"\bi'?m thrilled to share\b",
        "category": "Sycophancy",
        "note": "Fake enthusiasm. The calibrated positivity of a chatbot.",
        "suggestion": "Delete. Start with what you're sharing.",
    },
    {
        "pattern": r"\bthat'?s a (?:really |very )?(?:great|good|thoughtful|interesting) (?:question|point|observation)\b",
        "category": "Sycophancy",
        "note": "Validation before engagement. Pure approval-seeking.",
        "suggestion": "Cut the compliment. Respond to the substance.",
    },
    {
        "pattern": r"\bi completely understand\b",
        "category": "False Empathy",
        "note": "Algorithmic warmth. A model cannot 'completely understand' anything.",
        "suggestion": "Cut it. Engage with the actual problem.",
    },
    {
        "pattern": r"\bi (?:completely )?comprehend\b",
        "category": "False Empathy",
        "note": "Same as 'I understand' — manufactured empathy.",
        "suggestion": "Delete and address the content directly.",
    },
    {
        "pattern": r"\bit makes sense that\b",
        "category": "False Empathy",
        "note": "Validating before engaging. Hollow.",
        "suggestion": "Start with the actual thought.",
    },
    {
        "pattern": r"\bi am here to help\b",
        "category": "False Empathy",
        "note": "Announcing the service rather than providing it.",
        "suggestion": "Delete. Just help.",
    },
    {
        "pattern": r"\byou'?re not alone in (?:feeling|thinking) this\b",
        "category": "False Empathy",
        "note": "The uncanny-valley human-mimicry tell.",
        "suggestion": "Cut it. Say something real.",
    },
]

# Absolutes / overstatement
ABSOLUTES = [
    {
        "pattern": r"\bwill absolutely\b",
        "category": "Absolute Assertion",
        "note": "AI over-certifies. Nothing 'absolutely will' happen in prose.",
        "suggestion": "Use: may, might, could — or just cut 'absolutely'.",
    },
    {
        "pattern": r"\bundoubtedly\b",
        "category": "Absolute Assertion",
        "note": "If it were undoubted, you wouldn't need to say so.",
        "suggestion": "Use: perhaps, likely — or delete.",
    },
    {
        "pattern": r"\bvery unique\b",
        "category": "Absolute Assertion",
        "note": "Unique is already absolute. 'Very unique' is gibberish.",
        "suggestion": "Use: unique, singular, one-of-a-kind.",
    },
    {
        "pattern": r"\btruly\b",
        "category": "Absolute Assertion",
        "note": "'Truly' is filler that adds intensity without earning it.",
        "suggestion": "Delete 'truly'. Let the sentence carry the weight.",
    },
    {
        "pattern": r"\beveryone knows\b",
        "category": "Absolute Assertion",
        "note": "Nobody knows everything. This is an AI rhetorical shortcut.",
        "suggestion": "Name who specifically knows, or cut the claim.",
    },
    {
        "pattern": r"\bis obviously\b",
        "category": "Absolute Assertion",
        "note": "If it were obvious you wouldn't need to point it out.",
        "suggestion": "Use: appears to be, seems — or just state it directly.",
    },
]

# Filler intensifiers
INTENSIFIERS = [
    {
        "pattern": r"\bvery\s+(?!unique\b)\w+",
        "category": "Filler Intensifier",
        "note": "'Very' almost never adds meaning. It's a weak writer's crutch.",
        "suggestion": "Delete 'very' or find a stronger single word.",
    },
    {
        "pattern": r"\breally\s+\w+",
        "category": "Filler Intensifier",
        "note": "'Really' is the verbal equivalent of a shrug.",
        "suggestion": "Delete 'really' or use a precise adverb.",
    },
    {
        "pattern": r"\bquite\s+\w+",
        "category": "Filler Intensifier",
        "note": "'Quite' hedges and softens. It commits to nothing.",
        "suggestion": "Delete 'quite' or choose a more exact qualifier.",
    },
]

# Cliché / formal transitions
CLICHE_TRANSITIONS = [
    {
        "pattern": r"\bmoreover\b",
        "category": "Cliché Transition",
        "note": "'Moreover' is an academic-register AI default. Human writers say 'also' or just start the next sentence.",
        "suggestion": "Use: also, and, besides — or just begin the next sentence.",
    },
    {
        "pattern": r"\bfurthermore\b",
        "category": "Cliché Transition",
        "note": "'Furthermore' is a formal-connective AI tick.",
        "suggestion": "Use: also, additionally, and — or restructure.",
    },
    {
        "pattern": r"\bin conclusion\b",
        "category": "Closing Trap",
        "note": "AI summarizes even when the text was short. 'In conclusion' announces the summary instead of just landing it.",
        "suggestion": "Delete the opener. Your last paragraph should arrive, not announce itself.",
    },
    {
        "pattern": r"\bto summarize\b",
        "category": "Closing Trap",
        "note": "A summary that announces itself as a summary.",
        "suggestion": "Cut 'to summarize'. If the piece needs a recap, write it without flagging it.",
    },
    {
        "pattern": r"\bthe bottom line is\b",
        "category": "Closing Trap",
        "note": "AI's most reliable closing-trap tell.",
        "suggestion": "Delete. State the bottom line directly.",
    },
    {
        "pattern": r"\bthat being said\b",
        "category": "Cliché Transition",
        "note": "'That being said' is throat-clearing as transition.",
        "suggestion": "Delete. Begin the contrasting thought directly.",
    },
]

# High-frequency multi-word AI phrases
HIGH_FREQ_PHRASES = [
    {
        "pattern": r"\bprovide[sd]? (?:a )?valuable insights?\b",
        "category": "High-Frequency AI Phrase",
        "note": "'provide valuable insights' appears 468x more often in AI text than human writing (GPTZero).",
        "suggestion": "Name the actual insight. 'Valuable' is doing nothing here.",
    },
    {
        "pattern": r"\bleft an indelible mark\b",
        "category": "High-Frequency AI Phrase",
        "note": "317x more common in AI text than human writing.",
        "suggestion": "Say what specifically changed or was affected.",
    },
    {
        "pattern": r"\bplay(?:s|ed)? a significant role in shaping\b",
        "category": "High-Frequency AI Phrase",
        "note": "207x more common in AI text. Generic agency-free construction.",
        "suggestion": "Use an active verb: 'shapes', 'defines', 'built'.",
    },
    {
        "pattern": r"\ban unwavering commitment\b",
        "category": "High-Frequency AI Phrase",
        "note": "202x more common in AI text. 'Unwavering commitment' is emotional filler.",
        "suggestion": "Name the commitment and what it cost.",
    },
    {
        "pattern": r"\ba stark reminder\b",
        "category": "High-Frequency AI Phrase",
        "note": "166x more common in AI text.",
        "suggestion": "Name the thing being reminded, and why it matters.",
    },
    {
        "pattern": r"\bgain a comprehensive understanding\b",
        "category": "High-Frequency AI Phrase",
        "note": "120x more common in AI text.",
        "suggestion": "Use: understand, learn, grasp.",
    },
    {
        "pattern": r"\ba nuanced understanding\b",
        "category": "High-Frequency AI Phrase",
        "note": "115x more common in AI text. 'Nuanced understanding' is a phrase that says nothing about the actual nuance.",
        "suggestion": "Name the nuance specifically.",
    },
    {
        "pattern": r"\bin today'?s (?:fast.paced|rapidly evolving|digital)\b",
        "category": "Temporal Opener",
        "note": "Opening by describing the world as fast-paced/evolving is a top AI document-opener tell.",
        "suggestion": "Start in medias res. Drop the scene. Don't warm up to your own topic.",
    },
    {
        "pattern": r"\bin the dynamic landscape of\b",
        "category": "Temporal Opener",
        "note": "AI framing cliché. Dynamic landscape of nothing in particular.",
        "suggestion": "Start with the actual subject matter.",
    },
    {
        "pattern": r"\bas the world continues to evolve\b",
        "category": "Temporal Opener",
        "note": "AI sets temporal scene instead of making a claim.",
        "suggestion": "Make the claim directly.",
    },
    {
        "pattern": r"\bthis underscores the importance of\b",
        "category": "High-Frequency AI Phrase",
        "note": "Signposting instead of arguing.",
        "suggestion": "State the importance directly: 'This means X matters because...'",
    },
    {
        "pattern": r"\bthis highlights the need for\b",
        "category": "High-Frequency AI Phrase",
        "note": "Another AI signposting phrase instead of making the case.",
        "suggestion": "Make the case. Don't announce you're about to make it.",
    },
]

# Faux-insider hooks (uncanny valley human mimicry)
FAUX_INSIDER = [
    {
        "pattern": r"\bhere'?s the thing[:\.]",
        "category": "Faux-Insider Hook",
        "note": "Simulates insider knowledge. It isn't any.",
        "suggestion": "Cut it. Start with the thing itself.",
    },
    {
        "pattern": r"\bhere'?s what (?:nobody|most people) (?:tells? you|gets? wrong)\b",
        "category": "Faux-Insider Hook",
        "note": "False exclusivity hook. Became an AI LinkedIn tell in 2025.",
        "suggestion": "State the actual information without the framing device.",
    },
    {
        "pattern": r"\band honestly[?]?\b",
        "category": "Faux-Insider Hook",
        "note": "Implies prior dishonesty. AI's version of 'keeping it real'.",
        "suggestion": "Delete. Be honest from the first word.",
    },
    {
        "pattern": r"\bhot take[:\.]",
        "category": "Faux-Insider Hook",
        "note": "Announcing that you have a hot take is the opposite of having one.",
        "suggestion": "Delete the label. State the take.",
    },
    {
        "pattern": r"\breal talk[:\.]",
        "category": "Faux-Insider Hook",
        "note": "Uncanny-valley intimacy tell.",
        "suggestion": "Delete. Talk.",
    },
    {
        "pattern": r"\bno fluff\.\s",
        "category": "Faux-Insider Hook",
        "note": "Promising no fluff is itself fluff.",
        "suggestion": "Delete and demonstrate by getting to the point.",
    },
]


# ---------------------------------------------------------------------------
# STRUCTURAL CHECKS (operate on the full text, not per-pattern)
# ---------------------------------------------------------------------------

def _check_em_dash(text: str) -> list:
    """Flag excessive em dash usage (>2 in a passage)."""
    flags = []
    count = text.count("—")
    if count > 2:
        flags.append({
            "phrase": f"[{count} em dashes found]",
            "category": "Em Dash Overuse",
            "note": (
                f"{count} em dashes detected. More than 2 per passage is a documented AI signal "
                "(NPR, 2025; GPTZero research). AI overfits to em dashes from literary training data."
            ),
            "suggestion": (
                "Reduce to at most one per paragraph. Use periods, commas, or parentheses instead."
            ),
        })
    return flags


def _check_transition_cluster(text: str) -> list:
    """Flag clusters of formal connectives."""
    formal = [
        r"\bmoreover\b", r"\bfurthermore\b", r"\bconsequently\b",
        r"\bnotwithstanding\b", r"\badditionally\b",
    ]
    count = sum(1 for p in formal if re.search(p, text, re.IGNORECASE))
    if count >= 2:
        return [{
            "phrase": f"[{count} formal connectives clustered]",
            "category": "Formal Transition Cluster",
            "note": (
                f"{count} formal connectives found (Moreover, Furthermore, Additionally, etc.). "
                "More than two in a passage is a strong AI signal. "
                "Human writers say 'also' or just begin the next sentence."
            ),
            "suggestion": "Replace with 'also', 'and', or just start a new sentence.",
        }]
    return []


def _check_participial_endings(text: str) -> list:
    """Flag reduced participial clause endings (', verb-ing noun.')."""
    # Matches ', [word]ing [word(s)].' at end of sentence
    pat = re.compile(r",\s+[a-z]+ing\s+[a-z\s,]+\.", re.IGNORECASE)
    matches = pat.findall(text)
    if len(matches) >= 2:
        return [{
            "phrase": f"[{len(matches)} participial endings: {', '.join(m.strip() for m in matches[:3])}]",
            "category": "Reduced Participial Endings",
            "note": (
                f"{len(matches)} sentences end with ', [verb]ing [noun]' — "
                "one of the most technically specific AI syntactic fingerprints (ProCredit Academy research). "
                "AI overfits to this construction because it appears heavily in journalism and academic text."
            ),
            "suggestion": "Vary your sentence endings. End some with the main clause, some with subordinate clauses, some with nouns.",
        }]
    return []


def _check_rule_of_three(text: str) -> list:
    """Detect possible tricolon overuse: simple heuristic on comma-and patterns."""
    # Look for 'A, B, and C' constructions
    pat = re.compile(r"\b[\w\s]+,\s+[\w\s]+,\s+and\s+[\w\s]+\b", re.IGNORECASE)
    matches = pat.findall(text)
    if len(matches) >= 3:
        return [{
            "phrase": f"[{len(matches)} rule-of-three constructions]",
            "category": "Rule-of-Three Overuse",
            "note": (
                f"{len(matches)} 'A, B, and C' constructions found. "
                "AI groups ideas in threes with mechanical consistency (tricolon dominance). "
                "Human writers use two, four, seven — AI defaults to three."
            ),
            "suggestion": "Break a tricolon into two items or expand to four. Vary your enumeration counts.",
        }]
    return []


def _check_concessive_density(text: str) -> list:
    """Flag when concessive openers cluster."""
    pat = re.compile(r"\b(?:although|while|despite|even though|notwithstanding)\b", re.IGNORECASE)
    matches = pat.findall(text)
    if len(matches) >= 3:
        return [{
            "phrase": f"[{len(matches)} concessive subordinators: {', '.join(set(m.lower() for m in matches))}]",
            "category": "Concessive Opener Density",
            "note": (
                f"{len(matches)} concessive openers (Although / While / Despite / Even though) found. "
                "Fast Company identified this as one of the clearest single-sentence AI signals. "
                "4-5 per 500 words is nearly diagnostic."
            ),
            "suggestion": "Reduce concessive framing. Make claims directly; acknowledge counterpoints once.",
        }]
    return []


# ---------------------------------------------------------------------------
# MAIN ENGINE
# ---------------------------------------------------------------------------

def exorcise_prose(text: str) -> ExorcismResult:
    """
    Analyze text for AI-ism patterns.
    Returns ExorcismResult with .to_dict() producing the required contract shape.
    """
    result = ExorcismResult(original=text, cleaned=text)

    def add_flag(phrase: str, category: str, note: str, suggestion: str):
        result.flags.append({
            "phrase": phrase,
            "category": category,
            "note": note,
            "suggestion": suggestion,
        })

    # ── 1. Filler openers — SAFE AUTO-REMOVAL ───────────────────────────────
    for pattern, category in FILLER_OPENERS:
        # Find and strip: capitalize the character after the removed phrase
        for m in re.finditer(pattern, result.cleaned, re.IGNORECASE):
            matched = m.group(0)
            add_flag(
                phrase=matched,
                category=category,
                note=_FILLER_NOTE,
                suggestion=_FILLER_SUGGESTION,
            )
        # Remove all occurrences (replace with empty, then fix capitalisation)
        result.cleaned = re.sub(
            r"(" + pattern + r")\s*",
            "",
            result.cleaned,
            flags=re.IGNORECASE,
        )

    # Capitalise the first character of each sentence after filler was stripped
    # Simple heuristic: capitalise word immediately after '. ' or at string start
    def _fix_caps(s: str) -> str:
        return re.sub(
            r"(^|(?<=\.\s))([a-z])",
            lambda m: m.group(1) + m.group(2).upper(),
            s,
        )
    result.cleaned = _fix_caps(result.cleaned)

    # ── 2. Negative-contrast traps (flag only) ────────────────────────────
    for entry in NEGATIVE_CONTRAST:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE | re.DOTALL):
            add_flag(
                phrase=m.group(0)[:120],  # truncate long matches
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 3. Tier 1 LLM vocabulary ─────────────────────────────────────────
    for entry in TIER1_LEXICAL:
        for word_pat in entry["words"]:
            for m in re.finditer(word_pat, result.cleaned, re.IGNORECASE):
                add_flag(
                    phrase=m.group(0),
                    category=entry["category"],
                    note=entry["note"],
                    suggestion=entry["suggestion"],
                )

    # ── 4. Tier 2 buzzwords (one flag per unique word found) ─────────────
    for word in TIER2_WORDS:
        pat = r"\b" + re.escape(word) + r"\b"
        if re.search(pat, result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=word,
                category="LLM-Tell Vocabulary (Tier 2)",
                note=f"'{word}' is a high-frequency AI buzzword that signals statistical pattern-completion over authentic voice.",
                suggestion="Find a specific, concrete word that says exactly what you mean.",
            )

    # ── 5. False empathy / sycophancy ────────────────────────────────────
    for entry in FALSE_EMPATHY:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=m.group(0),
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 6. Absolute assertions ───────────────────────────────────────────
    for entry in ABSOLUTES:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=m.group(0),
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 7. Filler intensifiers ───────────────────────────────────────────
    for entry in INTENSIFIERS:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=m.group(0),
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 8. Cliché transitions ────────────────────────────────────────────
    for entry in CLICHE_TRANSITIONS:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=m.group(0),
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 9. High-frequency AI phrases ─────────────────────────────────────
    for entry in HIGH_FREQ_PHRASES:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=m.group(0),
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 10. Faux-insider hooks ───────────────────────────────────────────
    for entry in FAUX_INSIDER:
        for m in re.finditer(entry["pattern"], result.cleaned, re.IGNORECASE):
            add_flag(
                phrase=m.group(0),
                category=entry["category"],
                note=entry["note"],
                suggestion=entry["suggestion"],
            )

    # ── 11. Structural checks (whole-text analysis) ───────────────────────
    result.flags.extend(_check_em_dash(result.cleaned))
    result.flags.extend(_check_transition_cluster(result.cleaned))
    result.flags.extend(_check_participial_endings(result.cleaned))
    result.flags.extend(_check_rule_of_three(result.cleaned))
    result.flags.extend(_check_concessive_density(result.cleaned))

    return result
