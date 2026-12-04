# ui.py
# Title screen, Character Select menu (4 teammate heroes), HUD, and Game Over screen.
# Module Owner: Jackie

from common import (
    SCREEN_W, SCREEN_H, GROUND_Y,
    draw_rows, rows_size
)
from obstacles import draw_ground

# -------------------------------
# Loading Screen
# -------------------------------
def draw_loading_screen(d, ticks, theme):
    palette = theme["palette"]["day"]
    d.draw_background(theme, False)

    scroll = ticks * 0.8
    draw_ground(d, scroll, theme.get("ground_tiles", []), palette["ground"])

    run_frames = theme["player"]["run"]
    frame = run_frames[((ticks // 5) % len(run_frames))]
    _, dh = rows_size(frame)
    draw_rows(d, 12, GROUND_Y - dh, frame, palette["player"])

    dots = "." * ((ticks // 8) % 4)
    text = "LOADING" + dots
    tx = max(4, (SCREEN_W - (len(text) * 8)) // 2)
    d.drawText(text, tx, 24, palette["fg"], scale=2)
    d.update()

# -------------------------------
# Title Screen
# -------------------------------
def draw_title_screen(d, hiscore, ticks, theme):
    palette = theme["palette"]["day"]
    d.draw_background(theme, False)

    # Mid-sky scenery preview
    scenery = theme.get("scenery", [])
    if scenery:
        sc = scenery[1] if len(scenery) > 1 else scenery[0]
        cw, _ = rows_size(sc)
        cloud_x = -cw + int((ticks * 0.8) % (SCREEN_W + cw))
        draw_rows(d, cloud_x, 36, sc, palette["scenery"])

    # Scrolling ground preview
    draw_ground(d, ticks * 1.2, theme.get("ground_tiles", []), palette["ground"])

    # Animated running character preview
    run_frames = theme["player"]["run"]
    frame = run_frames[(ticks // 5) % len(run_frames)]
    _, dh = rows_size(frame)
    draw_rows(d, 10, GROUND_Y - dh, frame, palette["player"])

    # Title header
    title = "PIXEL JACKETS"
    d.drawText(title, max(2, (SCREEN_W - (len(title) * 8)) // 2), 6, palette["fg"], scale=2)

    # High score
    hs_text = "HI:" + str(hiscore)
    d.drawText(hs_text, max(2, SCREEN_W - (len(hs_text) * 8) - 4), 22, palette["fg"], scale=2)

    # Prompt: A=Start, B=Hero Select
    if (ticks // 15) % 2 == 0:
        d.drawText("A=START", SCREEN_W - 60, SCREEN_H - 24, palette["fg"], scale=2)
    d.drawText("B=HEROES", SCREEN_W - 68, SCREEN_H - 12, palette["player"], scale=2)

    d.update()

# -------------------------------
# Character Select Menu (Jackie)
# -------------------------------
def draw_char_select_screen(d, selected_idx, themes, ticks, hiscore=0):
    """
    Carousel menu to browse and select between the team's 4 playable characters
    (Bon, Jackie's Groot, Nick, and Kerry, plus base fallback while in progress).
    The selected character theme stays active across all 4 levels.
    """
    total = len(themes)
    current_theme = themes[selected_idx % total]
    palette = current_theme["palette"]["day"]

    # Fill with preview background color
    d.fill(palette["bg"])

    # Title
    header = "PIXEL JACKETS"
    d.drawText(header, max(2, (SCREEN_W - (len(header) * 8)) // 2), 6, palette["fg"], scale=2)

    # Counter & Arrows: e.g. "< 1/5 >"
    num_str = "< " + str((selected_idx % total) + 1) + "/" + str(total) + " >"
    d.drawText(num_str, (SCREEN_W - (len(num_str) * 8)) // 2, 22, palette["fg"], scale=2)

    # Character Name
    name = current_theme.get("name", "RUNNER")
    d.drawText(name, (SCREEN_W - (len(name) * 8)) // 2, 38, palette["player"], scale=2)

    # Author Credit
    author = "BY " + current_theme.get("author", "TEAM")
    d.drawText(author, (SCREEN_W - (len(author) * 8)) // 2, 52, palette["fg"], scale=2)

    # Animated Character Preview in Center
    run_frames = current_theme["player"]["run"]
    preview_frame = run_frames[(ticks // 6) % len(run_frames)]
    pw, ph = rows_size(preview_frame)
    px = (SCREEN_W - pw) // 2
    py = 72
    draw_rows(d, px, py, preview_frame, palette["player"])

    # Ground line preview under character
    d.fillRect(16, py + ph + 2, SCREEN_W - 32, 2, palette["ground"])

    # Bottom button instructions & High Score
    if (ticks // 12) % 2 == 0:
        d.drawText("A=START", 4, SCREEN_H - 14, palette["fg"], scale=2)
    hs_text = "HI:" + str(hiscore)
    d.drawText(hs_text, max(4, SCREEN_W - (len(hs_text) * 8) - 4), SCREEN_H - 14, palette["fg"], scale=2)

    d.update()

# -------------------------------
# In-Game Heads-Up Display (HUD)
# -------------------------------
def draw_hud(d, score, hiscore, fg_color):
    hs_text = "HI:" + str(hiscore)
    s_text = str(score)
    d.drawText(hs_text, 4, 4, fg_color, scale=2)
    d.drawText(s_text, SCREEN_W - (len(s_text) * 8) - 4, 4, fg_color, scale=2)

# -------------------------------
# Game Over Screen
# -------------------------------
def draw_gameover_menu(d, score, hiscore, ticks, palette):
    d.fill(palette["bg"])

    # "GAME OVER"
    title = "GAME OVER"
    d.drawText(title, (SCREEN_W - (len(title) * 8)) // 2, 18, palette["flier"], scale=2)

    # Scores
    score_text = "SCORE:" + str(score)
    d.drawText(score_text, max(4, (SCREEN_W - (len(score_text) * 8)) // 2), 42, palette["fg"], scale=2)

    hi_text = "HI:" + str(hiscore)
    d.drawText(hi_text, max(4, (SCREEN_W - (len(hi_text) * 8)) // 2), 58, palette["fg"], scale=2)

    # Blinking restart & return prompts
    if (ticks // 10) % 2 == 0:
        d.drawText("A=RESTART", 28, 86, palette["player"], scale=2)

    d.drawText("B=TITLE", 36, 104, palette["fg"], scale=2)
    d.update()

