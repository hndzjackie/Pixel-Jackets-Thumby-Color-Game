# levels.py
# 4-Level Progression Registry & Team Ownership Scaffold.
#
# ARCHITECTURE NOTE:
# - Character Themes (themes/) control VISUALS (runner sprites, backgrounds, obstacles, palettes).
#   Once a player selects a character (e.g. Groot), that character theme stays active across ALL 4 levels.
# - Levels (this file) control STAGE PROGRESSION every 100 points (speed, gaps, day/night, spawn rates).
#
# TEAM LEVEL OWNERSHIP:
#   Level 1 (Score   0 -  99): Bon    -> Edit LEVEL_1_BON
#   Level 2 (Score 100 - 299): Jackie -> Edit LEVEL_2_JACKIE (100-199 Dark Mode, 200-299 Mirror Mode)
#   Level 3 (Score 300 - 399): Nick   -> Edit LEVEL_3_NICK
#   Level 4 (Score 400+ Endl): Kerry  -> Edit LEVEL_4_KERRY
#
# STARTER DEFAULTS:
# All 4 levels start initialized to the exact baseline values from RexyRunner.py / common.py
# so the game plays identically out of the box even before each teammate customizes their level.
#
# CUSTOMIZABLE KEYS PER LEVEL:
#   "night_mode"      : "day" (force day), "night" (force night), or "cycle" (toggle every 100 pts)
#   "mirror"          : True to flip gameplay horizontally (run right-to-left), False for normal
#   "mirror_score"    : Optional score threshold where mirror kicks in within the level
#   "mirror_grace_frames": Optional breather frames after a mirror flip before next hazard spawns
#   "safe_flier_gap"  : Optional True to share horizontal spawn spacing between ground hazards & fliers
#   "speed_start"     : Minimum speed when entering this level (speed never drops below current speed)
#   "speed_max"       : Maximum top speed cap while in this level
#   "acceleration"    : Per-frame speed increase while below speed_max
#   "min_gap"         : Base minimum pixel gap between ground obstacles
#   "gap_coeff"       : Multiplier scaling obstacle gap spacing
#   "spawn_prob"      : Per-frame probability of spawning a ground obstacle once gap is cleared
#   "thin_prob"       : Probability (0.0 - 1.0) that a ground obstacle is a thin single hazard
#   "small_prob"      : Cumulative probability threshold (thin_prob .. small_prob) for small hazards
#   "max_cluster"     : Maximum obstacle cluster size (1, 2, or 3)
#   "first_filer_score" : score threshold where aerial fliers can first spawn (default 70)
#   "flier_min_score" : Minimum score required before aerial fliers can spawn
#   "flier_min_speed" : Minimum run speed required before aerial fliers can spawn
#   "flier_prob"      : Per-frame probability of spawning an aerial flier
#   "max_fliers"      : Maximum number of aerial fliers allowed on screen at once

from common import (
    SPEED_START,
    SPEED_MAX,
    ACCELERATION,
    MIN_GAP,
    GAP_COEFF,
    SPAWN_PROB,
)


# ==============================================================================
# LEVEL 1 (Score 0 - 99) — Owner: BON
# TODO (BON): Customize Level 1 tuning values below!
# ==============================================================================
LEVEL_1_BON = {
    "id": 1,
    "name": "LEVEL 1",
    "owner": "BON",
    "start_score": 0,                 # Score 0 - 99
    "night_mode": "day",              # Matches current 0-99 day state
    "mirror": False,                  # Normal left-to-right run
    "speed_start": SPEED_START,       # 2.8 (from common.py)
    "speed_max": SPEED_MAX,           # 6.5 (from common.py)
    "acceleration": ACCELERATION,     # 0.0018 (from common.py)
    "min_gap": 95,               # 44 (from common.py)
    "gap_coeff": GAP_COEFF,           # 0.65 (from common.py)
    "spawn_prob": 0.025,         # 0.04 (from common.py)
    "thin_prob": 0.25,                # Current RexyRunner.py default
    "small_prob": 0.75,               # Current RexyRunner.py default
    "max_cluster": 2,                 # Current RexyRunner.py default (1..3)
    "flier_min_score": 80,            # Current RexyRunner.py default
    "flier_min_speed": 3.4,           # Current RexyRunner.py default
    "flier_prob": 0.008,              # Current RexyRunner.py default
    "max_fliers": 1,                  # Current RexyRunner.py default
}


