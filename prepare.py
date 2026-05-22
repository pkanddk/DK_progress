#!/usr/bin/env python3
"""
DK Pregnancy Progress — Preparation Pipeline
Converts HEIC → JPEG, sorts by EXIF date, center-crops to portrait 3:4
"""

import os
import subprocess
import shutil
from pathlib import Path

RAW_DIR      = Path(__file__).parent / "01_raw"
JPEG_DIR     = Path(__file__).parent / "02_jpeg"
CROPPED_DIR  = Path(__file__).parent / "03_cropped"

# Portrait crop: from 4032x3024 landscape, take centered 2268x3024 (3:4)
CROP_HEIGHT = 3024
CROP_WIDTH  = 2268
JPEG_QUALITY = 95


def get_exif_date(filepath: Path) -> str:
    """Return EXIF creation date as sortable string using sips, fallback to filename."""
    try:
        result = subprocess.run(
            ["sips", "-g", "creation", str(filepath)],
            capture_output=True, text=True, timeout=5
        )
        for line in result.stdout.splitlines():
            if "creation:" in line:
                return line.split("creation:")[-1].strip()  # 2025:12:05 12:45:02
    except Exception:
        pass
    # fallback: sort to end of timeline (likely not a pregnancy photo)
    return "9999:99:99 99:99:99"


def convert_to_jpeg(src: Path, dst: Path) -> bool:
    """Convert any format to JPEG using sips."""
    result = subprocess.run(
        ["sips", "-s", "format", "jpeg",
         "-s", "formatOptions", str(JPEG_QUALITY),
         str(src), "--out", str(dst)],
        capture_output=True, text=True
    )
    return result.returncode == 0


def center_crop_portrait(src: Path, dst: Path) -> bool:
    """Center-crop to portrait 3:4 using sips."""
    result = subprocess.run(
        ["sips", "-c", str(CROP_HEIGHT), str(CROP_WIDTH), str(src), "--out", str(dst)],
        capture_output=True, text=True
    )
    return result.returncode == 0


def main():
    raw_files = sorted([
        f for f in RAW_DIR.iterdir()
        if f.suffix.upper() in {".HEIC", ".JPEG", ".JPG", ".PNG"}
    ])
    print(f"Found {len(raw_files)} photos in 01_raw")

    # Step 1: Read EXIF dates and sort
    print("\nReading EXIF dates...")
    dated = []
    for f in raw_files:
        date_str = get_exif_date(f)
        dated.append((date_str, f))
        print(f"  {f.name:40s} → {date_str}")

    dated.sort(key=lambda x: x[0])
    print(f"\nSorted {len(dated)} photos chronologically")
    print(f"  First: {dated[0][0]}  ({dated[0][1].name})")
    print(f"  Last:  {dated[-1][0]}  ({dated[-1][1].name})")

    # Step 2: Convert to JPEG
    print("\nConverting to JPEG...")
    jpeg_paths = []
    for i, (date_str, src) in enumerate(dated, 1):
        date_clean = date_str[:10].replace(":", "-")  # 2025-12-05
        dst_name = f"{i:04d}_{date_clean}.jpg"
        dst = JPEG_DIR / dst_name
        if dst.exists():
            print(f"  [{i:04d}] skip (exists) {dst_name}")
        else:
            ok = convert_to_jpeg(src, dst)
            status = "ok" if ok else "FAILED"
            print(f"  [{i:04d}] {status} {dst_name}")
        jpeg_paths.append(dst)

    # Step 3: Center-crop to portrait
    print("\nCenter-cropping to portrait 3:4...")
    for i, src in enumerate(jpeg_paths, 1):
        dst = CROPPED_DIR / src.name
        if dst.exists():
            print(f"  [{i:04d}] skip (exists) {src.name}")
            continue
        ok = center_crop_portrait(src, dst)
        status = "ok" if ok else "FAILED"
        print(f"  [{i:04d}] {status} {src.name}")

    total = len(list(CROPPED_DIR.glob("*.jpg")))
    print(f"\nDone. {total} portrait-cropped JPEGs ready in 03_cropped/")
    print("Next step: run build_video.py")


if __name__ == "__main__":
    main()
