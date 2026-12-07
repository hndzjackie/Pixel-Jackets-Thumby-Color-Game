# themes/theme_template.py
# READ-ONLY BLUEPRINT / INTERFACE TEMPLATE
#
# HOW TO CREATE A CHARACTER THEME:
# 1. Duplicate this file into your new theme file:
#       e.g. themes/groot/theme.py  (Jackie's dog)
#       e.g. themes/buzz/theme.py   (GT Yellow Jacket)
# 2. Open themes/__init__.py and add your new theme to ALL_THEMES:
#       from themes.groot.theme import THEME as THEME_GROOT
#       ALL_THEMES = [THEME_REXY, THEME_GROOT]
#
# THAT'S IT! The game will automatically show your character in the menu!

from common import make_color,register_multicolor_sprite

# -------------------------------
# 1. Custom Day & Night Palettes
# -------------------------------
# Use make_color(r, g, b) where r, g, b are floats between 0.0 and 1.0.
DAY_PALETTE = {
    "bg":       make_color(0.365, 0.541, 0.651),   # Sky color
    "fg":       make_color(0.080, 0.120, 0.18),   # HUD & text color
    "player":   make_color(0.70, 0.56, 0.00),   # Runner color
    "obstacle": make_color(1.0, 0.471, 0.078),   # Ground hazards
    "flier":    make_color(0.157, 0.686, 0.922),   # Flying hazard
    "scenery":  make_color(1.00, 1.00, 1.00),   # Clouds / background scenery
    "ground":   make_color(0.60, 0.75, 0.85),   # Ground path
}

NIGHT_PALETTE = {
    "bg":       make_color(0.055, 0.059, 0.192),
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
    "000010001000",
    "000001110000",
    "000011111000",
    "000111111100",
    "001111110110",
    "011111111110",
    "110111111110",
    "110111111100",
    "011111111000",
    "001111100000",
    "000100100000",
    "000110110000",
]
 

# -------------------------------
# 3. Custom Sprites
# -------------------------------
# Draw your own pixel art, or leave REXY_THEME as working defaults!
BUZZ_SCALE = 2.00
FLIER_SCALE = 1.25
 
BUZZ_SPRITE_COLORS = {
    # Buzz palette 
    "1": make_color(0.000, 0.000, 0.000),  # Outline black RGB(0, 0, 0)
    "2": make_color(0.984, 0.949, 0.212),  # Body yellow RGB(251, 242, 54)
    "3": make_color(1.000, 1.000, 1.000),  # Eye / frisbee highlight white RGB(255, 255, 255)
    "4": make_color(0.373, 0.804, 0.894),  # Crash tear blue RGB(95, 205, 228)
    # obstacle outline
    "5": make_color(0.078, 0.078, 0.078),  # Obstacle outline RGB(20, 20, 20)
    # Frisbee palette 
    "6": make_color(0.157, 0.686, 0.922),  # Frisbee blue RGB(40, 175, 235)
    "7": make_color(1.000, 0.780, 0.173),  # Gold accent RGB(255, 199, 44)
    "8": make_color(0.078, 0.431, 0.686),  # Frisbee rim blue RGB(20, 110, 175)
    # Books palette 
    "9": make_color(0.176, 0.588, 0.294),  # Book green RGB(45, 150, 75)
    "A": make_color(0.961, 0.910, 0.784),  # Page cream RGB(245, 232, 200)
    "B": make_color(0.784, 0.176, 0.176),  # Book red RGB(200, 45, 45)
    "C": make_color(0.137, 0.235, 0.510),  # Book navy RGB(35, 60, 130)
    # Cone palette 
    "D": make_color(1.000, 0.471, 0.078),  # Cone orange RGB(255, 120, 20)
    "E": make_color(0.804, 0.314, 0.039),  # Cone shadow RGB(205, 80, 10)
    "F": make_color(0.961, 0.961, 0.961),  # Cone stripe white RGB(245, 245, 245)
    "G": make_color(0.627, 0.627, 0.627),  # Cone stripe shadow RGB(160, 160, 160)
}
 