# ==============================================================================
# LEVEL 2 (Score 100 - 299) — Owner: JACKIE
# Customized: Dark Mode from 100-199, then Mirror Mode (run left) from 200-299
# ==============================================================================
LEVEL_2_JACKIE = {
    "id": 2,
    "name": "LEVEL 2",
    "owner": "JACKIE",
    "start_score": 100,               # Score 100 - 299 (200-point span)
    "night_mode": "night",            # Dark Mode starts at 100
    "mirror": True,                   # Mirror Mode: character runs left!
    "mirror_score": 200,              # Kicks in at 200 (100-199 Dark Mode, 200-299 Mirror Mode)
    "mirror_grace_frames": 28,        # ~0.9s breather after mirror flip before spawning next hazard
    "safe_flier_gap": True,           # Share horizontal gap between ground obstacles and fliers
    "speed_start": SPEED_START,       # 2.8 (keeps continuous speed built from Level 1)
    "speed_max": SPEED_MAX,           # 6.5 (from common.py)
    "acceleration": ACCELERATION,     # 0.0018 (continuous speed increase)
    "min_gap": 64,                    # Tighter fair gap (~111-123px effective at Level 2 speeds)
    "gap_coeff": GAP_COEFF,           # 0.65 (from common.py)
    "spawn_prob": 0.055,              # Slightly shorter empty pauses between hazards
    "thin_prob": 0.15,                # Current RexyRunner.py default
    "small_prob": 0.60,               # Current RexyRunner.py default
    "max_cluster": 3,                 # Current RexyRunner.py default (1..3)
    "flier_min_score": 80,            # Current RexyRunner.py default
    "flier_min_speed": 3.4,           # Current RexyRunner.py default
    "flier_prob": 0.022,              # Slightly more mosquitoes (overlaps prevented by safe_flier_gap)
    "max_fliers": 1,                  # Current RexyRunner.py default
}


# ==============================================================================
# LEVEL 3 (Score 300 - 399) - Owner: NICK
# Customized: Keep mirror false to reverse from level 2, adjusted flier min speed and probability for more fliers
# ==============================================================================
LEVEL_3_NICK = {
    "id": 3,
    "name": "LEVEL 3",
    "owner": "NICK",
    "start_score": 300,               # Score 300 - 399
    "night_mode": "day",              # Day swap after Level 2 Dark Mode
    "mirror": False,                  # Normal left-to-right run
    "speed_start": SPEED_START,       # 2.8 (from common.py)
    "speed_max": SPEED_MAX,           # 6.5 (from common.py)
    "acceleration": ACCELERATION,     # 0.0018 (from common.py)
    "min_gap": MIN_GAP,               # 44 (from common.py)
    "gap_coeff": GAP_COEFF,           # 0.65 (from common.py)
    "spawn_prob": SPAWN_PROB,         # 0.04 (from common.py)
    "thin_prob": 0.15,                # Current RexyRunner.py default
    "small_prob": 0.60,               # Current RexyRunner.py default
    "max_cluster": 3,                 # Current RexyRunner.py default (1..3)
    "flier_min_score": 80,            # Current RexyRunner.py default
    "flier_min_speed": 4,             # Current RexyRunner.py default
    "flier_prob": 0.3,                # Current RexyRunner.py default
    "max_fliers": 1,                  # Current RexyRunner.py default
}


# ==============================================================================
# LEVEL 4 (Score 400+ Endless) — Owner: KERRY
# TODO (KERRY): Customize Level 4 endless tuning values below!
# ==============================================================================
LEVEL_4_KERRY = {
    "id": 4,
    "name": "LEVEL 4",
    "owner": "KERRY",
    "start_score": 400,               # Score 400+ (Endless)
    "night_mode": "cycle",            # Swaps day/night at 400 and every 100 pts after
    "mirror": True,                   # Mirror mode returns after Level 3
    "mirror_score": 430,              # Mirror kicks in at 430
    "speed_start": SPEED_START,       # 2.8 (from common.py)
    "speed_max": SPEED_MAX,           # 6.5 (from common.py)
    "acceleration": ACCELERATION,     # 0.0018 (from common.py)
    "min_gap": MIN_GAP,               # 44 (from common.py)
    "gap_coeff": GAP_COEFF,           # 0.65 (from common.py)
    "spawn_prob": SPAWN_PROB,         # 0.04 (from common.py)
    "thin_prob": 0.05,                # Decrease thin probability for level 4 to 0.05
    "small_prob": 0.60,               # Current RexyRunner.py default
    "max_cluster": 3,                 # Current RexyRunner.py default (1..3)
    "flier_min_score": 80,            # Current RexyRunner.py default
    "flier_min_speed": 5,             # Minimum run speed required before aerial fliers can appear
    "flier_prob": 0.6,                # Double the flier probability from level 3
    "max_fliers": 1,                  # Current RexyRunner.py default
}


# ==============================================================================
# Shared Level Registry & Lookup Helpers
# ==============================================================================
ALL_LEVELS = [
    LEVEL_1_BON,
    LEVEL_2_JACKIE,
    LEVEL_3_NICK,
    LEVEL_4_KERRY,
]


def get_level(index):
    """Retrieve level dictionary by index, safely clamped to valid range."""
    if not ALL_LEVELS:
        return LEVEL_1_BON
    idx = max(0, min(len(ALL_LEVELS) - 1, int(index)))
    return ALL_LEVELS[idx]


def get_level_count():
    return len(ALL_LEVELS)


def get_level_index_for_score(score):
    """Return the active level index (0..3) for the given score."""
    active_idx = 0
    for idx, lvl in enumerate(ALL_LEVELS):
        if score >= lvl.get("start_score", idx * 100):
            active_idx = idx
    return active_idx
