# common.py
# Shared hardware constants, display utilities, font, and drawing helpers.
# All modules (player, obstacles, ui, themes, RexyRunner) import from here.

import sys
# Ensure both local and Thumby Color device paths are in sys.path
for p in ["/Games/RexyRunner", "."]:
    if p not in sys.path:
        sys.path.append(p)

import random
import framebuf

# Thumby Color engine imports (with safe fallbacks)
try:
    import engine_main
    import engine
    import engine_io
    import engine_draw
except ImportError:
    pass

# MicroPython json import
try:
    import ujson as jsonmod
except ImportError:
    import json as jsonmod

# -------------------------------
# Display / Hardware Constants
# -------------------------------
SCREEN_W = 128
SCREEN_H = 128
SPRITE_SCALE = 2
FPS_TARGET = 30

# Initialize FPS limit if engine is available
try:
    engine.fps_limit(FPS_TARGET)
except:
    pass

# -------------------------------
# Persistent High Score Storage
# -------------------------------
SAVE_FILES = [
    "/Games/RexyRunner/RexyRunnerSave.json",
    "RexyRunnerSave.json",
]

def load_hiscore():
    for path in SAVE_FILES:
        try:
            with open(path, "r") as f:
                data = jsonmod.load(f)
            if isinstance(data, dict) and "hiscore" in data:
                return int(data["hiscore"])
        except:
            pass
    return 0

def save_hiscore(hiscore):
    for path in SAVE_FILES:
        try:
            with open(path, "w") as f:
                jsonmod.dump({"hiscore": int(hiscore)}, f)
            return
        except:
            pass

# -------------------------------
# Color Helper Functions
# -------------------------------
def make_color(r, g, b):
    """Pack normalized RGB (0.0 - 1.0) into RGB565 / Color object."""
    r5 = int(max(0.0, min(1.0, r)) * 31)
    g6 = int(max(0.0, min(1.0, g)) * 63)
    b5 = int(max(0.0, min(1.0, b)) * 31)
    rgb565 = (r5 << 11) | (g6 << 5) | b5
    try:
        return engine_draw.Color(r, g, b)
    except:
        return rgb565

def color_to_int(color):
    return int(color.value) if hasattr(color, "value") else int(color)

# Static base colors
COL_WHITE = make_color(1.0, 1.0, 1.0)
COL_BLACK = make_color(0.0, 0.0, 0.0)

# -------------------------------
# Input Helpers
# -------------------------------
def btn_pressed(btn):
    """Check if button is currently held down."""
    val = getattr(btn, "is_pressed", False)
    return val() if callable(val) else bool(val)

def btn_just_pressed(btn):
    """Check if button was just pressed this frame."""
    val = getattr(btn, "is_just_pressed", False)
    return val() if callable(val) else bool(val)

# -------------------------------
# Pre-Compiled Span Helpers & Cache
# -------------------------------
_SPAN_CACHE = {}

def compile_spans(rows, scale=SPRITE_SCALE):
    """Pre-calculate horizontal pixel spans for fast fill_rect blitting."""
    spans = []
    h = len(rows)
    w = len(rows[0]) if h > 0 else 0
    for ry in range(h):
        row = rows[ry]
        rx = 0
        while rx < w:
            if row[rx] == '1':
                start_rx = rx
                while rx < w and row[rx] == '1':
                    rx += 1
                spans.append((ry * scale, start_rx * scale, (rx - start_rx) * scale))
            else:
                rx += 1
    return spans

def draw_rows(d, x, y, rows, color=None, scale=SPRITE_SCALE):
    """Draw rows using precompiled spans."""
    if not rows:
        return
    if color is None:
        color = COL_WHITE

    key = id(rows)
    spans = _SPAN_CACHE.get(key)
    if spans is None:
        spans = compile_spans(rows, scale)
        _SPAN_CACHE[key] = spans

    ix = int(x)
    iy = int(y)
    col_val = color_to_int(color)
    fill_rect = d.canvas.fill_rect
    for dy, dx, sw in spans:
        fill_rect(ix + dx, iy + dy, sw, scale, col_val)

def rows_size(rows, scale=SPRITE_SCALE):
    return (len(rows[0]) * scale, len(rows) * scale) if rows else (0, 0)

def aabb(ax, ay, aw, ah, bx, by, bw, bh):
    """Axis-Aligned Bounding Box collision check."""
    return (ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by)