# -------------------------------
# Buzz Movement Sprites 
# -------------------------------
# Frame 1: run (legs apart)
RUNNER_RUN_1 = register_multicolor_sprite([
    "0000000000100010",
    "0001100000011100",
    "0010010000111110",
    "0010001001222221",
    "0010001012221321",
    "0001000112221121",
    "0000111111222221",
    "0011111221122210",
    "0121221222111100",
    "1221221222100000",
    "0121221221000000",
    "0011111110000000",
    "0000010001000000",
    "0000100000101000",
    "0001000000011000",
    "0001100000000000",
], BUZZ_SPRITE_COLORS, scale=BUZZ_SCALE)
 
# Frame 2: stand 
RUNNER_STAND = register_multicolor_sprite([
    "0000000000100010",
    "0001100000011100",
    "0010010000111110",
    "0010001001222221",
    "0010001012221321",
    "0001000112221121",
    "0000111111222221",
    "0011111221122210",
    "0121221222111100",
    "1221221222100000",
    "0121221221000000",
    "0011111110000000",
    "0000010010000000",
    "0000010010000000",
    "0000010010000000",
    "0000011011000000",
], BUZZ_SPRITE_COLORS, scale=BUZZ_SCALE)
 
# Frame 3: run (legs crossed)
RUNNER_RUN_3 = register_multicolor_sprite([
    "0000000000100010",
    "0001100000011100",
    "0010010000111110",
    "0010001001222221",
    "0010001012221321",
    "0001000112221121",
    "0000111111222221",
    "0011111221122210",
    "0121221222111100",
    "1221221222100000",
    "0121221221000000",
    "0011111110000000",
    "0000010010000000",
    "0000110110000000",
    "0000100100000000",
    "0000000000000000",
], BUZZ_SPRITE_COLORS, scale=BUZZ_SCALE)
 
# Frame 4: crouch
RUNNER_DUCK_1 = register_multicolor_sprite([
    "0000000000000000",
    "0000000000000000",
    "0000000000100010",
    "0000000000011100",
    "0011100000111110",
    "0100001001222221",
    "0010001012221321",
    "0010000112221121",
    "0001111111222221",
    "0011111221122210",
    "0121221222111100",
    "1221221222100000",
    "0121221221000000",
    "0011111110000000",
    "0000010010000000",
    "0000110110000000",
], BUZZ_SPRITE_COLORS, scale=BUZZ_SCALE)
 
#  crash 
RUNNER_CRASH = register_multicolor_sprite([
    "0000000000000000",
    "0000010000100000",
    "0000010001000000",
    "0000010001000000",
    "0000111010000000",
    "0001221110000000",
    "0011221110000000",
    "0111221221000000",
    "1221221222100000",
    "0121221222111100",
    "0011221221122210",
    "0011221112222221",
    "0141111412122121",
    "1144444112212211",
    "0114441101222221",
    "0011111000111110",
], BUZZ_SPRITE_COLORS, scale=BUZZ_SCALE)
 
# -------------------------------
# Buzz Obstacles (Books, Traffic Cone & 2-Frame Spinning Frisbee)
# -------------------------------

_BOOKS_SHORT = [
    "00555555555550",
    "005CCCCCCCCC50",
    "005AAAAAAAAC50",
    "005CCCCCCCCC50",
    "55555555555555",
    "5B7BBBBBBBB7B5",
    "5B7BAAAAAAB7B5",
    "5B7BBBBBBBB7B5",
    "55555555555555",
]
 
_BOOKS_TALL = [
    "00055555555500",
    "00059799979500",
    "0005979A979500",
    "00059799979500",
    "05555555555550",
    "05BBBBBBBBBB50",
    "05AAAAAAAAAB50",
    "05BBBBBBBBBB50",
    "55555555555555",
    "5C7CCCCCCCC7C5",
    "5C7CAAAAAAC7C5",
    "5C7CCCCCCCC7C5",
    "55555555555555",
]
 
