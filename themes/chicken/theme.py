from common import make_color
from themes.rexy.theme import THEME as REXY_THEME
from themes.chicken.rgb_movement import (
    CHICKEN_STAND,
    CHICKEN_RUN_1,
    CHICKEN_RUN_2,
    CHICKEN_CROUCH,
    CHICKEN_CRASH,
    CHICKEN_JUMP,
    CHICKEN_OBS_GROUND,
    CHICKEN_OBS_FLYING,
)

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
OBSTACLES    = REXY_THEME["obstacles"]
#OBSTACLES = {
#    "small_1": CHICKEN_OBS_GROUND,
#    "small_2": CHICKEN_OBS_GROUND,
#    "small_3": CHICKEN_OBS_GROUND,
#    "large_1": CHICKEN_OBS_GROUND,
#    "large_2": CHICKEN_OBS_GROUND,
#    "large_3": CHICKEN_OBS_GROUND,
#    "thin_1":  CHICKEN_OBS_GROUND,
#    "thin_2":  CHICKEN_OBS_GROUND,
#    "flier":   CHICKEN_OBS_FLYING,
#}
SCENERY      = REXY_THEME["scenery"]
GROUND_TILES = REXY_THEME["ground_tiles"]

# -------------------------------
# 4. Master Theme Dictionary
# -------------------------------
THEME = {
    "id": 1,
    "name": "CHICKEN",
    "author": "NICK",
    "icon": CHAR_ICON,
    "palette": {
        "day": DAY_PALETTE,
        "night": NIGHT_PALETTE,
    },
    "bg_files": {
        "day": "sprite_sheets/chicken/bg_day.bin",
    },
    "player": {
        "stand": CHICKEN_STAND,
        "run": [CHICKEN_RUN_1, CHICKEN_RUN_2],
        "duck": CHICKEN_CROUCH,
        "crash": CHICKEN_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
