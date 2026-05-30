"""
test_tasks.py — Verification script for Task 1 (exorcise) and Task 2 (ghost unlocks).
Run with: python test_tasks.py
No external dependencies beyond the stdlib and this project's modules.
"""

import sys
import json
import importlib


# ─────────────────────────────────────────────────────────────────────────────
# ANSI helpers
# ─────────────────────────────────────────────────────────────────────────────
GREEN  = "\033[92m"
RED    = "\033[91m"
YELLOW = "\033[93m"
RESET  = "\033[0m"
BOLD   = "\033[1m"

def ok(msg):  print(f"{GREEN}  ✓ {msg}{RESET}")
def fail(msg):print(f"{RED}  ✗ {msg}{RESET}")
def head(msg):print(f"\n{BOLD}{YELLOW}{'─'*60}{RESET}\n{BOLD}{msg}{RESET}")

pass_count = 0
fail_count = 0

def check(condition, label):
    global pass_count, fail_count
    if condition:
        ok(label)
        pass_count += 1
    else:
        fail(label)
        fail_count += 1


# ─────────────────────────────────────────────────────────────────────────────
# TASK 1 — Exorcism engine
# ─────────────────────────────────────────────────────────────────────────────
head("TASK 1: Prose Exorcism Engine")

from exorcise import exorcise_prose, ExorcismResult

# --- 1a: AI-ism–laden text should produce flags ---
DIRTY = (
    "It is important to note that this is a delve into the tapestry of nuanced discourse. "
    "Great question! Moreover, furthermore, this pivotal and crucial landscape underscores "
    "the importance of the robust endeavor. It's not about the destination; it's about the "
    "journey. I completely understand your difficulty. This isn't about giving up; it's about "
    "finding a nuanced understanding of your very unique situation. "
    "In conclusion, to summarize: we must leverage our comprehensive approach to facilitate "
    "robust outcomes, providing valuable insights that leave an indelible mark on the tapestry "
    "of human experience. Testament to unwavering commitment, this stands as a stark reminder."
)

result_dirty = exorcise_prose(DIRTY)
d_dirty = result_dirty.to_dict()

print(f"\n  Input (first 100 chars): {DIRTY[:100]}...")
print(f"  flag_count: {d_dirty['flag_count']}")
print(f"  verdict: {d_dirty['verdict']}")

check(isinstance(result_dirty, ExorcismResult), "Returns an ExorcismResult instance")
check(hasattr(result_dirty, "to_dict"), "Has .to_dict() method")
check(d_dirty["flag_count"] > 0, f"Dirty text produces flags (got {d_dirty['flag_count']})")
check(d_dirty["flag_count"] >= 5, f"Dirty text produces >=5 flags (got {d_dirty['flag_count']})")

# Contract shape
required_keys = {"original", "cleaned", "flag_count", "flags", "verdict"}
check(required_keys == set(d_dirty.keys()), f"to_dict() has exactly required keys: {required_keys}")

# Flag shape
if d_dirty["flags"]:
    sample_flag = d_dirty["flags"][0]
    flag_keys = set(sample_flag.keys())
    check("phrase" in flag_keys, f"Flag has 'phrase' key (got keys: {flag_keys})")
    check("category" in flag_keys, f"Flag has 'category' key")
    check("note" in flag_keys, f"Flag has 'note' key")
    check("suggestion" in flag_keys, f"Flag has 'suggestion' key")

# Specific patterns
categories = [f["category"] for f in d_dirty["flags"]]
check(
    any("Throat" in c or "Filler" in c for c in categories),
    "Detects throat-clearer / filler opener ('It is important to note that')"
)
check(
    any("LLM-Tell" in c or "Lexical" in c for c in categories),
    "Detects LLM-tell vocabulary (delve, tapestry, nuanced, etc.)"
)
check(
    any("Sycophancy" in c or "False Empathy" in c for c in categories),
    "Detects sycophancy / false empathy ('Great question!', 'I completely understand')"
)
check(
    any("Contrast Trap" in c or "Negative-Contrast" in c for c in categories),
    "Detects negative-contrast trap ('It\\'s not about X; it\\'s about Y')"
)
check(
    any("Closing" in c or "Transition" in c for c in categories),
    "Detects cliché transitions or closing traps (Moreover, In conclusion, etc.)"
)
check(
    any("High-Frequency" in c or "Phrase" in c for c in categories),
    "Detects high-frequency AI phrases (provide valuable insights, etc.)"
)

