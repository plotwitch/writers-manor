"""
ghosts.py — Ghost unlock definitions for Vesper Manor.

IMPORTANT: This file contains ONLY ids, placeholder titles, and numeric
thresholds. All real lore, character backstory, and narrative content
belongs to the human owner (Tasha L. Driver / The Plot Witch) and must
NEVER be written here by automated tools.

To add real lore later: write it in a separate file (e.g. ghost_lore.json)
that the frontend reads. This config is a pure mechanical scaffold.
"""

# Ordered list of ghost unlocks.
# Each dict: id (str), title (str — PLACEHOLDER ONLY), threshold (int unlock_points required)
GHOST_THRESHOLDS = [
    {
        "id": "ghost_01",
        "title": "[PLACEHOLDER: The First Whisper]",
        "threshold": 5,
    },
    {
        "id": "ghost_02",
        "title": "[PLACEHOLDER: The Returning Shadow]",
        "threshold": 12,
    },
    {
        "id": "ghost_03",
        "title": "[PLACEHOLDER: The Third Manifestation]",
        "threshold": 22,
    },
    {
        "id": "ghost_04",
        "title": "[PLACEHOLDER: The Deep Haunting]",
        "threshold": 35,
    },
    {
        "id": "ghost_05",
        "title": "[PLACEHOLDER: The Final Revelation]",
        "threshold": 50,
    },
]


def get_newly_unlocked(points_before: int, points_after: int, already_unlocked: list) -> list:
    """
    Return all ghosts whose threshold is now crossed for the first time.

    Args:
        points_before: unlock_points BEFORE this award.
        points_after:  unlock_points AFTER this award.
        already_unlocked: list of ghost ids already recorded in state.

    Returns:
        List of ghost dicts for ghosts newly crossing their threshold.
    """
    newly = []
    for ghost in GHOST_THRESHOLDS:
        if (
            ghost["id"] not in already_unlocked
            and ghost["threshold"] <= points_after
        ):
            newly.append(ghost)
    return newly


def get_next_ghost(points: int, already_unlocked: list) -> dict | None:
    """
    Return the next ghost not yet unlocked, with points_remaining computed.
    Returns None if all ghosts are unlocked.
    """
    for ghost in GHOST_THRESHOLDS:
        if ghost["id"] not in already_unlocked:
            return {
                "id": ghost["id"],
                "title": ghost["title"],
                "threshold": ghost["threshold"],
                "points_remaining": max(0, ghost["threshold"] - points),
            }
    return None
