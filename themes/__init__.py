# themes/__init__.py
# Theme Registry: holds all selectable character themes.
# Selecting a character locks its sprites, backgrounds, obstacles, and palettes
# across all 4 gameplay levels defined in levels.py.
#
# HOW TEAMS ADD A NEW CHARACTER THEME:
# 1. Copy `theme_template.py` to `theme_<your_character>.py`
# 2. Import it here and add it to ALL_THEMES!

from themes.rexy.theme import THEME as THEME_REXY
from themes.buzz.theme import THEME as THEME_BUZZ
from themes.groot.theme import THEME as THEME_GROOT
from themes.bear.theme import THEME as THEME_BEAR
from themes.chicken.theme import THEME as THEME_CHICKEN
from common import compile_spans, SPRITE_SCALE, _SPAN_CACHE

# Active selectable character themes (4 teammate character slots):
# - Bon:    themes/buzz/theme.py (THEME_BUZZ)
# - Jackie: themes/groot/theme.py   (THEME_GROOT)
# - Nick:   themes/chicken/theme.py (THEME_CHICKEN)
# - Kerry:  themes/bear/theme.py    (THEME_BEAR)
# Note: THEME_REXY serves as the base starter character and shared sprite fallback
# until all 4 teammate characters are added.
ALL_THEMES = [
    THEME_REXY,    # Base starter / fallback character (Rexy)
    THEME_BUZZ,    # Bon's Character: Buzz
    THEME_GROOT,   # Jackie's character: Groot
    THEME_BEAR,    # Kerry's character: Bear
    THEME_CHICKEN, # Nick's character: Chicken
]

def get_theme(index):
    """Retrieve theme by index, safely clamped to valid range."""
    if not ALL_THEMES:
        return THEME_REXY
    idx = max(0, min(len(ALL_THEMES) - 1, int(index)))
    return ALL_THEMES[idx]

def get_theme_count():
    return len(ALL_THEMES)

def precompile_theme_spans(theme):
    """Pre-cache spans for the active theme's sprites to eliminate runtime stutter."""
    p = theme["player"]
    sprites_to_cache = [p["stand"], p["crash"]] + p["run"] + p["duck"]

    obs = theme["obstacles"]
    for k in ("small_1", "small_2", "small_3", "large_1", "large_2", "large_3", "thin_1", "thin_2"):
        if k in obs:
            sprites_to_cache.append(obs[k])
    if "flier" in obs:
        sprites_to_cache.extend(obs["flier"])

    if "scenery" in theme:
        sprites_to_cache.extend(theme["scenery"])
    if "ground_tiles" in theme:
        sprites_to_cache.extend(theme["ground_tiles"])

    for s in sprites_to_cache:
        sid = id(s)
        if sid not in _SPAN_CACHE:
            _SPAN_CACHE[sid] = compile_spans(s, SPRITE_SCALE)
