# themes/__init__.py
# Theme Registry: holds all selectable character themes.
# Selecting a character locks its sprites, backgrounds, obstacles, and palettes
# across all 4 gameplay levels defined in levels.py.
#
# HOW TEAMS ADD A NEW CHARACTER THEME:
# 1. Copy `theme_template.py` to `theme_<your_character>.py`
# 2. Import it here and add it to ALL_THEMES!

import gc

from themes.buzz.theme import THEME as THEME_BUZZ
from themes.groot.theme import THEME as THEME_GROOT
from themes.bear.theme import THEME as THEME_BEAR
from themes.chicken.theme import THEME as THEME_CHICKEN
from common import compile_spans, SPRITE_SCALE, _SPAN_CACHE

# Active selectable character themes (4 teammate character slots):
# - Bon:    themes/buzz/theme.py    (THEME_BUZZ)
# - Jackie: themes/groot/theme.py   (THEME_GROOT)
# - Kerry:  themes/bear/theme.py    (THEME_BEAR)
# - Nick:   themes/chicken/theme.py (THEME_CHICKEN)
ALL_THEMES = [
    THEME_BUZZ,    # Bon's character: Buzz
    THEME_GROOT,   # Jackie's character: Groot
    THEME_BEAR,    # Kerry's character: Bear
    THEME_CHICKEN, # Nick's character: Chicken
]

gc.collect()

_active_theme_id = None

def get_theme(index):
    """Retrieve theme by index, safely clamped to valid range."""
    if not ALL_THEMES:
        return THEME_BUZZ
    idx = max(0, min(len(ALL_THEMES) - 1, int(index)))
    return ALL_THEMES[idx]

def get_theme_count():
    return len(ALL_THEMES)

def precompile_theme_spans(theme):
    """Pre-cache spans for the active theme only, freeing prior themes to avoid MemoryError."""
    global _active_theme_id
    tid = id(theme)
    if _active_theme_id == tid and _SPAN_CACHE:
        return

    _SPAN_CACHE.clear()
    _active_theme_id = tid
    gc.collect()

    p = theme["player"]
    duck = p.get("duck", [])
    duck_sprites = duck if (duck and isinstance(duck[0], list)) else ([duck] if duck else [])
    sprites_to_cache = [p["stand"], p["crash"]] + list(p["run"]) + list(duck_sprites)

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

    gc.collect()
