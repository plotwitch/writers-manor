"""
tarot.py — Archetypal Disruptor
Ported from plotwitch.py. Vesper pulls from this when the writer stalls or plays it safe.
"""

import random

CARDS = {
    "The Tower": (
        "Sudden disruption, shattered foundations, a devastating revelation. "
        "Use this to break the status quo violently. What structure has your protagonist built their identity on? Collapse it."
    ),
    "Death": (
        "Necessary transformation. A character must shed an old identity or end a toxic cycle. "
        "This isn't literal death — it's the death of who they were before the story demanded something of them."
    ),
    "The Devil": (
        "Bondage to toxic desires, an inescapable psychological flaw, or a literal contract. "
        "What does your character refuse to give up even though it's destroying them?"
    ),
    "The Moon": (
        "Illusion, hidden enemies, psychological confusion. The path forward is obscured by shadows. "
        "What is your protagonist misreading? What truth are they too afraid to see clearly?"
    ),
    "Three of Swords": (
        "Deep character wound, heartbreak, betrayal. A necessary pain for narrative progression. "
        "Who in this story loves someone they shouldn't, or trusted someone they can't?"
    ),
    "The Hanged Man": (
        "Suspension, sacrifice, seeing from an entirely new angle. "
        "What if your protagonist stopped trying to solve the problem and simply endured it? What would they see?"
    ),
    "The Star": (
        "False hope, misplaced faith, the cruelty of light in a dark story. "
        "Give the writer one moment of genuine beauty — then use it against them."
    ),
    "Ten of Swords": (
        "Total defeat. Rock bottom. The moment when all plans have failed. "
        "This isn't where the story ends — it's where the real story starts."
    ),
    "The Hermit": (
        "Isolation, the long dark night of the soul, wisdom that comes only from being utterly alone. "
        "Strip away every supporting character. What is your protagonist when there's no one left to perform for?"
    ),
    "Wheel of Fortune": (
        "A turn of fate that cannot be explained, predicted, or earned. "
        "Something happens to your protagonist that they did nothing to deserve. How do they respond to pure randomness?"
    ),
    "The High Priestess": (
        "Hidden knowledge, the thing that isn't being said, the secret your protagonist carries. "
        "What does your character know that they haven't told anyone — including the reader?"
    ),
    "Judgement": (
        "Reckoning, the past returning, an old wound that never healed demanding to be addressed. "
        "Something your protagonist buried is coming back. They don't get to run from it this time."
    ),
    "The Empress": (
        "Creation, obsession, the thing your protagonist is building or protecting at all costs. "
        "What would they destroy to keep it?"
    ),
    "Eight of Cups": (
        "Abandonment, walking away from something that once mattered, the grief of choosing to leave. "
        "Your protagonist has to leave something behind. What is the cost of that choice?"
    ),
    "The World": (
        "Completion that feels hollow, the end that doesn't resolve, a victory that costs everything that made it worth winning. "
        "Your protagonist gets what they wanted. Is it enough?"
    ),
}


def draw_tarot(exclude: list = None) -> dict:
    """
    Draw a random tarot card.
    Optionally exclude cards already drawn in this session.
    Returns a dict with name and horror-craft interpretation.
    """
    available = {k: v for k, v in CARDS.items() if k not in (exclude or [])}
    if not available:
        available = CARDS  # full reset if all used

    name = random.choice(list(available.keys()))
    return {
        "card": name,
        "interpretation": available[name],
    }
