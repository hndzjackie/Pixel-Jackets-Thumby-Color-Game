# themes/theme_groot.py
# Jackie's Character Theme: Groot (25x16 Multi-Color Sprites & 128x128 Day/Night Backgrounds)

from common import make_color, register_multicolor_sprite
from themes.theme_rexy import THEME as REXY_THEME

# -------------------------------
# Custom Day & Night Palettes
# -------------------------------
# Matched to Jackie's 128x128 Day & Dark Mode house backgrounds
DAY_PALETTE = {
    "bg":       make_color(0.365, 0.541, 0.651),  # Sky blue from groot_bg_day.png
    "fg":       make_color(0.080, 0.120, 0.180),  # Crisp dark HUD text
    "player":   make_color(0.580, 0.525, 0.435),  # Groot's tan/taupe coat color
    "obstacle": make_color(0.251, 0.173, 0.173),  # Dark bark brown for yard hazards
    "flier":    make_color(0.800, 0.220, 0.180),  # Flying hazard accent
    "scenery":  make_color(0.950, 0.960, 0.980),  # Scenery fallback
    "ground":   make_color(0.240, 0.360, 0.180),  # Lawn green accent
}

NIGHT_PALETTE = {
    "bg":       make_color(0.055, 0.059, 0.192),  # Deep night sky from groot_bg_night.png
    "fg":       make_color(0.960, 0.900, 0.550),  # Warm window-light gold for HUD text
    "player":   make_color(0.580, 0.525, 0.435),  # Groot's tan/taupe coat color
    "obstacle": make_color(0.550, 0.620, 0.480),  # Lit sage/wood obstacle contrast at night
    "flier":    make_color(1.000, 0.420, 0.350),  # Night flying hazard
    "scenery":  make_color(0.250, 0.350, 0.550),  # Night scenery fallback
    "ground":   make_color(0.114, 0.169, 0.086),  # Night grass accent
}

# -------------------------------
# 12x12 Character Select Icon
# -------------------------------
CHAR_ICON = [
    "000000011100",
    "110000111110",
    "110000110111",
    "011111111110",
    "011111111100",
    "001111111000",
    "001111111000",
    "001100011000",
    "001100011000",
    "001110011100",
    "000000000000",
    "000000000000",
]

# -------------------------------
# Multi-Color 25x16 Sprites (from sprite_sheets/groot_*.png)
# -------------------------------
# Scale factor for Groot's 25x16 sprites:
# 2.0 = 50x32 px (original 2x), 1.5 = 38x24 px, 1.25 = 31x20 px, 1.0 = 25x16 px
GROOT_SCALE = 1.25

GROOT_SPRITE_COLORS = {
    "1": make_color(0.000, 0.000, 0.000),  # Outline black RGB(0, 0, 0)
    "2": make_color(0.580, 0.525, 0.435),  # Coat tan/taupe RGB(148, 134, 111)
    "3": make_color(0.004, 0.000, 0.075),  # Ear shadow RGB(1, 0, 19)
    "4": make_color(1.000, 1.000, 1.000),  # Eye highlight white RGB(255, 255, 255)
    "5": make_color(0.039, 0.039, 0.031),  # Snout shadow RGB(10, 10, 8)
    "6": make_color(0.055, 0.051, 0.043),  # Collar/shoulder accent RGB(14, 13, 11)
}

# sprite_sheets/groot_stand.png (25x16)
RUNNER_STAND = register_multicolor_sprite([
    "0000000000000001111100000",
    "1111100000000011122311000",
    "1222100000000012121121000",
    "1212100000000112121211100",
    "1211111111111122111214110",
    "1222222222222222222215111",
    "1112222222222222222222211",
    "0012222222222222222112211",
    "0012226222222211211111110",
    "0012221222221221110000000",
    "0012211111111221100000000",
    "0012210000001221000000000",
    "0012211000001221100000000",
    "0012221100001222110000000",
    "0012222100001222210000000",
    "0011111100001111110000000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

# sprite_sheets/groot_run.png (25x16)
RUNNER_RUN_2 = register_multicolor_sprite([
    "0000000000000001111100000",
    "1111100000000011122311000",
    "1222100000000012121121000",
    "1212100000000112121211100",
    "1211111111111122111214110",
    "1222222222222222222215111",
    "1112222222222222222222211",
    "0012222222222222222112211",
    "0012226222222211211111110",
    "0012221222221221110000000",
    "0012211111111221100000000",
    "0012211000001221100000000",
    "0012221100001222110000000",
    "0012222100001222210000000",
    "0011111100001111110000000",
    "0000000000000000000000000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

# sprite_sheets/groot_crouch.png (25x14, top 2 empty rows trimmed for lower profile)
RUNNER_DUCK_1 = register_multicolor_sprite([
    "1111100000000000000000000",
    "1222100000000000000000000",
    "1212100000000001111100000",
    "1211111111111111122311000",
    "1222222222222222121121000",
    "1112222222222222121211100",
    "0012222222222222111214110",
    "0012222222222222222215111",
    "0012221222222222222222211",
    "0012211111111222222112211",
    "0012211000001211211111110",
    "0012221100001221110000000",
    "0012222100001222210000000",
    "0011111100001111110000000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

# 2nd crouch frame with lifted paws (matching groot_run leg motion while staying low)
RUNNER_DUCK_2 = register_multicolor_sprite([
    "1111100000000000000000000",
    "1222100000000000000000000",
    "1212100000000001111100000",
    "1211111111111111122311000",
    "1222222222222222121121000",
    "1112222222222222121211100",
    "0012222222222222111214110",
    "0012222222222222222215111",
    "0012221222222222222222211",
    "0012211111111222222112211",
    "0012221100001211211111110",
    "0012222100001222210000000",
    "0011111100001111110000000",
    "0000000000000000000000000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

RUNNER_CRASH = RUNNER_STAND

OBSTACLES    = REXY_THEME["obstacles"]
SCENERY      = []  # Static 128x128 background already includes house, trees, and sky
GROUND_TILES = []  # Static 128x128 background already includes the front lawn

# -------------------------------
# Master Theme Dictionary
# -------------------------------
THEME = {
    "id": 1,
    "name": "GROOT",
    "author": "JACKIE",
    "icon": CHAR_ICON,
    "palette": {
        "day": DAY_PALETTE,
        "night": NIGHT_PALETTE,
    },
    "bg_files": {
        "day": "sprite_sheets/groot/bg_day.bin",
        "night": "sprite_sheets/groot/bg_night.bin",
    },
    "player": {
        "stand": RUNNER_STAND,
        "run": [RUNNER_STAND, RUNNER_RUN_2],
        "duck": [RUNNER_DUCK_1, RUNNER_DUCK_2],
        "crash": RUNNER_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
