# common.py
# Shared hardware constants, display utilities, font, and drawing helpers.
# All modules (player, obstacles, ui, themes, levels, PixelJackets) import from here.

import sys
# Ensure both local and Thumby Color device paths are in sys.path
_BASE_DIRS = []
try:
    if "/" in __file__:
        _here = __file__.rsplit("/", 1)[0]
        if _here:
            _BASE_DIRS.append(_here)
except:
    pass
for _d in ("/Games/PixelJackets", "/Games/Pixel Jackets", "."):
    if _d not in _BASE_DIRS:
        _BASE_DIRS.append(_d)
for p in _BASE_DIRS:
    if p not in sys.path:
        sys.path.append(p)

import gc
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
SAVE_FILES = [d + "/PixelJacketsSave.json" for d in _BASE_DIRS if d != "."] + [
    "PixelJacketsSave.json",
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
_SPRITE_COLOR_MAP = {}
_SPRITE_SCALE_MAP = {}
_COLOR_MAP_CACHE = {}

def register_multicolor_sprite(rows, color_map, scale=None):
    """Register a per-character color map (and optional custom scale) for a sprite."""
    if not rows or not color_map:
        return rows
    rid = id(rows)
    cid = id(color_map)
    int_map = _COLOR_MAP_CACHE.get(cid)
    if int_map is None:
        int_map = {ch: color_to_int(col) for ch, col in color_map.items()}
        _COLOR_MAP_CACHE[cid] = int_map
    _SPRITE_COLOR_MAP[rid] = int_map
    if scale is not None:
        _SPRITE_SCALE_MAP[rid] = float(scale)
    return rows

def compile_spans(rows, scale=None):
    """Pre-calculate horizontal pixel spans for fast fill_rect blitting."""
    spans = []
    h = len(rows)
    w = len(rows[0]) if h > 0 else 0
    rid = id(rows)
    cmap = _SPRITE_COLOR_MAP.get(rid)
    if rid in _SPRITE_SCALE_MAP:
        scale = _SPRITE_SCALE_MAP[rid]
    elif scale is None:
        scale = SPRITE_SCALE

    for ry in range(h):
        row = rows[ry]
        y0 = int(ry * scale + 0.5)
        y1 = int((ry + 1) * scale + 0.5)
        sh = max(1, y1 - y0)
        rx = 0
        if cmap is not None:
            while rx < w:
                ch = row[rx]
                if ch != '0' and ch in cmap:
                    start_rx = rx
                    col_val = cmap[ch]
                    while rx < w and row[rx] == ch:
                        rx += 1
                    x0 = int(start_rx * scale + 0.5)
                    x1 = int(rx * scale + 0.5)
                    spans.append((y0, x0, max(1, x1 - x0), sh, col_val))
                else:
                    rx += 1
        else:
            while rx < w:
                if row[rx] == '1':
                    start_rx = rx
                    while rx < w and row[rx] == '1':
                        rx += 1
                    x0 = int(start_rx * scale + 0.5)
                    x1 = int(rx * scale + 0.5)
                    spans.append((y0, x0, max(1, x1 - x0), sh, None))
                else:
                    rx += 1
    return spans

def draw_rows(d, x, y, rows, color=None, scale=None):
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
    default_col = color_to_int(color)
    fill_rect = d.canvas.fill_rect
    if getattr(d, "mirror", False):
        for dy, dx, sw, sh, span_col in spans:
            fill_rect(SCREEN_W - ix - dx - sw, iy + dy, sw, sh, default_col if span_col is None else span_col)
    else:
        for dy, dx, sw, sh, span_col in spans:
            fill_rect(ix + dx, iy + dy, sw, sh, default_col if span_col is None else span_col)

def rows_size(rows, scale=None):
    if not rows:
        return (0, 0)
    rid = id(rows)
    if rid in _SPRITE_SCALE_MAP:
        scale = _SPRITE_SCALE_MAP[rid]
    elif scale is None:
        scale = SPRITE_SCALE
    return (int(len(rows[0]) * scale + 0.5), int(len(rows) * scale + 0.5))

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
    'J': ["011","001","001","101","010"],
    'K': ["101","101","110","101","101"],
    'L': ["100","100","100","100","111"],
    'M': ["101","111","101","101","101"],
    'N': ["101","111","111","101","101"],
    'O': ["010","101","101","101","010"],
    'P': ["110","101","110","100","100"],
    'Q': ["010","101","101","101","011"],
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
        self.mirror = False
        self._bg_cache_path = None
        self._bg_cache_valid = False
        # Pre-allocate the 32 KB background cache buffer at startup while RAM is unfragmented
        try:
            self._bg_cache_buf = bytearray(SCREEN_W * SCREEN_H * 2)
            self._bg_cache_fb = framebuf.FrameBuffer(
                self._bg_cache_buf, SCREEN_W, SCREEN_H, framebuf.RGB565
            )
        except MemoryError:
            self._bg_cache_buf = None
            self._bg_cache_fb = None

    def fill(self, color):
        self.canvas.fill(color_to_int(color))

    def _load_rle_bg(self, rel_path):
        gc.collect()
        if self._bg_cache_buf is None:
            try:
                self._bg_cache_buf = bytearray(SCREEN_W * SCREEN_H * 2)
                self._bg_cache_fb = framebuf.FrameBuffer(
                    self._bg_cache_buf, SCREEN_W, SCREEN_H, framebuf.RGB565
                )
            except MemoryError:
                return False

        for prefix in [d + "/" for d in _BASE_DIRS if d != "."] + [""]:
            try:
                with open(prefix + rel_path, "rb") as f:
                    data = f.read()
                if len(data) < 6 or data[0:4] != b"GBG1":
                    continue
                num_colors = data[4]
                pal_ints = []
                idx = 5
                for _ in range(num_colors):
                    r = data[idx] / 255.0
                    g = data[idx + 1] / 255.0
                    b = data[idx + 2] / 255.0
                    pal_ints.append(color_to_int(make_color(r, g, b)))
                    idx += 3

                fill_rect = self._bg_cache_fb.fill_rect
                dlen = len(data)
                for y in range(SCREEN_H):
                    x = 0
                    while x < SCREEN_W and idx + 1 < dlen:
                        run_len = data[idx]
                        c_idx = data[idx + 1]
                        idx += 2
                        fill_rect(x, y, run_len, 1, pal_ints[c_idx])
                        x += run_len

                del data
                gc.collect()
                return True
            except:
                pass
        return False

    def draw_background(self, theme, is_night=False):
        """Draw a theme's 128x128 static background if defined, else fill with palette bg."""
        bg_files = theme.get("bg_files") if isinstance(theme, dict) else None
        bg_rel = bg_files.get("night" if is_night else "day") if bg_files else None
        if bg_rel:
            if self._bg_cache_path != bg_rel:
                self._bg_cache_path = bg_rel
                self._bg_cache_valid = self._load_rle_bg(bg_rel)
            if self._bg_cache_valid and self._bg_cache_fb is not None:
                self.canvas.blit(self._bg_cache_fb, 0, 0)
                return

        pal = theme["palette"]["night" if is_night else "day"]
        self.fill(pal["bg"])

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
                for dy, dx, sw, sh, _ in spans:
                    fill_rect(cx + dx, cy + dy, sw, sh, col_val)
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

MIN_GAP = 75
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
