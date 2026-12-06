# Pixel-Jackets-Thumby-Color-Game

An infinite runner for the TinyCircuits Thumby Color (RP2350, 128x128 color display) with a pluggable **4-Character Theme** & **4-Level Progression** architecture.

---

## 🏗️ Architecture & Team Ownership

**Character Themes (`themes/`)** and **Level Progression (`levels.py`)** are cleanly decoupled:

- **Selectable Character Theme (`themes/`)**: Controls **visuals**—runner sprites, 128x128 day/night backgrounds, obstacles, and color palettes. Once a player selects a character (e.g. **Groot**), that character's theme stays active across **all 4 levels**.
- **Level Progression (`levels.py`)**: Controls **stage tuning**—based on score thresholds (`0–99`, `100–299`, `300–399`, `400+` endless), the game seamlessly switches to the next teammate's level dictionary (`LEVEL_1_BON` → `LEVEL_2_JACKIE` → `LEVEL_3_NICK` → `LEVEL_4_KERRY`).

```text
Pixel-Jackets-Thumby-Color-Game/
├── main.py                # State machine, game loop, level/theme coordinator (Kerry)
├── levels.py              # 4-level progression tuning & per-teammate level dicts (Shared / Per-Level Owner)
├── common.py              # Display128, compile_spans, draw_rows, constants (Shared)
├── player.py              # Runner physics, jump/duck state, hitbox (Nick)
├── obstacles.py           # Spawner, scrolling parallax, fliers, collision (Bon)
├── ui.py                  # Title, dynamic Character Select Menu, HUD, Game Over (Jackie)
├── requirements.txt       # Python dependencies for asset conversion script
├── sprite_sheets/         # Source PNG sprites & RLE .bin backgrounds (bear, buzz, chicken, groot)
├── tools/
│   └── convert_assets.py  # PNG -> sprite matrix & RLE 128x128 background converter
└── themes/
    ├── __init__.py        # Theme registry (list of active selectable characters)
    ├── theme_template.py  # Blueprint showing how to build a character theme
    ├── rexy/theme.py      # Base fallback character & default sprites (Rexy)
    ├── groot/theme.py     # Jackie's character theme: Groot
    ├── bear/theme.py      # Kerry's character theme: Bear
    └── chicken/theme.py   # Nick's character theme: Chicken
```

| Level | Score Range | Member | Level Section ([`levels.py`](levels.py)) | Character Theme (`themes/`) | Engine Module |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Level 1** | `0 – 99` | **Bon** | `LEVEL_1_BON` | `themes/buzz/theme.py` *(in progress; [`rexy`](themes/rexy/theme.py) active fallback)* | [`obstacles.py`](obstacles.py): Spawner, scenery, fliers, ground, collision |
| **Level 2** | `100 – 299` | **Jackie** | `LEVEL_2_JACKIE` | [`themes/groot/theme.py`](themes/groot/theme.py) (`GROOT`) | [`ui.py`](ui.py): Title screen, character carousel, HUD, Game Over |
| **Level 3** | `300 – 399` | **Nick** | `LEVEL_3_NICK` | [`themes/chicken/theme.py`](themes/chicken/theme.py) (`CHICKEN`) | [`player.py`](player.py): Runner physics, variable jump, ducking, hitbox |
| **Level 4** | `400+` (Endless) | **Kerry** | `LEVEL_4_KERRY` | [`themes/bear/theme.py`](themes/bear/theme.py) (`BEAR`) | [`main.py`](main.py): Game coordinator, state machine, hiscore |

---

## 🎨 How to Create Your Character & Theme (4 Steps)

