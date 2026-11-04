# Pixel-Jackets-Thumby-Color-Game

An infinite runner for the TinyCircuits Thumby Color (RP2350, 128x128 color display) with a pluggable character & theme system.

---

## 🏗️ Architecture & Module Ownership

The codebase is split into 4 clean modules with zero circular dependencies:

```text
Pixel-Jackets-Thumby-Color-Game/
├── RexyRunner.py          # State machine, game loop, speed scaling (Kerry)
├── common.py              # Display128, compile_spans, draw_rows, constants (Shared)
├── player.py              # Runner physics, jump/duck state, hitbox (Nick)
├── obstacles.py           # Spawner, scrolling parallax, fliers, collision (Bon)
├── ui.py                  # Title, dynamic Character Select Menu, HUD, Game Over (Jackie)
└── themes/
    ├── __init__.py        # Theme registry (list of active characters)
    ├── theme_template.py  # Blueprint showing how to build a character level
    └── theme_rexy.py      # Base working character: Original Dino / Rexy
```

| Member | Engine Responsibility | Personal Theme File |
| :--- | :--- | :--- |
| **Kerry** | [`RexyRunner.py`](RexyRunner.py): Game coordinator, state transitions, hiscore storage | `themes/theme_<kerry_animal>.py` |
| **Jackie** | [`ui.py`](ui.py): Title screen, character carousel, HUD, Game Over | `themes/theme_groot.py` (Groot) |
| **Nick** | [`player.py`](player.py): Runner physics, variable jump, ducking, hitbox | `themes/theme_<nick_animal>.py` |
| **Bon** | [`obstacles.py`](obstacles.py): Spawner math, clouds, fliers, ground tiling, collision | `themes/theme_<bon_animal>.py` |

---

## 🎨 How to Create a Character & Theme (2 Steps)

Right now, the game only has **Rexy** (the base Dino character from the original game).

When any team member wants to build their character (e.g. Jackie creating Groot, Kerry creating Buzz, etc.):

1. **Duplicate [`themes/theme_template.py`](themes/theme_template.py)**:
   - Name it after your character: e.g. `themes/theme_groot.py` (or `theme_buzz.py`).
   - Give it a name (`"name": "GROOT"`), author (`"author": "JACKIE"`), and customize your colors/sprites.

2. **Add it to [`themes/__init__.py`](themes/__init__.py)**:
   ```python
   from themes.theme_rexy import THEME as THEME_REXY
   from themes.theme_groot import THEME as THEME_GROOT  # <-- 1. Import your file

   ALL_THEMES = [
       THEME_REXY,
       THEME_GROOT,  # <-- 2. Add it here!
   ]
   ```

**The game's Character Select menu will automatically detect your new character** and expand from `< 1/1 >` to `< 1/2 >`, `< 1/3 >`, etc. No other code needs to be modified.

---

## 🎮 Controls (Thumby Color)

- **Title Screen**:
  - `A`: Start game with current character
  - `B`: Open **Character Select Menu**
- **Character Select Menu**:
  - `D-Pad Left / Up`: Previous character
  - `D-Pad Right / Down`: Next character
  - `A`: Select character and play
  - `B`: Return to Title Screen
- **Gameplay**:
  - `A` or `B`: Jump (Hold for high jump, tap for short hop)
  - `D-Pad` (Any direction): Duck under aerial hazards
  - `D-Pad Down` (In mid-air): Fast speed-drop
- **Game Over**:
  - `A`: Restart run immediately
  - `B`: Return to Title Screen
