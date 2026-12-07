"""Remove background from images using rembg.

Usage:
    python remove_bg.py path/to/image.jpg          # single image
    python remove_bg.py path/to/folder              # all images in folder
    python remove_bg.py path/to/folder -o out_dir   # custom output directory
    python remove_bg.py path/to/image.jpg --suffix _nobg  # custom suffix
    python remove_bg.py path/to/folder -m isnet-general-use  # choose model

Models: u2net (default), u2net_human_seg, u2net_cloth_seg,
        isnet-general-use, isnet-anime, birefnet-general
"""

import argparse
from pathlib import Path

from PIL import Image
from rembg import new_session, remove

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}


def remove_bg(image_path: Path, output_path: Path, session=None) -> None:
    img = Image.open(image_path).convert("RGBA")
    result = remove(img, session=session)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    result.save(output_path, "PNG")
    print(f"  {image_path.name} -> {output_path.name}")


def collect_images(source: Path) -> list[Path]:
    if source.is_file():
        return [source]
    return sorted(
        p for p in source.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )


def main():
    parser = argparse.ArgumentParser(description="Remove background from images")
    parser.add_argument("input", type=Path, help="Image file or folder")
    parser.add_argument("-o", "--output", type=Path, default=None,
                        help="Output directory (default: same as input)")
    parser.add_argument("--suffix", type=str, default="_nobg",
                        help="Suffix for output files (default: _nobg)")
    parser.add_argument("-m", "--model", type=str, default="u2net",
                        help="Model name (default: u2net). Options: u2net, "
                             "u2net_human_seg, u2net_cloth_seg, "
                             "isnet-general-use, isnet-anime, birefnet-general")
    args = parser.parse_args()

    images = collect_images(args.input)
    if not images:
        print(f"No images found in {args.input}")
        return

    out_dir = args.output or (args.input if args.input.is_dir() else args.input.parent)
    out_dir = Path(out_dir)

    print(f"Model: {args.model}")
    session = new_session(args.model)

    print(f"Processing {len(images)} image(s) ...")
    for img_path in images:
        out_name = f"{img_path.stem}{args.suffix}.png"
        remove_bg(img_path, out_dir / out_name, session=session)

    print(f"Done — {len(images)} image(s) saved to {out_dir}")


if __name__ == "__main__":
    main()