When building your selectable character (e.g. Jackie's Groot, Buzz, Bear, etc.):

1. **Create character folder under the themes folder**
   - Name it after your character: `themes/groot/`
   - Add an empty `__init__.py` file inside your character folder (required by MicroPython on the Thumby Color).

2. **Duplicate [`themes/theme_template.py`](themes/theme_template.py) into themes/<character_name>**:
   - Name it `theme.py`
   - Give it a name in the `THEME` dictionary. For example, (`"name": "GROOT"`), author (`"author": "JACKIE"`).

3. **Customize your colors, sprites, and optional `bg_files`**
    - Save ``png``s of each type of movement: stand, jump, run, crouch, and crash in ``sprite_sheets/<character_name>/<movement>.png``.
      For example, ``sprite_sheets/bear/stand.png``
    - Set up your virtual environment and install dependencies:
      ```
      python -m venv .venv
      .venv/bin/activate or .venv\Scripts\activate.bat
      python -m pip install -r requirements.txt
      ```
   - Run ``python tools/convert_assets.py <character_name>``
     The script does the following:
       - Reads all PNGs in the `sprite_sheets/<char_name>` folder, ignoring `bg` and `all_movement`
         files.
       - Removes grey and white colors from the picture (this may need to be adjusted depending on
         your character)
       - Resizes the PNGs to 25x16 pixels
       - Creates a file named `rgb_movement.py` in the `themes/<char_name>/` folder containing your
         variables with your character's sprite colors (`BEAR_SPRITE_COLORS`) and multicolor sprite
         for each movement (`BEAR_STAND`, etc.)
       - Import variables into `themes/<char_name>/theme.py`:
         ```
         from themes.bear.rgb_movement import (
            BEAR_SPRITE_COLORS,
            BEAR_STAND,
            BEAR_RUN_1,
            ...
         )
         ```

4. **Add it to [`themes/__init__.py`](themes/__init__.py)**:
   ```python
   from themes.rexy.theme import THEME as THEME_REXY
   from themes.groot.theme import THEME as THEME_GROOT
   from themes.bear.theme import THEME as THEME_BEAR
   from themes.chicken.theme import THEME as THEME_CHICKEN
   # from themes.buzz.theme import THEME as THEME_BUZZ  # <-- In progress

   ALL_THEMES = [
       THEME_REXY,     # Base starter / fallback character (Rexy)
       THEME_GROOT,
       THEME_BEAR,
       THEME_CHICKEN,
   ]
   ```

**The Character Select menu automatically detects new characters** and expands (`< 1/2 >`, `< 1/3 >`, `< 1/4 >`). Once selected, your character is used across all 4 levels.

---

## 📈 How to Customize Your Level ([`levels.py`](levels.py))

Out of the box, all 4 level dictionaries in [`levels.py`](levels.py) are pre-filled with the baseline `main.py` / `common.py` values—so the game works completely normally even before everyone has customized their level.

To design your assigned level without merge conflicts:

1. Open [`levels.py`](levels.py) and find your section:
   - **Bon**: `LEVEL_1_BON` (`0 – 99` pts)
   - **Jackie**: `LEVEL_2_JACKIE` (`100 – 299` pts — `100–199` Dark Mode, `200–299` Mirror Mode)
   - **Nick**: `LEVEL_3_NICK` (`300 – 399` pts)
   - **Kerry**: `LEVEL_4_KERRY` (`400+` endless pts)
2. Edit only the values inside your dictionary:
   - **Lighting**: `"night_mode"` (`"day"`, `"night"`, or `"cycle"` every 100 pts — uses the player's selected character theme!)
   - **Mirror Mode**: `"mirror"`, `"mirror_score"`, `"mirror_grace_frames"`
   - **Speed Curve**: `"speed_start"`, `"speed_max"`, `"acceleration"`
   - **Ground Hazards**: `"min_gap"`, `"gap_coeff"`, `"spawn_prob"`, `"thin_prob"`, `"small_prob"`, `"max_cluster"`
   - **Flying Hazards**: `"flier_min_score"`, `"flier_min_speed"`, `"flier_prob"`, `"max_fliers"`, `"safe_flier_gap"` *(currently enabled in Level 2)*

---

## How to Download it to Thumby Color Device

1. Follow the instructions [here](https://color.thumby.us/pages/getting-started-with-thonny/getting-started-with-thonny/) to download Thonny (recommended by Thumby Color)
2. In the Raspberry Pi Pico section in the bottom left-hand side, double click on the Games folder
3. Right click in the white space of the Raspberry Pi Pico section, select "New directory..." and name it PixelJackets 
4. In your computer files, navigate to the GitHub Repo clone of Pixel-Jackets-Thumby-Color-Game and double click on it
5. Select each of the files in the Pixel-Jackets-Thumby-Color-Game folder (including `themes/` and the `.bin` files in `sprite_sheets/`), right click, and select "Upload to /Games/PixelJackets"
6. To run the game, click main.py in PixelJackets (lower left hand corner of GUI) and click the green "Run" button

--- 

## 🎮 Controls (Thumby Color)

- **Character Select Menu** *(launch screen)*:
  - `D-Pad Left / Up`: Previous character
  - `D-Pad Right / Down`: Next character
  - `A`: Select character and play
- **Gameplay**:
  - `A` or `B`: Jump (Hold for high jump, tap for short hop)
  - `D-Pad` (Any direction): Duck under flying hazards
  - `D-Pad Down` (In mid-air): Fast speed-drop
- **Game Over**:
  - `A`: Restart run immediately
  - `B`: Return to Title Screen
- **Title Screen** *(accessed via `B` on Game Over)*:
  - `A`: Start game with current character
  - `B`: Open **Character Select Menu**
