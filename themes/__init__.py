# themes/__init__.py
# Theme Registry: holds all currently implemented character levels.
#
# HOW TEAMS ADD A NEW THEME:
# 1. Copy `theme_template.py` to `theme_<your_animal>.py`
# 2. Import it here and add it to ALL_THEMES!

from themes.theme_rexy import THEME as THEME_REXY
from themes.theme_groot import THEME as THEME_GROOT
from common import compile_spans, SPRITE_SCALE, _SPAN_CACHE

# Active playable themes. Starts with just the original base character: Rexy!
# As you and your team create new characters (Buzz, Groot, etc.), add them here.
ALL_THEMES = [
    THEME_REXY,   # The original Chrome Dino runner (Base)
    THEME_GROOT,  # Jackie's dog Groot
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
