# RexyRunner.py
# Rexy Runner for TinyCircuits Thumby Color (128x128)
# Save to: /Games/RexyRunner/RexyRunner.py
# Run: execfile('/Games/RexyRunner/RexyRunner.py')

# Thumby Color engine imports (replaces monochrome thumby library)
import engine_main
import engine
import engine_io
import engine_draw
import random
import framebuf

# Try to import ujson (MicroPython), fall back to json if needed
try:
    import ujson as jsonmod
except ImportError:
    import json as jsonmod

# -------------------------------
# Persistent High Score Storage
# -------------------------------
# Check both device Games path and local directory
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
            # Fail silently if writing is not possible
            pass

# -------------------------------
# Display / Timing (128x128 Color)
# -------------------------------
SCREEN_W = 128
SCREEN_H = 128
SPRITE_SCALE = 2  # 2x scale for 128x128 screen

engine.fps_limit(30)  # 30 FPS target

# Helper to pack normalized RGB (0.0-1.0) into RGB565 / Color object
def make_color(r, g, b):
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

# Color Palette Definitions
COL_WHITE = getattr(engine_draw, "white", make_color(1.0, 1.0, 1.0))
COL_BLACK = getattr(engine_draw, "black", make_color(0.0, 0.0, 0.0))

# Day Colors
COL_DAY_BG     = make_color(0.82, 0.92, 1.00)
COL_DAY_TEXT   = make_color(0.08, 0.12, 0.24)
COL_DAY_DINO   = make_color(0.12, 0.52, 0.20)
COL_DAY_CACTUS = make_color(0.05, 0.38, 0.15)
COL_DAY_PTERO  = make_color(0.75, 0.20, 0.15)
COL_DAY_CLOUD  = COL_WHITE
COL_DAY_GROUND = make_color(0.72, 0.55, 0.20)

# Night Colors
COL_NIGHT_BG     = make_color(0.05, 0.07, 0.16)
COL_NIGHT_TEXT   = COL_WHITE
COL_NIGHT_DINO   = make_color(0.95, 0.78, 0.20)
COL_NIGHT_CACTUS = make_color(0.25, 0.80, 0.55)
COL_NIGHT_PTERO  = make_color(1.00, 0.42, 0.35)
COL_NIGHT_CLOUD  = make_color(0.30, 0.40, 0.65)
COL_NIGHT_GROUND = make_color(0.50, 0.42, 0.22)

# Active Theme Colors
FG_COLOR     = COL_DAY_TEXT
BG_COLOR     = COL_DAY_BG
DINO_COLOR   = COL_DAY_DINO
CACTUS_COLOR = COL_DAY_CACTUS
PTERO_COLOR  = COL_DAY_PTERO
CLOUD_COLOR  = COL_DAY_CLOUD
GROUND_COLOR = COL_DAY_GROUND

def set_theme(night):
    global FG_COLOR, BG_COLOR, DINO_COLOR, CACTUS_COLOR, PTERO_COLOR, CLOUD_COLOR, GROUND_COLOR
    if night:
        FG_COLOR     = COL_NIGHT_TEXT
        BG_COLOR     = COL_NIGHT_BG
        DINO_COLOR   = COL_NIGHT_DINO
        CACTUS_COLOR = COL_NIGHT_CACTUS
        PTERO_COLOR  = COL_NIGHT_PTERO
        CLOUD_COLOR  = COL_NIGHT_CLOUD
        GROUND_COLOR = COL_NIGHT_GROUND
    else:
        FG_COLOR     = COL_DAY_TEXT
        BG_COLOR     = COL_DAY_BG
        DINO_COLOR   = COL_DAY_DINO
        CACTUS_COLOR = COL_DAY_CACTUS
        PTERO_COLOR  = COL_DAY_PTERO
        CLOUD_COLOR  = COL_DAY_CLOUD
        GROUND_COLOR = COL_DAY_GROUND
    try:
        engine_draw.set_background_color(BG_COLOR)
    except:
        pass

# -------------------------------
# Input Helpers (engine_io)
# -------------------------------
# Check if button is currently held down
def btn_pressed(btn):
    val = getattr(btn, "is_pressed", False)
    return val() if callable(val) else bool(val)

# Check if button was just pressed this frame
def btn_just_pressed(btn):
    val = getattr(btn, "is_just_pressed", False)
    return val() if callable(val) else bool(val)

