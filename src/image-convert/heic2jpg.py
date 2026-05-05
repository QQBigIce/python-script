"""Convert all HEIC/HEIF images in a folder to JPG format."""

import argparse
import sys
from pathlib import Path

from PIL import Image
from pillow_heif import register_heif_opener

register_heif_opener()


def convert_heic_to_jpg(src_dir: str, dst_dir: str, quality: int = 95) -> None:
    src = Path(src_dir).resolve()
    dst = Path(dst_dir).resolve()
    if not src.is_dir():
        print(f"Source directory does not exist: {src}")
        sys.exit(1)

    dst.mkdir(parents=True, exist_ok=True)

    heic_files = sorted(src.glob("*.heic")) + sorted(src.glob("*.HEIC"))
    heic_files = list(dict.fromkeys(heic_files))  # deduplicate case-insensitive dupes

    if not heic_files:
        print("No HEIC files found in the source directory.")
        return

    for f in heic_files:
        jpg_path = dst / f"{f.stem}.jpg"
        try:
            img = Image.open(f)
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            img.save(jpg_path, "JPEG", quality=quality)
            print(f"[OK] {f.name} -> {jpg_path.name}")
        except Exception as e:
            print(f"[FAIL] {f.name}: {e}")

    print(f"\nDone. {len(heic_files)} file(s) processed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert HEIC images to JPG.")
    # parser.add_argument("src", help="Source folder containing HEIC files")
    # parser.add_argument("dst", help="Destination folder for JPG files")
    # parser.add_argument("-q", "--quality", type=int, default=95, help="JPG quality (1-100, default 95)")
    # args = parser.parse_args()

    src = r'D:\Users\hp\Pictures\安吉玩\安吉玩'
    dst = r'D:\Users\hp\Pictures\安吉玩\安吉玩\jpg'
    quality = 100

    # convert_heic_to_jpg(args.src, args.dst, args.quality)
    convert_heic_to_jpg(src, dst, quality)