# cleaned should differ from original when filler openers are present
check(
    d_dirty["cleaned"] != d_dirty["original"],
    "cleaned differs from original (filler openers auto-stripped)"
)
check(
    "it is important to note that" not in d_dirty["cleaned"].lower(),
    "Filler opener 'It is important to note that' is removed from cleaned"
)

# verdict is a string
check(isinstance(d_dirty["verdict"], str) and len(d_dirty["verdict"]) > 0, "verdict is a non-empty string")

# --- 1b: Clean text should produce 0 flags ---
CLEAN = (
    "The manuscript sat on the desk for six weeks. "
    "Nobody touched it. The dust was a kind of answer."
)

result_clean = exorcise_prose(CLEAN)
d_clean = result_clean.to_dict()

print(f"\n  Clean input: '{CLEAN}'")
print(f"  flag_count: {d_clean['flag_count']}")
print(f"  verdict: {d_clean['verdict']}")

check(d_clean["flag_count"] == 0, f"Clean text returns flag_count == 0 (got {d_clean['flag_count']})")
check(d_clean["cleaned"] == d_clean["original"], "Clean text: cleaned == original")

# --- 1c: Print a few flags for human review ---
print(f"\n  {BOLD}Sample flags from dirty text:{RESET}")
for i, flag in enumerate(d_dirty["flags"][:5]):
    print(f"    [{i+1}] phrase={flag['phrase']!r:.60s}  category={flag['category']}")


# ─────────────────────────────────────────────────────────────────────────────
# TASK 2 — Ghost unlock state machine
# ─────────────────────────────────────────────────────────────────────────────
head("TASK 2: Ghost Unlock State Machine")

from ghosts import GHOST_THRESHOLDS, get_newly_unlocked, get_next_ghost

print(f"\n  Ghost thresholds defined:")
for g in GHOST_THRESHOLDS:
    print(f"    {g['id']}  threshold={g['threshold']}  title={g['title']}")

# Basic structure checks
check(len(GHOST_THRESHOLDS) >= 4, f"At least 4 ghosts defined (got {len(GHOST_THRESHOLDS)})")
check(
    all("id" in g and "title" in g and "threshold" in g for g in GHOST_THRESHOLDS),
    "Each ghost has id, title, threshold"
)
thresholds = [g["threshold"] for g in GHOST_THRESHOLDS]
check(thresholds == sorted(thresholds), "Thresholds are in ascending order")
check(thresholds[0] > 0, f"First threshold > 0 (got {thresholds[0]})")
check(
    thresholds[-1] > thresholds[0],
    f"Thresholds show increasing curve ({thresholds[0]} → {thresholds[-1]})"
)

# PLACEHOLDER titles only — no real lore
check(
    all("[PLACEHOLDER" in g["title"] for g in GHOST_THRESHOLDS),
    "All titles are clearly-placeholder (contain '[PLACEHOLDER')"
)

# Unlock logic: starting from 0 points, unlock each ghost
print("\n  Simulating progressive unlocks:")
unlocked_so_far = []
prev_points = 0

for ghost in GHOST_THRESHOLDS:
    t = ghost["threshold"]
    award = t - prev_points  # exact amount to cross this threshold
    newly = get_newly_unlocked(prev_points, t, unlocked_so_far)

    print(f"    +{award} pts → total={t}: newly_unlocked={[g['id'] for g in newly]}")
    check(
        any(g["id"] == ghost["id"] for g in newly),
        f"{ghost['id']} unlocked when points reach {t}"
    )
    for g in newly:
        unlocked_so_far.append(g["id"])
    prev_points = t