# -------------------------------
# Pre-Compiled Span Helper & Font
# -------------------------------
# Pre-calculate horizontal pixel spans for fast fill_rect blitting
def compile_spans(rows, scale=SPRITE_SCALE):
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

# Minimal 5x7 bitmap font for rendering text without external assets
FONT_5X7 = {
    ' ': ["000","000","000","000","000"],
    ':': ["000","010","000","010","000"],
    '=': ["000","111","000","111","000"],
    '.': ["000","000","000","000","010"],
    '-': ["000","000","111","000","000"],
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
    'X': ["101","101","010","101","101"],
    'Y': ["101","101","010","010","010"],
}

# Pre-compiled font glyphs scaled 2x
FONT_SPANS_2X = {ch: compile_spans(rows, 2) for ch, rows in FONT_5X7.items()}

# -------------------------------
# Display Driver (128x128 Double Buffer)
# -------------------------------
class Display128:
    def __init__(self):
        # Allocate an offscreen 128x128 RGB565 FrameBuffer (32 KB) so all drawing
        # happens offscreen before being blitted in a single C operation.
        self.buf = bytearray(SCREEN_W * SCREEN_H * 2)
        self.canvas = framebuf.FrameBuffer(self.buf, SCREEN_W, SCREEN_H, framebuf.RGB565)
        self.canvas.fill(color_to_int(BG_COLOR))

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

    # Blit canvas to hardware display buffers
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
# Screen States
# -------------------------------
STATE_LOADING = 0
STATE_TITLE = 1
STATE_PLAYING = 2
STATE_GAMEOVER_MENU = 3

# -------------------------------
# Gameplay Tuning (Scaled for 128x128 @ 30 FPS)
# -------------------------------
GROUND_Y = 108
GRAVITY = 0.85
JUMP_VELOCITY = -10.5

# Game scroll speed: auto-accel with distance
SPEED_START = 2.8
SPEED_MAX = 6.5
ACCELERATION = 0.0018

MIN_GAP = 44
GAP_COEFF = 0.65
SPAWN_PROB = 0.04

ACHIEVEMENT_EVERY = 50

# -------------------------------
# Safe beep (audio stub for Thumby Color)
# -------------------------------
def beep(freq=520, ms=50):
    pass

# -------------------------------
# Draw helpers
# -------------------------------
_SPAN_CACHE = {}

def draw_rows(d, x, y, rows, color=None, scale=SPRITE_SCALE):
    if not rows:
        return
    if color is None:
        color = FG_COLOR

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
    return (ax < bx + bw and ax + aw > bx and ay < by + bh and ay + ah > by)

# -------------------------------
# Sprites - Dino (updated)
# -------------------------------
DINO_STAND = [
    "00000000000111111110",
    "00000000001100111111",
    "00000000001100111111",
    "00000000001111111111",
    "00000000001111111110",
    "00000000111111111000",
    "00000001111111110000",
    "00000011111111110000",
    "00000111111111111000",
    "11001111111110000000",
    "01111111111110000000",
    "00011111111110000000",
    "00000111001110000000",
    "00000110001110000000",
    "00000110000110000000",
    "00000111000111000000",
]

DINO_RUN_1 = [
    "00000000000111111110",
    "00000000001100111111",
    "00000000001100111111",
    "00000000001111111111",
    "00000000001111111110",
    "00000000111111111000",
    "00000001111111110000",
    "00000011111111110000",
    "00000111111111111000",
    "11001111111110000000",
    "01111111111110000000",
    "00011111111110000000",
    "00000111001110000000",
    "00000111001110000000",
    "00000000000110000000",
    "00000000000111000000",
]

DINO_RUN_2 = [
    "00000000000000000000",
    "00000000000111111110",
    "00000000001100111111",
    "00000000001100111111",
    "00000000001111111111",
    "00000000001111111110",
    "00000000111111111000",
    "00000011111111110000",
    "00000111111111111000",
    "11001111111110000000",
    "01111111111110000000",
    "00011111111110000000",
    "00000111001110000000",
    "00000110000111000000",
    "00000110000000000000",
    "00000111000000000000",
]