# -------------------------------
# Minimal 5x7 Font
# -------------------------------
FONT_5X7 = {
    ' ': ["000","000","000","000","000"],
    ':': ["000","010","000","010","000"],
    '=': ["000","111","000","111","000"],
    '.': ["000","000","000","000","010"],
    '-': ["000","000","111","000","000"],
    '/': ["001","001","010","100","100"],
    '<': ["001","010","100","010","001"],
    '>': ["100","010","001","010","100"],
    '[': ["110","100","100","100","110"],
    ']': ["011","001","001","001","011"],
    '0': ["111","101","101","101","111"],
    '1': ["010","110","010","010","111"],
    '2': ["111","001","111","100","111"],
    '3': ["111","001","111","001","111"],
    '4': ["101","101","111","001","001"],
    '5': ["111","100","111","001","111"],
    '6': ["111","100","111","101","111"],
    '7': ["111","001","001","010","010"],
    '8': ["111","101","111","101","111"],
    '9': ["111","101","111","001","111"],
    'A': ["010","101","111","101","101"],
    'B': ["110","101","110","101","110"],
    'C': ["011","100","100","100","011"],
    'D': ["110","101","101","101","110"],
    'E': ["111","100","110","100","111"],
    'F': ["111","100","110","100","100"],
    'G': ["011","100","101","101","011"],
    'H': ["101","101","111","101","101"],
    'I': ["111","010","010","010","111"],
    'K': ["101","101","110","101","101"],
    'L': ["100","100","100","100","111"],
    'M': ["101","111","101","101","101"],
    'N': ["101","111","111","101","101"],
    'O': ["010","101","101","101","010"],
    'P': ["110","101","110","100","100"],
    'R': ["110","101","110","101","101"],
    'S': ["011","100","010","001","110"],
    'T': ["111","010","010","010","010"],
    'U': ["101","101","101","101","111"],
    'V': ["101","101","101","010","010"],
    'W': ["101","101","101","111","101"],
    'X': ["101","101","010","101","101"],
    'Y': ["101","101","010","010","010"],
    'Z': ["111","001","010","100","111"],
}

FONT_SPANS_2X = {ch: compile_spans(rows, 2) for ch, rows in FONT_5X7.items()}

# -------------------------------
# Display Driver (128x128 Double Buffer)
# -------------------------------
class Display128:
    def __init__(self):
        # 128x128 RGB565 FrameBuffer (32 KB offscreen)
        self.buf = bytearray(SCREEN_W * SCREEN_H * 2)
        self.canvas = framebuf.FrameBuffer(self.buf, SCREEN_W, SCREEN_H, framebuf.RGB565)
        self.canvas.fill(color_to_int(COL_BLACK))

    def fill(self, color):
        self.canvas.fill(color_to_int(color))

    def fillRect(self, x, y, w, h, color):
        if w <= 0 or h <= 0:
            return
        self.canvas.fill_rect(int(x), int(y), int(w), int(h), color_to_int(color))

    def drawText(self, text, x, y, color, scale=2):
        cx = int(x)
        cy = int(y)
        col_val = color_to_int(color)
        fill_rect = self.canvas.fill_rect
        for ch in str(text).upper():
            spans = FONT_SPANS_2X.get(ch)
            if spans:
                for dy, dx, sw in spans:
                    fill_rect(cx + dx, cy + dy, sw, 2, col_val)
            cx += 8

    def present(self):
        try:
            back = engine_draw.back_fb()
            if back is not None:
                back.blit(self.canvas, 0, 0)
        except:
            pass
        try:
            front = engine_draw.front_fb()
            if front is not None:
                front.blit(self.canvas, 0, 0)
        except:
            pass

    def update(self):
        self.present()

display = Display128()

# -------------------------------
# Gameplay Physics & Tuning
# -------------------------------
GROUND_Y = 108
GRAVITY = 0.85
JUMP_VELOCITY = -10.5

SPEED_START = 2.8
SPEED_MAX = 6.5
ACCELERATION = 0.0018

MIN_GAP = 44
GAP_COEFF = 0.65
SPAWN_PROB = 0.04
ACHIEVEMENT_EVERY = 50

# -------------------------------
# Audio Helper Stub
# -------------------------------
def beep(freq=520, ms=50):
    pass

# -------------------------------
# Screen States
# -------------------------------
STATE_LOADING = 0
STATE_TITLE = 1
STATE_CHAR_SELECT = 2
STATE_PLAYING = 3
STATE_GAMEOVER = 4