check(
    len(unlocked_so_far) == len(GHOST_THRESHOLDS),
    f"All {len(GHOST_THRESHOLDS)} ghosts unlock over progression"
)

# No duplicates even if called twice at same point level
already = [GHOST_THRESHOLDS[0]["id"]]
newly = get_newly_unlocked(10, 10, already)
check(
    not any(g["id"] == GHOST_THRESHOLDS[0]["id"] for g in newly),
    "No duplicate unlock for already-unlocked ghost"
)

# next_ghost
ng = get_next_ghost(points=0, already_unlocked=[])
check(ng is not None, "next_ghost returns a ghost when none are unlocked")
check(
    all(k in ng for k in ("id", "title", "threshold", "points_remaining")),
    "next_ghost has required keys: id, title, threshold, points_remaining"
)
check(ng["points_remaining"] == GHOST_THRESHOLDS[0]["threshold"], "points_remaining correct when at 0 pts")

# next_ghost with some unlocked
partly_unlocked = [g["id"] for g in GHOST_THRESHOLDS[:2]]
ng2 = get_next_ghost(points=GHOST_THRESHOLDS[1]["threshold"], already_unlocked=partly_unlocked)
check(ng2 is not None and ng2["id"] == GHOST_THRESHOLDS[2]["id"], "next_ghost skips already-unlocked ghosts")

# next_ghost when all unlocked
all_ids = [g["id"] for g in GHOST_THRESHOLDS]
ng_all = get_next_ghost(points=9999, already_unlocked=all_ids)
check(ng_all is None, "next_ghost returns None when all ghosts are unlocked")

# Multi-ghost unlock in a single jump
mid_unlocked = [GHOST_THRESHOLDS[0]["id"]]
# Jump past thresholds 1 and 2 at once
jump_to = GHOST_THRESHOLDS[2]["threshold"]
big_jump_newly = get_newly_unlocked(
    points_before=GHOST_THRESHOLDS[0]["threshold"],
    points_after=jump_to,
    already_unlocked=mid_unlocked,
)
print(f"\n  Multi-ghost jump to {jump_to}: newly_unlocked={[g['id'] for g in big_jump_newly]}")
check(
    len(big_jump_newly) >= 2,
    f"A large point jump unlocks multiple ghosts at once (got {len(big_jump_newly)})"
)


# ─────────────────────────────────────────────────────────────────────────────
# IMPORT CHECK — main.py loads cleanly with new imports
# ─────────────────────────────────────────────────────────────────────────────
head("IMPORT CHECK: main.py loads without errors")

try:
    import importlib.util, os
    spec = importlib.util.spec_from_file_location(
        "main_check",
        os.path.join(os.path.dirname(__file__), "main.py")
    )
    # We only check that the imports at the top of main.py resolve —
    # we don't call app.run() which would need uvicorn.
    # Parse the file and extract import lines, then verify they work.
    with open(os.path.join(os.path.dirname(__file__), "main.py")) as f:
        source = f.read()
    # Check the three key imports exist
    check("from exorcise import exorcise_prose" in source, "main.py imports exorcise_prose")
    check("from ghosts import get_newly_unlocked, get_next_ghost" in source, "main.py imports ghost functions")
    check("from tarot import draw_tarot" in source, "main.py imports draw_tarot (unchanged)")
    # Verify the modules themselves import cleanly
    import exorcise
    import ghosts
    import tarot
    ok("All three modules import cleanly (exorcise, ghosts, tarot)")
    pass_count += 1
except Exception as e:
    fail(f"Import error: {e}")
    fail_count += 1


# ─────────────────────────────────────────────────────────────────────────────
# SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
head("RESULTS")
total = pass_count + fail_count
print(f"  Passed: {GREEN}{pass_count}/{total}{RESET}   Failed: {RED}{fail_count}/{total}{RESET}\n")

if fail_count > 0:
    sys.exit(1)