# Crash sprite widened to 17x16 to match run width
DINO_CRASH = [
    "01111111000000010",
    "01111110001111110",
    "01111110100111100",
    "01111111111111100",
    "01111111111111100",
    "01011110111111010",
    "00011100111000010",
    "00100011111111110",
    "00110111111011110",
    "00111111111001110",
    "01111111111011110",
    "01011111111111110",
    "01111111100111110",
    "01110110100111110",
    "01110111101111110",
    "01110101110111110",
]

# Wider, shorter duck sprites (24x10)
DINO_DUCK_1 = [
    "000000000000000000000000",
    "000000000000000000000000",
    "000000000000000000000000",
    "111100111111110111111110",
    "111111111111111111111111",
    "011111111111111111111111",
    "000111111111111111111111",
    "000001111111111011111100",
    "000011111100111100000000",
    "000000011100000000000000",
]

DINO_DUCK_2 = [
    "000000000000000000000000",
    "000000000000000000000000",
    "111101111111110111111110",
    "111111111111111111111110",
    "111111111111111111111110",
    "011111111111111111111110",
    "000111111111111111111110",
    "000011111111111000000000",
    "000011100001111000000000",
    "000011100000000000000000",
]

# -------------------------------
# Sprites - Cacti (updated small variants)
# -------------------------------
CACTUS_SMALL_1 = [
    "00100",
    "00100",
    "10100",
    "10101",
    "11111",
    "01110",
    "01110",
    "00110",
    "00110",
    "00110",
]

CACTUS_SMALL_2 = [
    "0010000100",
    "0010000100",
    "1010000101",
    "1010100101",
    "1011010101",
    "1111011101",
    "1111001111",
    "0011000110",
    "0011000110",
    "0011000110",
]

CACTUS_SMALL_3 = [
    "001000010000100",
    "001000010000100",
    "101010011000101",
    "101101011010101",
    "101101011010101",
    "011101111010101",
    "011111111101111",
    "001100011000110",
    "001100011000110",
    "001100011000110",
]

CACTUS_LARGE_1 = [
    "001100",
    "001100",
    "001100",
    "001100",
    "101101",
    "101101",
    "011110",
    "011111",
    "011110",
    "001100",
    "001100",
    "001100",
]

CACTUS_LARGE_2 = [
    "000110001100",
    "000110001100",
    "000110001100",
    "000110001100",
    "100110101101",
    "110111111101",
    "011110011111",
    "101110111110",
    "111111011100",
    "000110001100",
    "000110001100",
    "000110001100",
]

CACTUS_LARGE_3 = [
    "000010000010000",
    "000011000010000",
    "000011000110000",
    "000011000110000",
    "100011010110001",
    "010011010111001",
    "011011110111011",
    "011111111111111",
    "001111111111110",
    "000011000110000",
    "000011000110000",
    "000011000110000",
]

# Extra ultra-thin cacti
CACTUS_THIN_1 = [
    "010",
    "010",
    "010",
    "111",
    "010",
    "010",
    "010",
    "110",
]

CACTUS_THIN_2 = [
    "101",
    "101",
    "101",
    "111",
    "010",
    "010",
    "010",
    "111",
]

# -------------------------------
# Sprites - Clouds
# -------------------------------
CLOUD = [
    "00000000011111000000",
    "00000001100001000000",
    "00000001000001011000",
    "00011110000000000110",
    "00100000000000000011",
    "10001111111111111111",
]

CLOUD_SMALL = [
    "00000111110000",
    "00011000001100",
    "00100000000010",
    "01000000000001",
    "11111111111111",
]

# -------------------------------
# Sprites - Ground tiles
# -------------------------------
GROUND_TILE_1 = [
    "000000000010000000000",
    "000001000000001000000",
    "000000000000000010000",
    "111111111111111111111",
]

GROUND_TILE_2 = [
    "000000100000000100000",
    "000000000010000000000",
    "000010000000000000000",
    "111111111111111111111",
]

GROUND_TILE_3 = [
    "000000000000000000000",
    "000000000000001000000",
    "000000000000001000000",
    "111111111111111111111",
]

GROUND_TILES = [GROUND_TILE_1, GROUND_TILE_2, GROUND_TILE_3]
GTW, GTH = rows_size(GROUND_TILES[0])

# -------------------------------
# Sprites - Pterodactyl
# -------------------------------
PTERO_1 = [
    "0000000000000000",
    "0000100000000000",
    "0011101111111100",
    "1111111111111111",
    "0000011111111100",
    "0000001110001100",
    "0000000110000000",
    "0000000000000000",
]

