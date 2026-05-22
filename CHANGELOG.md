# CHANGELOG

All notable changes to this project are documented here.
Format: `[YYYY-MM-DD] — Description`

---

## 2026-05-22 — Preparation pipeline complete

- Created DK_progress folder and 4-stage folder structure (01_raw, 02_jpeg, 03_cropped, video_output)
- Copied all 355 source photos from `~/Downloads/DK RAW/` → `01_raw/` (originals preserved)
- Installed `ffmpeg` and `exiftool` via Homebrew
- Wrote `prepare.py` — reads embedded EXIF dates via `sips`, converts HEIC→JPEG at 95% quality, sorts chronologically, renames to `XXXX_YYYY-MM-DD.jpg`, center-crops to portrait 2268×3024
- All 355 photos processed: `03_cropped/` is ready for video build
- Date range confirmed: 2025-12-05 → 2026-05-17 (5.5 months of progression)
- One file (`0355_<nil>.jpg`) has no EXIF date — needs manual review

## Handoff

**Completed:** Full preparation pipeline. 355 portrait-cropped JPEGs ready in `03_cropped/`.
**Blocked on:** Review `0355_<nil>.jpg` to determine if it belongs in the sequence.
**Next steps:** Build `build_video.py` — Ken Burns motion per frame, crossfade transitions, color grade, music, MP4 output optimized for iPad.
