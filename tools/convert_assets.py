# tools/convert_assets.py
# Generic utility to convert character PNGs in sprites/<character>/ into:
# 1. Multi-color character sprite matrices + RGB565 color map for themes/theme_<character>.py
# 2. Compact RLE 128x128 background binaries (*_bg_day.bin, *_bg_night.bin)
#
# Usage (from repository root):
#   python tools/convert_assets.py groot
#   python tools/convert_assets.py buzz

import os
import sys

try:
    from PIL import Image  # type: ignore
except ImportError:
    Image = None

CHARS = "123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def quantize_rgb565(r, g, b):
    return (int(round((r / 255.0) * 31)), int(round((g / 255.0) * 63)), int(round((b / 255.0) * 31)))


def convert_bg_to_rle_bin(png_path, bin_path):
    if Image is None:
        raise RuntimeError("Pillow is required to run convert_assets.py (pip install Pillow)")
    im = Image.open(png_path).convert("RGBA")
    w, h = im.size
    assert (w, h) == (128, 128), f"Expected 128x128 background, got {w}x{h}"

    color_map = {}
    color_list = []
    runs = bytearray()

    for y in range(h):
        x = 0
        while x < w:
            r, g, b, _ = im.getpixel((x, y))
            key = quantize_rgb565(r, g, b)
            if key not in color_map:
                color_map[key] = len(color_list)
                color_list.append((r, g, b))
            c_idx = color_map[key]

            run_len = 0
            while x < w and run_len < 128:
                r2, g2, b2, _ = im.getpixel((x, y))
                if quantize_rgb565(r2, g2, b2) != key:
                    break
                x += 1
                run_len += 1

            runs.append(run_len)
            runs.append(c_idx)

    out = bytearray(b"GBG1")
    out.append(len(color_list))
    for r, g, b in color_list:
        out.extend((r, g, b))
    out.extend(runs)

    with open(bin_path, "wb") as f:
        f.write(out)
    print(f"Wrote {bin_path} ({len(out)} bytes, {len(color_list)} unique colors)")


def convert_character_sprites(char_name, sprite_paths):
    if Image is None:
        raise RuntimeError("Pillow is required to run convert_assets.py (pip install Pillow)")
    palette = {}
    palette_order = []
    results = {}

    for name, path in sprite_paths.items():
        if not os.path.exists(path):
            continue
        im = Image.open(path).convert("RGBA")
        w, h = im.size
        rows = []
        for y in range(h):
            row_str = []
            for x in range(w):
                r, g, b, a = im.getpixel((x, y))
                if a < 128:
                    row_str.append("0")
                else:
                    key = (int((r / 255.0) * 31), int((g / 255.0) * 63), int((b / 255.0) * 31))
                    if key not in palette:
                        ch = CHARS[len(palette_order)]
                        palette[key] = (ch, r, g, b)
                        palette_order.append(key)
                    row_str.append(palette[key][0])
            rows.append("".join(row_str))
        results[name] = rows

    upper_name = char_name.upper()
    print(f"\n{upper_name}_SPRITE_COLORS = {{")
    for key in palette_order:
        ch, r, g, b = palette[key]
        print(f'    "{ch}": make_color({r/255.0:.3f}, {g/255.0:.3f}, {b/255.0:.3f}),  # RGB({r}, {g}, {b})')
    print("}\n")

    for name, rows in results.items():
        print(f"{name} = register_multicolor_sprite([")
        for row in rows:
            print(f'    "{row}",')
        print(f"], {upper_name}_SPRITE_COLORS)\n")


def main():
    char_name = sys.argv[1].lower() if len(sys.argv) > 1 else "groot"
    base_dir = os.path.join("sprites", char_name)
    if not os.path.isdir(base_dir):
        print(f"Directory not found: {base_dir}")
        sys.exit(1)

    for mode in ("day", "night"):
        bg_png = os.path.join(base_dir, f"{char_name}_bg_{mode}.png")
        bg_bin = os.path.join(base_dir, f"{char_name}_bg_{mode}.bin")
        if os.path.exists(bg_png):
            convert_bg_to_rle_bin(bg_png, bg_bin)

    convert_character_sprites(char_name, {
        "RUNNER_STAND": os.path.join(base_dir, f"{char_name}_stand.png"),
        "RUNNER_RUN_2": os.path.join(base_dir, f"{char_name}_run.png"),
        "RUNNER_DUCK_1": os.path.join(base_dir, f"{char_name}_crouch.png"),
    })


if __name__ == "__main__":
    main()
