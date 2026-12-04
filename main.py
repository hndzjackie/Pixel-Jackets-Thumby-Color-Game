# Code from RexyRunner.py - Rexy Runner for TinyCircuits Thumby Color (128x128)
# Save to: /Games/PixelJackets/main.py
# Run: execfile('/Games/PixelJackets/main.py')
#
# Module Owner: Kerry (Entry Point & Main State Machine)

import sys
try:
    if "/" in __file__:
        _here = __file__.rsplit("/", 1)[0]
        if _here and _here not in sys.path:
            sys.path.append(_here)
except:
    pass
for p in ["/Games/PixelJackets", "/Games/Pixel Jackets", "."]:
    if p not in sys.path:
        sys.path.append(p)

import random
try:
    import engine_main
    import engine
    import engine_io
    import engine_draw
except ImportError:
    pass

from common import (
    SCREEN_W, GROUND_Y, display, rows_size,
    load_hiscore, save_hiscore,
    btn_pressed, btn_just_pressed, beep,
    SPEED_START, SPEED_MAX, ACCELERATION,
    MIN_GAP, GAP_COEFF, SPAWN_PROB, ACHIEVEMENT_EVERY,
    STATE_LOADING, STATE_TITLE, STATE_CHAR_SELECT, STATE_PLAYING, STATE_GAMEOVER
)
from themes import ALL_THEMES, get_theme
from levels import get_level, get_level_index_for_score
from player import Player
from obstacles import Obstacle, Scenery, Flier, draw_ground, check_collision
import ui

