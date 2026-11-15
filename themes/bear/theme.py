# themes/theme_bear.py
# Kerry's Character Theme: Bear

from common import make_color, register_multicolor_sprite
from themes.theme_rexy import THEME as REXY_THEME
from rgb_movement import (
    BEAR_SPRITE_COLORS,
    BEAR_STAND,
    BEAR_RUN_1,
    BEAR_RUN_2,
    BEAR_RUN_3,
    BEAR_DUCK_1,
    BEAR_CRASH,
)

# -------------------------------
# 1. Custom Day & Night Palettes
# -------------------------------
# Use make_color(r, g, b) where r, g, b are floats between 0.0 and 1.0.
DAY_PALETTE = {
    "bg":       make_color(0.11, 0.34, 0.20),   # Sky color - RGB(93, 138, 166)
    "fg":       make_color(0.10, 0.15, 0.25),   # HUD & text color - RGB()
    "player":   make_color(0.95, 0.50, 0.10),   # Bear fur color - RGB(150, 96, 50)
    "obstacle": make_color(0.30, 0.55, 0.85),   # Ground hazards - RGB(124, 80, 42)
    "flier":    make_color(0.85, 0.25, 0.20),   # Flying hazard - RGB()
    "scenery":  make_color(1.00, 1.00, 1.00),   # Trees / background scenery - RGB(55, 43, 35)
    "ground":   make_color(0.60, 0.75, 0.85),   # Grass - RGB(100, 131, 81)
}

NIGHT_PALETTE = {
    "bg":       make_color(0.04, 0.08, 0.18),   # Sky color - RGB(14, 15, 49)
    "fg":       make_color(1.00, 1.00, 1.00),   # HUD & text color - RGB()
    "player":   make_color(1.00, 0.70, 0.20),   # Bear fur color - RGB(150, 96, 50)
    "obstacle": make_color(0.40, 0.75, 0.95),   # Ground hazards - RGB(124, 80, 42)
    "flier":    make_color(1.00, 0.40, 0.35),   # Flying hazard - RGB()
    "scenery":  make_color(0.25, 0.35, 0.55),   # Trees / background scenery - RGB(37, 27, 23)
    "ground":   make_color(0.30, 0.40, 0.55),   # Grass - RGB(15, 24, 12)
}

# -------------------------------
# 2. 12x12 Character Select Icon
# -------------------------------

# Draw a 12x12 pixel icon for the select menu ('1' = pixel, '0' = empty)
CHAR_ICON = register_multicolor_sprite([
    "000000000000",
    "000110011000",
    "001221122100",
    "001333333100",
    "013333333310",
    "013313313310",
    "013334433310",
    "013341143310",
    "013344443310",
    "013333333310",
    "001111111100",
    "000000000000",
], BEAR_SPRITE_COLORS)

# -------------------------------
# 3. Default Sprites
# -------------------------------

# Obstacles
OBSTACLES    = REXY_THEME["obstacles"]

# Background
SCENERY      = []
GROUND_TILES = []

# -------------------------------
# 4. Master Theme Dictionary
# -------------------------------
THEME = {
    "id": 1,
    "name": "BEAR",
    "author": "KERRY",
    "icon": CHAR_ICON,
    "palette": {
        "day": DAY_PALETTE,
        "night": NIGHT_PALETTE,
    },
    "player": {
        "stand": BEAR_STAND,
        "run": [BEAR_RUN_1, BEAR_RUN_2, BEAR_RUN_3],
        "duck": [BEAR_DUCK_1],
        "crash": BEAR_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
