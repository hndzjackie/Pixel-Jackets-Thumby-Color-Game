# themes/theme_bear.py
# Kerry's Character Theme: Bear

from common import make_color, register_multicolor_sprite
from themes.rexy.theme import THEME as REXY_THEME
from themes.bear.rgb_movement import (
    BEAR_SPRITE_COLORS,
    BEAR_STAND,
    BEAR_RUN_1,
    BEAR_RUN_2,
    BEAR_RUN_3,
    BEAR_CROUCH,
    BEAR_CRASH,
    BEAR_OBS_FLYING,
    BEAR_OBS_GROUND,
    BEAR_JUMP,
)

# -------------------------------
# 1. Custom Day & Night Palettes
# -------------------------------
# Use make_color(r, g, b) where r, g, b are floats between 0.0 and 1.0.
DAY_PALETTE = {
    "bg":       make_color(0.3647, 0.5412, 0.6510),   # Sky color - RGB(93, 138, 166)
    "fg":       make_color(0.080, 0.120, 0.180),      # HUD & text color - RGB(20, 31, 46)
    "player":   make_color(0.5882, 0.3765, 0.1961),   # Bear fur color - RGB(150, 96, 50)
    "obstacle": make_color(0.4863, 0.3137, 0.1647),   # Ground hazards - RGB(124, 80, 42)
    "flier":    make_color(0.85, 0.25, 0.20),         # Flying hazard - RGB()
    "scenery":  make_color(0.2157, 0.1686, 0.1373),   # Trees / background scenery - RGB(55, 43, 35)
    "ground":   make_color(0.3922, 0.5137, 0.3176),   # Grass - RGB(100, 131, 81)
}

NIGHT_PALETTE = {
    "bg":       make_color(0.0549, 0.0588, 0.1922),   # Sky color - RGB(14, 15, 49)
    "fg":       make_color(0.960, 0.900, 0.550),      # HUD & text color - RGB(245, 230, 140)
    "player":   make_color(0.5882, 0.3765, 0.1961),   # Bear fur color - RGB(150, 96, 50)
    "obstacle": make_color(0.4863, 0.3137, 0.1647),   # Ground hazards - RGB(124, 80, 42)
    "flier":    make_color(1.00, 0.40, 0.35),         # Flying hazard - RGB()
    "scenery":  make_color(0.145, 0.106, 0.090),      # Trees / background scenery - RGB(37, 27, 23)
    "ground":   make_color(0.059, 0.094, 0.047),      # Grass - RGB(15, 24, 12)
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
        "duck": [BEAR_CROUCH],
        "crash": BEAR_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
