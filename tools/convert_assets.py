# tools/convert_assets.py
# Generic utility to convert character PNGs in "sprite_sheets/" into:
# 1. Multi-color character sprite matrices + RGB565 color map for themes/theme_<character>.py
# 2. Compact RLE 128x128 background binaries (*_bg_day.bin, *_bg_night.bin)
#
# Usage (from repository root):
#   python tools/convert_assets.py groot
#   python tools/convert_assets.py buzz

import os
import sys
from pathlib import Path
import click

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


def convert_character_sprites(char_name, sprite_paths, dry_run):
    if Image is None:
        raise RuntimeError("Pillow is required to run convert_assets.py (pip install -r requirements.txt)")
    palette = {}
    palette_order = []
    results = {}

    for name, path in sprite_paths.items():
        # Check if the image path exists and ignore if not
        if not os.path.exists(path):
            print(f"{path} does not exist")
            continue

        # Get the original image from the folder
        img = Image.open(path).convert("RGBA")
        
        # Ignore grey and white colors in background
        ignored_colors = {
            (230, 230, 230),  # grey
            (255, 255, 255),  # white
        }
        new_data = [
            (r,g,b,0) if (r,g,b) in ignored_colors else (r,g,b,a)
            for (r,g,b,a) in img.get_flattened_data()
        ]
        img.putdata(new_data)

        # Uncomment following line for debugging
        # img.show()
        
        # Resize the image to 25x16 pixels
        resized_img = img.resize((25,16), Image.NEAREST).convert("RGBA")
        
        # Get image size
        w, h = resized_img.size

        # Get color of each pixel
        rows = []
        for y in range(h):
            row_str = []
            for x in range(w):
                r, g, b, a = resized_img.getpixel((x, y))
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

    # Save theme to file
    if not dry_run:
        upper_name = char_name.upper()
        movement_rgb_file = Path("themes") / char_name / f"rgb_movement.py"
        with movement_rgb_file.open("w") as file:
            # Import necessary files
            file.write("from common import make_color, register_multicolor_sprite\n\n")

            # Save the sprite colors for the character
            print(f"Saving {char_name} sprite colors to {movement_rgb_file}")
            file.write(f"\n{upper_name}_SPRITE_COLORS = {{\n")
            for key in palette_order:
                ch, r, g, b = palette[key]
                file.write(f'    "{ch}": make_color({r/255.0:.3f}, {g/255.0:.3f}, {b/255.0:.3f}),  # RGB({r}, {g}, {b})\n')
            file.write("}\n\n")

            # Save the pixel colors for the character's movement
            print(f"Saving {char_name} movement pixels to {movement_rgb_file}")
            for name, rows in results.items():
                png_name = name.replace(f'{upper_name}_','').lower()
                file.write(f"# sprite_sheets/{char_name}/{png_name}.png\n")
                file.write(f"{name} = register_multicolor_sprite([\n")
                for row in rows:
                    file.write(f'    "{row}",\n')
                file.write(f"], {upper_name}_SPRITE_COLORS)\n\n") 
    else:
        print("Printing sprites")
        for name, rows in results.items():
            print(f"{name} = register_multicolor_sprite([\n")
            for row in rows:
                print(f'    "{row}",\n')
            print(f"], {upper_name}_SPRITE_COLORS)\n\n")

@click.command()
@click.option('--dry-run', is_flag=True, help='Whether to write to the file or not.')
def main(dry_run):
    char_name = sys.argv[1].lower() if len(sys.argv) > 1 else "groot"
    base_dir = Path("sprite_sheets")
    if not base_dir.exists():
        print(f"Directory not found: {base_dir}")
        sys.exit(1)
    
    # sprite_sheets/<character_name>
    char_dir = base_dir / char_name
    if not char_dir.exists():
        char_dir.mkdir()

    for mode in ("day", "night"):
        bg_png = char_dir / f"bg_{mode}.png"
        bg_bin = char_dir / f"bg_{mode}.bin"
        if bg_png.exists():
            convert_bg_to_rle_bin(bg_png, bg_bin)
    
    # Make character sprite colors & movement sprites with applicable colors
    # based on PNGs
    file_names = []
    for root, folders, files in os.walk(char_dir):
        for file in files:
            # Ignore background and all_movement files
            if "bg_" not in file and "all_movement" not in file:
                file_names.append(Path(file))

    convert_character_sprites(char_name, {
        f"{char_name.upper()}_{file.stem.upper()}": char_dir / file
        for file in file_names
    }, dry_run)


if __name__ == "__main__":
    main()