# -------------------------------
# Game Coordinator Class
# -------------------------------
class Game:
    def __init__(self, theme_idx=0, hiscore=0):
        self.theme_idx = theme_idx
        self.theme = get_theme(theme_idx)
        self.player = Player(self.theme)
        self.obstacles = []
        self.scenery = []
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
        self.mirror = False
        self.next_theme_swap = 100
        self.first_flier_done = False
        self.spawn_cooldown_px = 0.0

        self.level_idx = 0
        self.level = get_level(0)
        self._apply_level(0, initial=True)

    def _sync_mirror(self, initial=False):
        if not self.level.get("mirror", False):
            new_mirror = False
        else:
            min_score = self.level.get("mirror_score", self.level.get("start_score", 0))
            new_mirror = self.score >= min_score

        if initial:
            self.mirror = new_mirror
        elif new_mirror != self.mirror:
            self.mirror = new_mirror
            self.obstacles = []
            self.fliers = []
            grace = self.level.get("mirror_grace_frames", 0)
            if grace > 0:
                self.spawn_cooldown_px = max(self.spawn_cooldown_px, self.speed * grace)

    def _sync_spawn_cooldown(self):
        """Initialize shared cooldown from active hazards when entering a safe_flier_gap level."""
        right = None
        for ob in self.obstacles:
            r = ob.x + ob.w
            if right is None or r > right:
                right = r
        for f in self.fliers:
            r = f.x + f.w
            if right is None or r > right:
                right = r
        if right is not None:
            needed = (right + self.compute_gap()) - SCREEN_W
            if needed > self.spawn_cooldown_px:
                self.spawn_cooldown_px = needed

    def _apply_level(self, level_idx, initial=False):
        """Activate level tuning without changing the player's selected character theme."""
        self.level_idx = level_idx
        self.level = get_level(level_idx)
        start_spd = self.level.get("speed_start", SPEED_START)
        if initial:
            self.speed = start_spd
        else:
            self.speed = max(self.speed, start_spd)

        self._sync_mirror(initial=initial)
        if not initial and self.level.get("safe_flier_gap", False):
            self._sync_spawn_cooldown()

        night_mode = self.level.get("night_mode", "cycle")
        if night_mode == "night":
            self.night = True
        elif night_mode == "day":
            self.night = False
        else:
            if initial:
                self.night = False
                self.next_theme_swap = 100
            else:
                self.night = not self.night
                self.next_theme_swap = ((self.score // 100) + 1) * 100

    def set_theme(self, theme_idx):
        """Switch playable character theme (persists across all 4 levels)."""
        self.theme_idx = theme_idx
        self.theme = get_theme(theme_idx)
        self.player.set_theme(self.theme)

    @property
    def palette(self):
        pal = self.theme["palette"]
        return pal["night"] if self.night else pal["day"]

    def reset(self):
        saved_hs = self.hiscore
        saved_idx = self.theme_idx
        self.__init__(theme_idx=saved_idx, hiscore=saved_hs)

    def maybe_spawn_scenery(self):
        if not self.theme.get("scenery"):
            return
        if len(self.scenery) < 4 and random.random() < 0.025:
            self.scenery.append(Scenery(self.theme))

    def maybe_spawn_flier(self):
        lvl = self.level
        # Bon - lvl one to have only one flier per Run. First_flier_score will spawn so players have to jump or duck
        # players will not have to jump or duck with a ground object in the way
        first = lvl.get("first_flier_score")
        if first is not None and not self.first_flier_done and self.score >= first:
            edge_clear = (not self.obstacles) or (
                self.obstacles[-1].x + self.obstacles[-1].w + self.compute_gap() < SCREEN_W
            )
            if not self.fliers and edge_clear:
                self.first_flier_done = True
                stand_h = max(26, self.player.current_size()[1])
                self.fliers.append(Flier(self.theme, GROUND_Y - stand_h))
            return
        #bon- lvl one code end

        safe_gap = lvl.get("safe_flier_gap", False)
        if safe_gap and self.spawn_cooldown_px > 0:
            return
        if self.score < lvl.get("flier_min_score", 80) or self.speed < lvl.get("flier_min_speed", 3.4):
            return
        if len(self.fliers) >= lvl.get("max_fliers", 1):
            return
        if random.random() < lvl.get("flier_prob", 0.015):
            if safe_gap:
                stand_h = max(26, rows_size(self.player.jump_rows)[1])
                low_y = GROUND_Y - stand_h
                flier_frames = self.theme["obstacles"].get("flier", [])
                duck_frames = self.player.duck_frames
                if flier_frames and duck_frames:
                    duck_ref = duck_frames[0] if isinstance(duck_frames[0], list) else duck_frames
                    duck_h = rows_size(duck_ref)[1]
                    duck_dh = min(18, max(10, duck_h - 6))
                    duck_hit_top = GROUND_Y - duck_dh + 4
                    flier_h = rows_size(flier_frames[0])[1]
                    low_y = min(low_y, duck_hit_top - flier_h - 2)
            else:
                stand_h = max(26, self.player.current_size()[1])
                low_y = GROUND_Y - stand_h
            high_y = GROUND_Y - 48
            y_level = random.choice([low_y, high_y])
            flier = Flier(self.theme, y_level)
            self.fliers.append(flier)
            if safe_gap:
                # Extra +4px buffer gives a bit of duck/jump transition room after fliers
                self.spawn_cooldown_px = flier.w + self.compute_gap() + 4

    def compute_gap(self):
        min_gap = self.level.get("min_gap", MIN_GAP)
        gap_coeff = self.level.get("gap_coeff", GAP_COEFF)
        base = max(min_gap, int((min_gap + 24) * gap_coeff + self.speed * 14))
        jitter = random.randint(-10, 18)
        return max(28, base + jitter)

    def update(self):
        if not self.started or self.crashed:
            return

        # Auto speed-up with distance
        speed_max = self.level.get("speed_max", SPEED_MAX)
        accel = self.level.get("acceleration", ACCELERATION)
        if self.speed < speed_max:
            self.speed += accel

        # Distance & score
        self.distance += self.speed
        new_score = int(self.distance * 0.05)
        if new_score > self.score:
            self.score = new_score
            if self.score >= self.achievement_next:
                self.achievement_next += ACHIEVEMENT_EVERY
                beep(900, 30)

            # Seamless level progression (every 100 points by default)
            target_idx = get_level_index_for_score(self.score)
            if target_idx > self.level_idx:
                self._apply_level(target_idx)
            elif self.level.get("night_mode", "cycle") == "cycle" and self.score >= self.next_theme_swap:
                self.night = not self.night
                self.next_theme_swap += 100
            self._sync_mirror()

        # Scroll ground & shared spawn cooldown
        self.ground_scroll += self.speed
        if self.spawn_cooldown_px > 0:
            self.spawn_cooldown_px = max(0.0, self.spawn_cooldown_px - self.speed)

        # Obstacles
        for ob in self.obstacles:
            ob.update(self.speed)
        self.obstacles = [o for o in self.obstacles if not o.remove]

        spawn_prob = self.level.get("spawn_prob", SPAWN_PROB)
        safe_gap = self.level.get("safe_flier_gap", False)
        if safe_gap:
            need = self.spawn_cooldown_px <= 0
        else:
            need = (len(self.obstacles) == 0) or \
                   (self.obstacles[-1].x + self.obstacles[-1].w + self.compute_gap() < SCREEN_W)
        if need and random.random() < spawn_prob:
            thin_prob = self.level.get("thin_prob", 0.15)
            small_prob = self.level.get("small_prob", 0.60)
            max_cluster = max(1, int(self.level.get("max_cluster", 3)))
            r = random.random()
            if r < thin_prob:
                ob = Obstacle(self.theme, small=True, multi=1, thin=True)
            elif r < small_prob:
                ob = Obstacle(self.theme, small=True, multi=random.randint(1, max_cluster))
            else:
                ob = Obstacle(self.theme, small=False, multi=random.randint(1, max_cluster))
            self.obstacles.append(ob)
            if safe_gap:
                self.spawn_cooldown_px = ob.w + self.compute_gap()

        # Scenery (Clouds / Ambient)
        for sc in self.scenery:
            sc.update(self.speed)
        self.scenery = [s for s in self.scenery if not s.remove]
        self.maybe_spawn_scenery()

        # Fliers
        for f in self.fliers:
            f.update(self.speed)
        self.fliers = [f for f in self.fliers if not f.remove]
        self.maybe_spawn_flier()

        # Player
        self.player.update(self.speed)

        # Collision detection (Bon's physics/hitbox check)
        if check_collision(self.player, self.obstacles, self.fliers):
            self.crash()

    def crash(self):
        self.crashed = True
        self.player.crashed = True
        beep(220, 120)
        if self.score > self.hiscore:
            self.hiscore = self.score
            save_hiscore(self.hiscore)

    def draw(self, d):
        pal = self.palette
        d.draw_background(self.theme, self.night)

        d.mirror = self.mirror
        try:
            for sc in self.scenery:
                sc.draw(d, pal["scenery"])

            draw_ground(d, self.ground_scroll, self.theme.get("ground_tiles", []), pal["ground"])

            for ob in self.obstacles:
                ob.draw(d, pal["obstacle"])

            for f in self.fliers:
                f.draw(d, pal["flier"])

            self.player.draw(d, pal["player"])
        finally:
            d.mirror = False

        # In-game HUD
        ui.draw_hud(d, self.score, self.hiscore, pal["fg"])
        d.update()

# -------------------------------
# Main Loop (State Machine)
# -------------------------------
initial_hiscore = load_hiscore()
selected_theme_idx = 0
game = Game(selected_theme_idx, initial_hiscore)
prev_jump = False

screen_state = STATE_CHAR_SELECT
loading_ticks = 0
title_ticks = 0
char_select_ticks = 0
gameover_ticks = 0

while True:
    try:
        if not engine.tick():
            continue
    except:
        pass

    display.present()

    # --- STATE 0: LOADING ---
    if screen_state == STATE_LOADING:
        loading_ticks += 1
        if btn_just_pressed(engine_io.A) or loading_ticks > 35:
            screen_state = STATE_CHAR_SELECT
            char_select_ticks = 0
        ui.draw_loading_screen(display, loading_ticks, game.theme)

    # --- STATE 1: TITLE SCREEN ---
    elif screen_state == STATE_TITLE:
        game.started = False
        game.crashed = False
        title_ticks += 1

        # A = Start Run
        if btn_just_pressed(engine_io.A):
            game.reset()
            game.started = True
            screen_state = STATE_PLAYING
            prev_jump = False

        # B = Open Character Select Menu
        elif btn_just_pressed(engine_io.B):
            screen_state = STATE_CHAR_SELECT
            char_select_ticks = 0

        ui.draw_title_screen(display, game.hiscore, title_ticks, game.theme)

    # --- STATE 2: CHARACTER SELECT MENU ---
    elif screen_state == STATE_CHAR_SELECT:
        char_select_ticks += 1

        # Cycle left/right between characters
        if btn_just_pressed(engine_io.LEFT) or btn_just_pressed(engine_io.UP):
            selected_theme_idx = (selected_theme_idx - 1) % len(ALL_THEMES)
            game.set_theme(selected_theme_idx)

        elif btn_just_pressed(engine_io.RIGHT) or btn_just_pressed(engine_io.DOWN):
            selected_theme_idx = (selected_theme_idx + 1) % len(ALL_THEMES)
            game.set_theme(selected_theme_idx)

        # A = Confirm Character and Start Game (brief debounce on launch)
        if char_select_ticks > 6 and btn_just_pressed(engine_io.A):
            game.reset()
            game.started = True
            screen_state = STATE_PLAYING
            prev_jump = False

        ui.draw_char_select_screen(display, selected_theme_idx, ALL_THEMES, char_select_ticks, game.hiscore)

    # --- STATE 3: PLAYING ---
    elif screen_state == STATE_PLAYING:
        # Jump on A or B
        jump_just_pressed = btn_just_pressed(engine_io.A) or btn_just_pressed(engine_io.B)
        jump_pressed = btn_pressed(engine_io.A) or btn_pressed(engine_io.B)

        if jump_just_pressed:
            if not game.started:
                game.started = True
            game.player.start_jump()

        # Variable jump height cut
        if prev_jump and not jump_pressed:
            game.player.end_jump_early()
        prev_jump = jump_pressed

        # Duck on any D-Pad direction
        duck_pressed = (
            btn_pressed(engine_io.UP) or
            btn_pressed(engine_io.DOWN) or
            btn_pressed(engine_io.LEFT) or
            btn_pressed(engine_io.RIGHT)
        )

        # Speed-drop on D-Pad Down tap
        if btn_just_pressed(engine_io.DOWN):
            game.player.speed_drop()

        game.player.set_duck(duck_pressed)

        # Game tick & render
        game.update()
        game.draw(display)

        if game.crashed:
            screen_state = STATE_GAMEOVER
            gameover_ticks = 0

    # --- STATE 4: GAME OVER ---
    elif screen_state == STATE_GAMEOVER:
        gameover_ticks += 1

        # A = Restart run with same character
        if btn_just_pressed(engine_io.A):
            game.reset()
            game.started = True
            screen_state = STATE_PLAYING
            prev_jump = False
            gameover_ticks = 0

        # B = Return to classic Title Screen (themed to chosen hero)
        elif btn_just_pressed(engine_io.B):
            screen_state = STATE_TITLE
            title_ticks = 0
            gameover_ticks = 0

        ui.draw_gameover_menu(display, game.score, game.hiscore, gameover_ticks, game.palette)
