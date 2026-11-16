# player.py
# Runner physics, jump/duck state, animation scaling, and hitbox logic.
# Module Owner: Nick

from common import (
    GROUND_Y, GRAVITY, JUMP_VELOCITY, SPEED_START,
    draw_rows, rows_size, beep
)
from themes import precompile_theme_spans

class Player:
    START_X = 12

    def __init__(self, theme):
        self.x = Player.START_X
        self.vy = 0.0
        self.jumping = False
        self.ducking = False
        self.crashed = False
        self.tick = 0

        self.set_theme(theme)
        self.reset()

    def set_theme(self, theme):
        """Update runner sprites when a new character/theme is chosen."""
        self.theme = theme
        precompile_theme_spans(theme)
        p = theme["player"]
        self.run_frames = p["run"]
        self.duck_frames = p["duck"]
        self.jump_rows = p["stand"]
        self.crash_rows = p["crash"]

    def current_rows(self):
        """Select current sprite frame based on movement state and animation tick."""
        if self.crashed:
            return self.crash_rows

        if self.jumping:
            if self.ducking:
                return self.duck_frames[(self.tick // 5) % len(self.duck_frames)]
            return self.jump_rows

        if self.ducking:
            return self.duck_frames[(self.tick // 5) % len(self.duck_frames)]
        return self.run_frames[(self.tick // 5) % len(self.run_frames)]

    def current_size(self):
        return rows_size(self.current_rows())

    def ground_top_y(self, h):
        return GROUND_Y - h

    def start_jump(self):
        """Initiate jump physics with target jump velocity."""
        if not self.jumping and not self.crashed:
            self.jumping = True
            self.vy = JUMP_VELOCITY
            beep(650, 40)

    def end_jump_early(self):
        """Variable jump height: releasing jump button cuts ascent velocity."""
        if self.jumping and self.vy < -3.8:
            self.vy = -3.8

    def speed_drop(self):
        """Downward drop mechanic when D-Pad Down is tapped in mid-air."""
        if self.jumping:
            self.vy = max(self.vy, 4.8)
            beep(400, 40)

    def set_duck(self, pressed):
        """Toggle ducking stance."""
        self.ducking = pressed and not self.crashed

    def update(self, run_speed):
        """Tick physics and animation cycle."""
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
            extra = max(0.0, run_speed - SPEED_START)
            anim_step = 2 + int(extra * 1.2)
            self.tick = (self.tick + anim_step) & 0xFF

    def draw(self, d, color):
        """Blit active runner sprite onto the 128x128 canvas."""
        draw_rows(d, int(self.x), int(self.y), self.current_rows(), color)

    def bbox(self):
        """Hitbox bounds (x, y, width, height)."""
        w, h = self.current_size()
        if self.ducking:
            dh = min(18, max(10, h - 6))
            return (int(self.x), int(self.y) + (h - dh), w, dh)
        return (int(self.x), int(self.y), w, h)

    def reset(self):
        """Reset player state back to starting position on the ground."""
        self.vy = 0.0
        self.jumping = False
        self.ducking = False
        self.crashed = False
        self.tick = 0
        _, h = rows_size(self.jump_rows)
        self.y = self.ground_top_y(h)

