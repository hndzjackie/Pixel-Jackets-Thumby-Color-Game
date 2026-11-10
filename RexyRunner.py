# RexyRunner.py
# Rexy Runner for TinyCircuits Thumby Color (128x128)
# Save to: /Games/RexyRunner/RexyRunner.py
# Run: execfile('/Games/RexyRunner/RexyRunner.py')
#
# Module Owner: Kerry (Entry Point & Main State Machine)

import sys
for p in ["/Games/RexyRunner", "."]:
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
    SCREEN_W, GROUND_Y, display,
    load_hiscore, save_hiscore,
    btn_pressed, btn_just_pressed, beep,
    SPEED_START, SPEED_MAX, ACCELERATION,
    MIN_GAP, GAP_COEFF, SPAWN_PROB, ACHIEVEMENT_EVERY,
    STATE_LOADING, STATE_TITLE, STATE_CHAR_SELECT, STATE_PLAYING, STATE_GAMEOVER
)
from themes import ALL_THEMES, get_theme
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
        self.next_theme_swap = 100

    def set_theme(self, theme_idx):
        """Switch character and active level theme."""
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
        if self.score < 80 or self.speed < 3.4:
            return
        if len(self.fliers) >= 1:
            return
        if random.random() < 0.015:
            stand_h = max(26, self.player.current_size()[1])
            low_y = GROUND_Y - stand_h
            high_y = GROUND_Y - 48
            y_level = random.choice([low_y, high_y])
            self.fliers.append(Flier(self.theme, y_level))

    def compute_gap(self):
        base = max(MIN_GAP, int((MIN_GAP + 24) * GAP_COEFF + self.speed * 14))
        jitter = random.randint(-10, 18)
        return max(28, base + jitter)

    def update(self):
        if not self.started or self.crashed:
            return

        # Auto speed-up with distance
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

            # Day/night swap every 100 points
            if self.score >= self.next_theme_swap:
                self.night = not self.night
                self.next_theme_swap += 100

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
                self.obstacles.append(Obstacle(self.theme, small=True, multi=1, thin=True))
            elif r < 0.6:
                self.obstacles.append(Obstacle(self.theme, small=True, multi=random.randint(1, 3)))
            else:
                self.obstacles.append(Obstacle(self.theme, small=False, multi=random.randint(1, 3)))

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

        for sc in self.scenery:
            sc.draw(d, pal["scenery"])

        draw_ground(d, self.ground_scroll, self.theme.get("ground_tiles", []), pal["ground"])

        for ob in self.obstacles:
            ob.draw(d, pal["obstacle"])

        for f in self.fliers:
            f.draw(d, pal["flier"])

        self.player.draw(d, pal["player"])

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

screen_state = STATE_LOADING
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
            screen_state = STATE_TITLE
            title_ticks = 0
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

        # B = Open 5-Character Select Menu
        elif btn_just_pressed(engine_io.B):
            screen_state = STATE_CHAR_SELECT
            char_select_ticks = 0

        ui.draw_title_screen(display, game.hiscore, title_ticks, game.theme)

    # --- STATE 2: 5-CHARACTER SELECT MENU ---
    elif screen_state == STATE_CHAR_SELECT:
        char_select_ticks += 1

        # Cycle left/right between characters
        if btn_just_pressed(engine_io.LEFT) or btn_just_pressed(engine_io.UP):
            selected_theme_idx = (selected_theme_idx - 1) % len(ALL_THEMES)
            game.set_theme(selected_theme_idx)

        elif btn_just_pressed(engine_io.RIGHT) or btn_just_pressed(engine_io.DOWN):
            selected_theme_idx = (selected_theme_idx + 1) % len(ALL_THEMES)
            game.set_theme(selected_theme_idx)

        # A = Confirm Character and Start Game
        if btn_just_pressed(engine_io.A):
            game.reset()
            game.started = True
            screen_state = STATE_PLAYING
            prev_jump = False

        # B = Return to Title Screen
        elif btn_just_pressed(engine_io.B):
            screen_state = STATE_TITLE
            title_ticks = 0

        ui.draw_char_select_screen(display, selected_theme_idx, ALL_THEMES, char_select_ticks)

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

        # B = Return to title screen
        elif btn_just_pressed(engine_io.B):
            screen_state = STATE_TITLE
            title_ticks = 0
            gameover_ticks = 0

        ui.draw_gameover_menu(display, game.score, game.hiscore, gameover_ticks, game.palette)
