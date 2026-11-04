# themes/theme_template.py
# READ-ONLY BLUEPRINT / INTERFACE TEMPLATE
#
# HOW TO CREATE A CHARACTER THEME:
# 1. Duplicate this file into your new theme file:
#       e.g. themes/theme_groot.py  (Jackie's dog)
#       e.g. themes/theme_buzz.py   (GT Yellow Jacket)
#       e.g. themes/theme_penguin.py (Bon's animal)
# 2. Open themes/__init__.py and add your new theme to ALL_THEMES:
#       from themes.theme_groot import THEME as THEME_GROOT
#       ALL_THEMES = [THEME_REXY, THEME_GROOT]
#
# THAT'S IT! The game will automatically show your character in the menu!

from common import make_color
from themes.theme_rexy import THEME as REXY_THEME

# -------------------------------
# 1. Custom Day & Night Palettes
# -------------------------------
# Use make_color(r, g, b) where r, g, b are floats between 0.0 and 1.0.
DAY_PALETTE = {
    "bg":       make_color(0.85, 0.95, 1.00),   # Sky color
    "fg":       make_color(0.10, 0.15, 0.25),   # HUD & text color
    "player":   make_color(0.95, 0.50, 0.10),   # Runner color
    "obstacle": make_color(0.30, 0.55, 0.85),   # Ground hazards
    "flier":    make_color(0.85, 0.25, 0.20),   # Flying hazard
    "scenery":  make_color(1.00, 1.00, 1.00),   # Clouds / background scenery
    "ground":   make_color(0.60, 0.75, 0.85),   # Ground path
}

NIGHT_PALETTE = {
    "bg":       make_color(0.04, 0.08, 0.18),
    "fg":       make_color(1.00, 1.00, 1.00),
    "player":   make_color(1.00, 0.70, 0.20),
    "obstacle": make_color(0.40, 0.75, 0.95),
    "flier":    make_color(1.00, 0.40, 0.35),
    "scenery":  make_color(0.25, 0.35, 0.55),
    "ground":   make_color(0.30, 0.40, 0.55),
}

# -------------------------------
# 2. 12x12 Character Select Icon
# -------------------------------
# Draw a 12x12 pixel icon for the select menu ('1' = pixel, '0' = empty)
CHAR_ICON = [
    "000111111000",
    "001111111100",
    "011001100110",
    "011001100110",
    "011111111110",
    "001111111100",
    "000111111000",
    "000011110000",
    "000111111000",
    "001101101100",
    "001100001100",
    "000000000000",
]

# -------------------------------
# 3. Custom Sprites
# -------------------------------
# Draw your own pixel art, or leave REXY_THEME as working defaults!
RUNNER_STAND  = REXY_THEME["player"]["stand"]
RUNNER_RUN_1  = REXY_THEME["player"]["run"][0]
RUNNER_RUN_2  = REXY_THEME["player"]["run"][1]
RUNNER_DUCK_1 = REXY_THEME["player"]["duck"][0]
RUNNER_DUCK_2 = REXY_THEME["player"]["duck"][1]
RUNNER_CRASH  = REXY_THEME["player"]["crash"]

OBSTACLES    = REXY_THEME["obstacles"]
SCENERY      = REXY_THEME["scenery"]
GROUND_TILES = REXY_THEME["ground_tiles"]

# -------------------------------
# 4. Master Theme Dictionary
# -------------------------------
THEME = {
    "id": 1,
    "name": "MY CHARACTER",
    "author": "DEVELOPER",
    "icon": CHAR_ICON,
    "palette": {
        "day": DAY_PALETTE,
        "night": NIGHT_PALETTE,
    },
    "player": {
        "stand": RUNNER_STAND,
        "run": [RUNNER_RUN_1, RUNNER_RUN_2],
        "duck": [RUNNER_DUCK_1, RUNNER_DUCK_2],
        "crash": RUNNER_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
