# themes/groot/theme.py
# Jackie's Character Theme: Groot (25x16 Multi-Color Sprites, Custom Obstacles & 128x128 Backgrounds)

from common import make_color, register_multicolor_sprite

# -------------------------------
# Custom Day & Night Palettes
# -------------------------------
# Matched to Jackie's 128x128 Day & Dark Mode house backgrounds
DAY_PALETTE = {
    "bg":       make_color(0.365, 0.541, 0.651),  # Sky blue from bg_day.png
    "fg":       make_color(0.080, 0.120, 0.180),  # Crisp dark HUD text
    "player":   make_color(0.060, 0.240, 0.080),  # Dark forest green UI accent (Groot sprite uses multicolor map)
    "obstacle": make_color(0.839, 0.188, 0.157),  # Fire hydrant red fallback
    "flier":    make_color(0.851, 0.224, 0.200),  # Mosquito red-eye accent
    "scenery":  make_color(0.950, 0.960, 0.980),  # Scenery fallback
    "ground":   make_color(0.240, 0.360, 0.180),  # Lawn green accent
}

NIGHT_PALETTE = {
    "bg":       make_color(0.055, 0.059, 0.192),  # Deep night sky from bg_night.png
    "fg":       make_color(0.960, 0.900, 0.550),  # Warm window-light gold for HUD text
    "player":   make_color(0.580, 0.525, 0.435),  # Groot's tan/taupe coat color (readable on dark bg)
    "obstacle": make_color(0.839, 0.188, 0.157),  # Fire hydrant red fallback
    "flier":    make_color(1.000, 0.420, 0.350),  # Night flying hazard accent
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
# Shared Color Map (Groot + Fire Hydrant + Mosquito)
# -------------------------------
GROOT_SCALE = 1.50
FLIER_SCALE = 1.45

GROOT_SPRITE_COLORS = {
    # Groot palette (stand.png, run.png, crouch.png)
    "1": make_color(0.000, 0.000, 0.000),  # Outline black RGB(0, 0, 0)
    "2": make_color(0.580, 0.525, 0.435),  # Coat tan/taupe RGB(148, 134, 111)
    "3": make_color(0.004, 0.000, 0.075),  # Ear shadow RGB(1, 0, 19)
    "4": make_color(1.000, 1.000, 1.000),  # Eye highlight white RGB(255, 255, 255)
    "5": make_color(0.039, 0.039, 0.031),  # Snout shadow RGB(10, 10, 8)
    "6": make_color(0.588, 0.522, 0.431),  # Coat warm midtone RGB(150, 133, 110)
    "7": make_color(0.573, 0.518, 0.431),  # Coat shading RGB(146, 132, 110)
    "8": make_color(0.055, 0.051, 0.043),  # Collar/shoulder accent RGB(14, 13, 11)
    "9": make_color(0.588, 0.525, 0.435),  # Chest highlight RGB(150, 134, 111)
    "A": make_color(0.600, 0.541, 0.455),  # Inner leg light tan RGB(153, 138, 116)
    "B": make_color(0.600, 0.541, 0.451),  # Back leg tan RGB(153, 138, 115)
    "C": make_color(0.024, 0.027, 0.027),  # Stride outline dark RGB(6, 7, 7)
    "D": make_color(0.039, 0.047, 0.047),  # Paw outline dark RGB(10, 12, 12)
    "E": make_color(0.071, 0.075, 0.071),  # Stride shadow RGB(18, 19, 18)
    # Fire hydrant palette (sprite_sheets/groot/obs_ground.png)
    "F": make_color(0.839, 0.188, 0.157),  # Hydrant red RGB(214, 48, 40)
    "G": make_color(0.851, 0.341, 0.388),  # Hydrant highlight pink-red RGB(217, 87, 99)
    "H": make_color(0.569, 0.051, 0.051),  # Hydrant shadow crimson RGB(145, 13, 13)
    # Mosquito palette (sprite_sheets/groot/obs_flying.png)
    "I": make_color(0.808, 0.910, 0.965),  # Translucent wing blue-white RGB(206, 232, 246)
    "J": make_color(0.851, 0.224, 0.200),  # Mosquito red eye RGB(217, 57, 51)
    "K": make_color(0.282, 0.282, 0.329),  # Mosquito body slate grey RGB(72, 72, 84)
}

# -------------------------------
# Groot Movement Sprites (sprite_sheets/groot/{stand,run,crouch}.png)
# -------------------------------
# sprite_sheets/groot/stand.png (25x16)
RUNNER_STAND = register_multicolor_sprite([
    "0000000000000001111100000",
    "1111100000000011122311000",
    "1222100000000012121121000",
    "1212100000000112121211100",
    "1211111111111122111214110",
    "1222222222222222222215111",
    "1112222222262222276222211",
    "0017222222222222227112211",
    "0112728222222211711111110",
    "0127221269221221110000000",
    "0122111111111221100000000",
    "01221AB100121221000000000",
    "01721AA100121221000000000",
    "012211A110121921100000000",
    "0126A1AA10121222110000000",
    "0111111110111111110000000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

# sprite_sheets/groot/run.png (25x16)
RUNNER_RUN_2 = register_multicolor_sprite([
    "0000000000000000000000000",
    "0000000000000001111100000",
    "1111100000000011122311000",
    "1222100000000012121121000",
    "1212111111111112121211100",
    "1211122222222122111214110",
    "1222222222262222222215111",
    "1112222222222222276222211",
    "0112728222222222227112211",
    "0C27221269222211711111110",
    "DD2DD11111111221110000000",
    "D27D9B1000121122100000000",
    "17D12ED000122112110000000",
    "12D22D0000112219211000000",
    "18DADD0000011211221100000",
    "111DD00000001111111100000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

# sprite_sheets/groot/crouch.png (25x13, top 3 empty rows trimmed for lower duck hitbox)
RUNNER_DUCK_1 = register_multicolor_sprite([
    "0000000000000001111100000",
    "1111100000000011122311000",
    "1222100000000012121121000",
    "1212100000000112121211100",
    "1211111111111122111214110",
    "1222222222222222222215111",
    "1112222222262222276222211",
    "0017222222222222227112211",
    "0112728222222211711111110",
    "0127221769221221110000000",
    "0122111111111221100000000",
    "0126A1AA10121222110000000",
    "0111111110111111110000000",
], GROOT_SPRITE_COLORS, scale=GROOT_SCALE)

RUNNER_CRASH = RUNNER_STAND

# -------------------------------
# Groot Obstacles (Fire Hydrant & 2-Frame Mosquito)
# -------------------------------
# Trimmed 12x15 Fire Hydrant from sprite_sheets/groot/obs_ground.png
_HYDRANT_BASE = [
    "000001100000",
    "000011110000",
    "0001FFFF1000",
    "001FGFFFH100",
    "011111111110",
    "001FGFFFH100",
    "111FGFFFH111",
    "1F1FGFFFH1F1",
    "111FGFFFH111",
    "001FGFFFH100",
    "001FGFFFH100",
    "001FGFFFH100",
    "011111111110",
    "01FFFFFFHH10",
    "011111111110",
]

_HYDRANT_PAIR = [r + "0" + r for r in _HYDRANT_BASE]

HYDRANT_SMALL_1 = register_multicolor_sprite(list(_HYDRANT_BASE), GROOT_SPRITE_COLORS, scale=1.25)
HYDRANT_SMALL_2 = register_multicolor_sprite(list(_HYDRANT_PAIR), GROOT_SPRITE_COLORS, scale=1.20)
HYDRANT_LARGE_1 = register_multicolor_sprite(list(_HYDRANT_BASE), GROOT_SPRITE_COLORS, scale=1.50)
HYDRANT_LARGE_2 = register_multicolor_sprite(list(_HYDRANT_PAIR), GROOT_SPRITE_COLORS, scale=1.35)

# 2-Frame 16x8 Mosquito from sprite_sheets/groot/obs_flying.png (32x16 sheet)
MOSQUITO_1 = register_multicolor_sprite([
    "0000000I100I1000",
    "0000000II10II100",
    "00000000II1II100",
    "0000111011111110",
    "1111JK11KKKKKKK1",
    "0000111011111110",
    "0000010010010000",
    "0000100100001000",
], GROOT_SPRITE_COLORS, scale=FLIER_SCALE)

MOSQUITO_2 = register_multicolor_sprite([
    "0000000000000000",
    "0000000000IIII10",
    "000000000IIIIII1",
    "0000111011111110",
    "1111JK11KKKKKKK1",
    "0000111011111110",
    "0000100010001000",
    "0000100001000100",
], GROOT_SPRITE_COLORS, scale=FLIER_SCALE)

OBSTACLES = {
    "small_1": HYDRANT_SMALL_1,
    "small_2": HYDRANT_SMALL_2,
    "small_3": HYDRANT_SMALL_2,
    "large_1": HYDRANT_LARGE_1,
    "large_2": HYDRANT_LARGE_2,
    "large_3": HYDRANT_LARGE_2,
    "thin_1":  HYDRANT_SMALL_1,
    "thin_2":  HYDRANT_SMALL_1,
    "flier":   [MOSQUITO_1, MOSQUITO_2],
}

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
        "duck": [RUNNER_DUCK_1],
        "crash": RUNNER_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