PTERO_2 = [
    "0000000000000000",
    "0000000011000000",
    "0000000111100000",
    "0000101111110000",
    "0011101111111100",
    "1111111111111111",
    "0000000001111100",
    "0000000000110000",
]

# Pre-compile spans at startup to avoid runtime compilation overhead
for _sprite in (
    DINO_STAND, DINO_RUN_1, DINO_RUN_2, DINO_CRASH, DINO_DUCK_1, DINO_DUCK_2,
    CACTUS_SMALL_1, CACTUS_SMALL_2, CACTUS_SMALL_3,
    CACTUS_LARGE_1, CACTUS_LARGE_2, CACTUS_LARGE_3,
    CACTUS_THIN_1, CACTUS_THIN_2, CLOUD, CLOUD_SMALL,
    GROUND_TILE_1, GROUND_TILE_2, GROUND_TILE_3, PTERO_1, PTERO_2
):
    _SPAN_CACHE[id(_sprite)] = compile_spans(_sprite, SPRITE_SCALE)

# -------------------------------
# Player Class
# -------------------------------
class Trex:
    START_X = 12

    def __init__(self):
        self.x = Trex.START_X
        self.y = GROUND_Y - rows_size(DINO_STAND)[1]
        self.vy = 0.0
        self.jumping = False
        self.ducking = False
        self.crashed = False
        self.tick = 0

        self.run_frames = [DINO_RUN_1, DINO_RUN_2]
        self.duck_frames = [DINO_DUCK_1, DINO_DUCK_2]
        self.jump_rows = DINO_STAND
        self.crash_rows = DINO_CRASH

    def current_rows(self):
        if self.crashed:
            return self.crash_rows

        # Shared frame index so run and duck animate at the same rate
        idx = (self.tick // 5) % len(self.run_frames)

        if self.jumping:
            # Allow duck animation while jumping if duck is held
            if self.ducking:
                return self.duck_frames[idx]
            return self.jump_rows

        # On the ground: duck vs run
        if self.ducking:
            return self.duck_frames[idx]
        return self.run_frames[idx]

    def current_size(self):
        return rows_size(self.current_rows())

    def ground_top_y(self, h):
        return GROUND_Y - h

    def start_jump(self):
        if not self.jumping and not self.crashed:
            self.jumping = True
            self.vy = JUMP_VELOCITY
            beep(650, 40)

    def end_jump_early(self):
        if self.jumping and self.vy < -3.8:
            self.vy = -3.8

    def speed_drop(self):
        if self.jumping:
            self.vy = max(self.vy, 4.8)
            beep(400, 40)

    def set_duck(self, pressed):
        self.ducking = pressed and not self.crashed

    def update(self, run_speed):
        if self.crashed:
            return
        _, h = self.current_size()
        if self.jumping:
            self.y += self.vy
            self.vy += GRAVITY
            gy = self.ground_top_y(h)
            if self.y >= gy:
                self.y = gy
                self.vy = 0.0
                self.jumping = False
        else:
            self.y = self.ground_top_y(h)
            # Animation tick: speeds up as run_speed grows
            extra = max(0.0, run_speed - SPEED_START)
            anim_step = 2 + int(extra * 1.2)
            self.tick = (self.tick + anim_step) & 0xFF

    def draw(self, d):
        draw_rows(d, int(self.x), int(self.y), self.current_rows(), DINO_COLOR)

    def bbox(self):
        w, h = self.current_size()
        return (int(self.x), int(self.y), w, h)

    def reset(self):
        self.vy = 0.0
        self.jumping = False
        self.ducking = False
        self.crashed = False
        self.tick = 0
        self.y = self.ground_top_y(rows_size(DINO_STAND)[1])

# -------------------------------
# Obstacles, Clouds, Ground, Fliers
# -------------------------------
class Obstacle:
    def __init__(self, small=True, multi=1, thin=False):
        if thin:
            self.rows = CACTUS_THIN_1 if random.random() < 0.5 else CACTUS_THIN_2
        else:
            self.rows = (
                CACTUS_SMALL_1 if small and multi == 1 else
                CACTUS_SMALL_2 if small and multi == 2 else
                CACTUS_SMALL_3 if small and multi == 3 else
                CACTUS_LARGE_1 if (not small and multi == 1) else
                CACTUS_LARGE_2 if (not small and multi == 2) else
                CACTUS_LARGE_3
            )
        self.w, self.h = rows_size(self.rows)
        self.x = SCREEN_W
        self.y = GROUND_Y - self.h
        self.remove = False

    def update(self, speed):
        self.x -= speed
        if self.x + self.w < 0:
            self.remove = True

    def draw(self, d):
        draw_rows(d, int(self.x), int(self.y), self.rows, CACTUS_COLOR)

    def bbox(self):
        return (int(self.x), int(self.y), self.w, self.h)

class Cloud:
    def __init__(self):
        self.rows = CLOUD_SMALL if random.random() < 0.45 else CLOUD
        self.w, self.h = rows_size(self.rows)
        self.x = SCREEN_W
        self.y = random.randint(20, 54)
        self.remove = False

    def update(self, speed):
        self.x -= max(0.5, speed * 0.35)
        if self.x + self.w < 0:
            self.remove = True

    def draw(self, d):
        draw_rows(d, int(self.x), int(self.y), self.rows, CLOUD_COLOR)

class Pterodactyl:
    def __init__(self, y_level):
        self.frames = [PTERO_1, PTERO_2]
        self.tick = 0
        self.rows = self.frames[0]
        self.w, self.h = rows_size(self.rows)
        self.x = SCREEN_W
        self.y = y_level
        self.remove = False

    def update(self, speed):
        self.x -= speed * 1.05
        self.tick = (self.tick + 1) & 0x07
        self.rows = self.frames[(self.tick // 4) % 2]
        if self.x + self.w < 0:
            self.remove = True

    def draw(self, d):
        draw_rows(d, int(self.x), int(self.y), self.rows, PTERO_COLOR)

    def bbox(self):
        return (int(self.x), int(self.y), self.w, self.h)

def draw_ground(d, scroll):
    start_x = -(int(scroll) % GTW)
    y = GROUND_Y - GTH + SPRITE_SCALE
    x = start_x
    tile_index = int(scroll // GTW)
    num_tiles = len(GROUND_TILES)

    while x < SCREEN_W:
        rows = GROUND_TILES[tile_index % num_tiles]
        draw_rows(d, x, y, rows, GROUND_COLOR)
        x += GTW
        tile_index += 1

# -------------------------------
# Game Class
# -------------------------------
class Game:
    def __init__(self, hiscore=0):
        self.trex = Trex()
        self.obstacles = []
        self.clouds = []
        self.fliers = []
        self.speed = SPEED_START
        self.distance = 0.0
        self.score = 0
        self.hiscore = hiscore

        self.started = False
        self.crashed = False
        self.achievement_next = ACHIEVEMENT_EVERY
        self.ground_scroll = 0.0
        self.night = False
        self.next_theme = 100   # color swap every 100
        set_theme(self.night)

    def reset(self):
        # Preserve hiscore
        self.__init__(self.hiscore)

    def maybe_spawn_cloud(self):
        if len(self.clouds) < 4 and random.random() < 0.025:
            self.clouds.append(Cloud())

    def maybe_spawn_ptero(self):
        if self.score < 80 or self.speed < 3.4:
            return
        if len(self.fliers) >= 1:
            return
        if random.random() < 0.015:
            low_y = GROUND_Y - 32
            high_y = GROUND_Y - 48
            y_level = random.choice([low_y, high_y])
            self.fliers.append(Pterodactyl(y_level))

    def compute_gap(self):
        base = max(MIN_GAP, int((MIN_GAP + 24) * GAP_COEFF + self.speed * 14))
        jitter = random.randint(-10, 18)
        return max(28, base + jitter)

    def update(self):
        if not self.started or self.crashed:
            return

        # Auto speed-up with distance (not player controlled)
        if self.speed < SPEED_MAX:
            self.speed += ACCELERATION

        # Distance & score
        self.distance += self.speed
        new_score = int(self.distance * 0.05)
        if new_score > self.score:
            self.score = new_score
            if self.score >= self.achievement_next:
                self.achievement_next += ACHIEVEMENT_EVERY
                beep(900, 30)

            # Day/night theme swap every 100 points
            if self.score >= self.next_theme:
                self.night = not self.night
                self.next_theme += 100
                set_theme(self.night)

        # Scroll ground
        self.ground_scroll += self.speed

        # Obstacles
        for ob in self.obstacles:
            ob.update(self.speed)
        self.obstacles = [o for o in self.obstacles if not o.remove]

        need = (len(self.obstacles) == 0) or \
               (self.obstacles[-1].x + self.obstacles[-1].w + self.compute_gap() < SCREEN_W)
        if need and random.random() < SPAWN_PROB:
            r = random.random()
            if r < 0.15:
                self.obstacles.append(Obstacle(small=True, multi=1, thin=True))
            elif r < 0.6:
                self.obstacles.append(Obstacle(small=True, multi=random.randint(1, 3)))
            else:
                self.obstacles.append(Obstacle(small=False, multi=random.randint(1, 3)))

        # Clouds
        for cl in self.clouds:
            cl.update(self.speed)
        self.clouds = [c for c in self.clouds if not c.remove]
        self.maybe_spawn_cloud()

        # Pterodactyls
        for f in self.fliers:
            f.update(self.speed)
        self.fliers = [f for f in self.fliers if not f.remove]
        self.maybe_spawn_ptero()

        # Player (pass current speed so animation scales with it)
        self.trex.update(self.speed)

        # Ground obstacle collision (inset for tighter hitbox)
        if self.obstacles:
            o = self.obstacles[0]
            ax, ay, aw, ah = self.trex.bbox()
            bx, by, bw, bh = o.bbox()
            if aabb(ax + 4, ay + 4, aw - 8, ah - 8, bx + 2, by + 2, bw - 4, bh - 4):
                self.crash()

        # Pterodactyl collision
        ax, ay, aw, ah = self.trex.bbox()
        for f in self.fliers:
            bx, by, bw, bh = f.bbox()
            if aabb(ax + 4, ay + 4, aw - 8, ah - 8, bx + 2, by + 2, bw - 4, bh - 4):
                self.crash()
                break

    def crash(self):
        self.crashed = True
        self.trex.crashed = True
        beep(220, 120)
        if self.score > self.hiscore:
            self.hiscore = self.score
            save_hiscore(self.hiscore)

    def draw(self, d):
        d.fill(BG_COLOR)
        for cl in self.clouds:
            cl.draw(d)
        draw_ground(d, self.ground_scroll)
        for ob in self.obstacles:
            ob.draw(d)
        for f in self.fliers:
            f.draw(d)
        self.trex.draw(d)

        s = str(self.score)
        hs = "HI:" + str(self.hiscore)
        d.drawText(hs, 4, 4, FG_COLOR, scale=2)
        d.drawText(s, SCREEN_W - (len(s) * 8) - 4, 4, FG_COLOR, scale=2)

        d.update()

# -------------------------------
# Screen Draw Functions (128x128)
# -------------------------------
def draw_loading_screen(d, ticks):
    d.fill(BG_COLOR)
    scroll = ticks * 0.8
    draw_ground(d, scroll)

    frame = DINO_RUN_1 if ((ticks // 5) % 2) == 0 else DINO_RUN_2
    dw, dh = rows_size(frame)
    draw_rows(d, 12, GROUND_Y - dh, frame, DINO_COLOR)

    text = "LOADING" + ("." * ((ticks // 8) % 4))
    text_x = max(4, (SCREEN_W - (len(text) * 8)) // 2)
    d.drawText(text, text_x, 24, FG_COLOR, scale=2)  # near top, away from dino
    d.update()

def draw_title_screen(d, hiscore, ticks):
    d.fill(BG_COLOR)

    # Small moving cloud in mid-sky
    cw, ch = rows_size(CLOUD_SMALL)
    cloud_x = -cw + int((ticks * 0.8) % (SCREEN_W + cw))
    draw_rows(d, cloud_x, 38, CLOUD_SMALL, CLOUD_COLOR)

    # Scrolling ground preview
    draw_ground(d, ticks * 1.2)

    # Running dino near bottom-left, title animation (every 5 ticks)
    frame = DINO_RUN_1 if ((ticks // 5) % 2) == 0 else DINO_RUN_2
    dw, dh = rows_size(frame)
    draw_rows(d, 10, GROUND_Y - dh, frame, DINO_COLOR)

    # Title at top-center
    title = "REXY RUNNER"
    d.drawText(title, max(2, (SCREEN_W - (len(title) * 8)) // 2), 6, FG_COLOR, scale=2)

    # High score on next line, right-aligned
    hs_text = "HI:" + str(hiscore)
    d.drawText(hs_text, max(2, SCREEN_W - (len(hs_text) * 8) - 4), 22, FG_COLOR, scale=2)

    # Blinking A=START at bottom-right (menu remains A-only)
    if (ticks // 15) % 2 == 0:
        prompt = "A=START"
        d.drawText(prompt, SCREEN_W - (len(prompt) * 8) - 4, SCREEN_H - 14, FG_COLOR, scale=2)

    d.update()

def draw_gameover_menu(d, score, hiscore, ticks):
    d.fill(BG_COLOR)

    # Centered "GAME OVER"
    title = "GAME OVER"
    d.drawText(title, (SCREEN_W - (len(title) * 8)) // 2, 18, PTERO_COLOR, scale=2)

    # Centered score + hi-score lines
    score_text = "SCORE:" + str(score)
    d.drawText(score_text, max(4, (SCREEN_W - (len(score_text) * 8)) // 2), 42, FG_COLOR, scale=2)

    hi_text = "HI:" + str(hiscore)
    d.drawText(hi_text, max(4, (SCREEN_W - (len(hi_text) * 8)) // 2), 58, FG_COLOR, scale=2)

    # Blinking A=RESTART (flashes)
    if (ticks // 10) % 2 == 0:
        d.drawText("A=RESTART", 28, 86, DINO_COLOR, scale=2)

    # Static B=TITLE
    d.drawText("B=TITLE", 36, 104, FG_COLOR, scale=2)
    d.update()

# -------------------------------
# Main Loop (State Machine)
# -------------------------------
initial_hiscore = load_hiscore()
game = Game(initial_hiscore)
prevJump = False  # tracks A or B for variable jump

screen_state = STATE_LOADING
loading_ticks = 0
title_ticks = 0
gameover_ticks = 0

while True:
    # Frame synchronization (blocks until next frame period)
    if not engine.tick():
        continue

    # Immediately present the completed offscreen canvas after engine.tick()
    display.present()

    if screen_state == STATE_LOADING:
        loading_ticks += 1
        if btn_just_pressed(engine_io.A) or loading_ticks > 35:
            screen_state = STATE_TITLE
            title_ticks = 0
        draw_loading_screen(display, loading_ticks)

    elif screen_state == STATE_TITLE:
        game.started = False
        game.crashed = False
        title_ticks += 1

        # Menu: still A=Start only
        if btn_just_pressed(engine_io.A):
            game.reset()
            game.started = True
            screen_state = STATE_PLAYING
            prevJump = False
        draw_title_screen(display, game.hiscore, title_ticks)

    elif screen_state == STATE_PLAYING:
        # --- Jump on A or B ---
        jump_just_pressed = btn_just_pressed(engine_io.A) or btn_just_pressed(engine_io.B)
        jump_pressed = btn_pressed(engine_io.A) or btn_pressed(engine_io.B)

        if jump_just_pressed:
            if not game.started:
                game.started = True
            game.trex.start_jump()

        # Variable jump height: release of either cuts jump short
        if prevJump and not jump_pressed:
            game.trex.end_jump_early()

        prevJump = jump_pressed

        # --- Duck on any D-pad direction ---
        duck_pressed = (
            btn_pressed(engine_io.UP) or
            btn_pressed(engine_io.DOWN) or
            btn_pressed(engine_io.LEFT) or
            btn_pressed(engine_io.RIGHT)
        )

        # Keep speed-drop on D-pad Down justPressed (affects fall, not game scroll)
        if btn_just_pressed(engine_io.DOWN):
            game.trex.speed_drop()

        game.trex.set_duck(duck_pressed)

        # Update and draw game
        game.update()
        game.draw(display)

        if game.crashed:
            screen_state = STATE_GAMEOVER_MENU
            gameover_ticks = 0  # reset game over animation timer

    elif screen_state == STATE_GAMEOVER_MENU:
        gameover_ticks += 1

        # A = restart run (menu still uses A)
        if btn_just_pressed(engine_io.A):
            game.reset()
            game.started = True
            screen_state = STATE_PLAYING
            prevJump = False
            gameover_ticks = 0

        # B = back to title screen
        if btn_just_pressed(engine_io.B):
            screen_state = STATE_TITLE
            title_ticks = 0
            gameover_ticks = 0

        draw_gameover_menu(display, game.score, game.hiscore, gameover_ticks)
