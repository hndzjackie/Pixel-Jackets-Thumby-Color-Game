# obstacles.py
# Obstacle generation, scrolling parallax math, airborne fliers, and collision checks.
# Module Owner: Bon

import random
from common import (
    SCREEN_W, GROUND_Y, SPRITE_SCALE,
    draw_rows, rows_size, aabb
)

# -------------------------------
# Ground Obstacle (Cacti / Themed Hazards)
# -------------------------------
class Obstacle:
    def __init__(self, theme, small=True, multi=1, thin=False):
        obs = theme["obstacles"]
        if thin:
            k1 = "thin_1" if "thin_1" in obs else "small_1"
            k2 = "thin_2" if "thin_2" in obs else "small_1"
            self.rows = obs[k1] if random.random() < 0.5 else obs[k2]
        else:
            if small:
                key = "small_1" if multi == 1 else ("small_2" if multi == 2 else "small_3")
            else:
                key = "large_1" if multi == 1 else ("large_2" if multi == 2 else "large_3")
            self.rows = obs.get(key, obs.get("small_1"))

        self.w, self.h = rows_size(self.rows)
        self.x = SCREEN_W
        self.y = GROUND_Y - self.h
        self.remove = False

    def update(self, speed):
        self.x -= speed
        if self.x + self.w < 0:
            self.remove = True

    def draw(self, d, color):
        draw_rows(d, int(self.x), int(self.y), self.rows, color)

    def bbox(self):
        return (int(self.x), int(self.y), self.w, self.h)

# -------------------------------
# Parallax Scenery (Clouds / Floating Themed Elements)
# -------------------------------
class Scenery:
    def __init__(self, theme):
        scenery_list = theme.get("scenery", [])
        if len(scenery_list) > 1 and random.random() < 0.45:
            self.rows = scenery_list[1]
        elif scenery_list:
            self.rows = scenery_list[0]
        else:
            self.rows = []

        self.w, self.h = rows_size(self.rows)
        self.x = SCREEN_W
        self.y = random.randint(20, 54)
        self.remove = False

    def update(self, speed):
        self.x -= max(0.5, speed * 0.35)
        if self.x + self.w < 0:
            self.remove = True

    def draw(self, d, color):
        draw_rows(d, int(self.x), int(self.y), self.rows, color)

# -------------------------------
# Airborne Hazard (Pterodactyl / Theme Flier)
# -------------------------------
class Flier:
    def __init__(self, theme, y_level):
        self.frames = theme["obstacles"].get("flier", [])
        self.tick = 0
        self.rows = self.frames[0] if self.frames else []
        self.w, self.h = rows_size(self.rows)
        self.x = SCREEN_W
        self.y = y_level
        self.remove = False

    def update(self, speed):
        self.x -= speed * 1.05
        self.tick = (self.tick + 1) & 0x07
        if len(self.frames) >= 2:
            self.rows = self.frames[(self.tick // 4) % 2]
        if self.x + self.w < 0:
            self.remove = True

    def draw(self, d, color):
        draw_rows(d, int(self.x), int(self.y), self.rows, color)

    def bbox(self):
        return (int(self.x), int(self.y), self.w, self.h)

# -------------------------------
# Scrolling Ground Renderer
# -------------------------------
def draw_ground(d, scroll, ground_tiles, color):
    """Seamlessly tiles ground textures across the screen width."""
    if not ground_tiles:
        return
    gtw, gth = rows_size(ground_tiles[0])
    start_x = -(int(scroll) % gtw)
    y = GROUND_Y - gth + SPRITE_SCALE
    x = start_x
    tile_index = int(scroll // gtw)
    num_tiles = len(ground_tiles)

    while x < SCREEN_W:
        rows = ground_tiles[tile_index % num_tiles]
        draw_rows(d, x, y, rows, color)
        x += gtw
        tile_index += 1

# -------------------------------
# Collision Detection Logic
# -------------------------------
def check_collision(player, obstacles, fliers):
    """
    Tightly tuned AABB collision detection.
    Player hitbox is inset by 4px and obstacle hitbox by 2px
    to give responsive and fair gameplay on the 128x128 display.
    """
    ax, ay, aw, ah = player.bbox()
    p_hit = (ax + 4, ay + 4, aw - 8, ah - 8)

    # Check ground hazards
    for ob in obstacles:
        bx, by, bw, bh = ob.bbox()
        if aabb(p_hit[0], p_hit[1], p_hit[2], p_hit[3],
                bx + 2, by + 2, bw - 4, bh - 4):
            return True

    # Check aerial hazards
    for flier in fliers:
        bx, by, bw, bh = flier.bbox()
        if aabb(p_hit[0], p_hit[1], p_hit[2], p_hit[3],
                bx + 2, by + 2, bw - 4, bh - 4):
            return True

    return False