_CONE = [
    "00000055000000",
    "000005DE500000",
    "000005DE500000",
    "00005FFFG50000",
    "00005FFFG50000",
    "00005DDDE50000",
    "0005DDDDEE5000",
    "0005DDDDEE5000",
    "0005FFFFFG5000",
    "005FFFFFFGG500",
    "005DDDDDDEE500",
    "005DDDDDDEE500",
    "05DDDDDDDDEE50",
    "55555555555555",
    "5EEEEEEEEEEEE5",
    "55555555555555",
]
 
_FRISBEE_1 = [
    "0000555555550000",
    "0055666666665500",
    "0566336666666650",
    "5666666666676665",
    "5888888888888885",
    "0558888888888550",
    "0005555555555000",
]
 
_FRISBEE_2 = [
    "0000555555550000",
    "0055666666665500",
    "0566666666336650",
    "5666766666666665",
    "5888888888888885",
    "0558888888888550",
    "0005555555555000",
]
 

_BOOKS_SHORT_PAIR = [r + "0" + r for r in _BOOKS_SHORT]
_BOOKS_TALL_PAIR  = [r + "0" + r for r in _BOOKS_TALL]
_CONE_PAIR        = [r + "0" + r for r in _CONE]

CONE_THIN     = register_multicolor_sprite(list(_CONE), BUZZ_SPRITE_COLORS, scale=1.00)
BOOKS_SMALL_1 = register_multicolor_sprite(list(_BOOKS_SHORT), BUZZ_SPRITE_COLORS, scale=1.50)
BOOKS_SMALL_2 = register_multicolor_sprite(list(_BOOKS_SHORT_PAIR), BUZZ_SPRITE_COLORS, scale=1.25)
BOOKS_SMALL_3 = register_multicolor_sprite(list(_CONE_PAIR), BUZZ_SPRITE_COLORS, scale=1.10)
BOOKS_LARGE_1 = register_multicolor_sprite(list(_BOOKS_TALL), BUZZ_SPRITE_COLORS, scale=1.50)
BOOKS_LARGE_2 = register_multicolor_sprite(list(_BOOKS_TALL_PAIR), BUZZ_SPRITE_COLORS, scale=1.35)
BOOKS_LARGE_3 = register_multicolor_sprite(list(_BOOKS_TALL_PAIR), BUZZ_SPRITE_COLORS, scale=1.25)

FRISBEE_1 = register_multicolor_sprite(list(_FRISBEE_1), BUZZ_SPRITE_COLORS, scale=FLIER_SCALE)
FRISBEE_2 = register_multicolor_sprite(list(_FRISBEE_2), BUZZ_SPRITE_COLORS, scale=FLIER_SCALE)

SCENERY = [] 
GROUND_TILES = [] 

OBSTACLES = {
    "small_1": BOOKS_SMALL_1,
    "small_2": BOOKS_SMALL_2,
    "small_3": BOOKS_SMALL_3,
    "large_1": BOOKS_LARGE_1,
    "large_2": BOOKS_LARGE_2,
    "large_3": BOOKS_LARGE_3,
    "thin_1":  CONE_THIN,
    "thin_2":  CONE_THIN,
    "flier":   [FRISBEE_1, FRISBEE_2],
}
 

# -------------------------------
# 4. Master Theme Dictionary
# -------------------------------
THEME = {
    "id": 1,
    "name": "BUZZ",
    "author": "BON",
    "icon": CHAR_ICON,
    "palette": {
        "day": DAY_PALETTE,
        "night": NIGHT_PALETTE,
    },
    "bg_files": {
        "day": "sprite_sheets/buzz/bg_day.bin",
        "night": "sprite_sheets/buzz/bg_night.bin",
    },
    "player": {
        "stand": RUNNER_STAND,
        "run": [RUNNER_RUN_1, RUNNER_STAND, RUNNER_RUN_3, RUNNER_STAND],
        "duck": [RUNNER_DUCK_1],
        "crash": RUNNER_CRASH,
    },
    "obstacles": OBSTACLES,
    "scenery": SCENERY,
    "ground_tiles": GROUND_TILES,
}
