# SYSTEM.md

A living document describing the architecture, data flow, and components of this project.

---

## Project Overview

Cinematic pregnancy progression video of Denise (DK), built from 355 iPhone photos spanning December 5, 2025 → May 17, 2026. Final output plays on iPad. Goal: feels like a real video, not a slideshow.

## Pipeline Architecture

```
01_raw/          ← original files, never modify
    ↓ prepare.py
02_jpeg/         ← HEIC→JPEG 95% quality, date-sorted, named 0001_YYYY-MM-DD.jpg
    ↓ prepare.py (center crop)
03_cropped/      ← portrait 2268×3024 (3:4), cinematic-ready
    ↓ build_video.py (not yet built)
video_output/    ← final .mp4 for iPad
```

## Source Material

- 355 photos: 350 HEIC (iPhone), 2 JPEG, 3 PNG
- Resolution: 4032×3024 source → 2268×3024 cropped (portrait 3:4)
- Date range: 2025-12-05 to 2026-05-17 (~5.5 months)
- Sorted chronologically by embedded EXIF creation date via `sips`

## Video Build Plan (build_video.py)

- Tool: `ffmpeg` (installed via brew)
- Each frame: ~2–3s with Ken Burns zoom/pan motion (makes stills feel alive)
- Transitions: smooth crossfade between frames
- Color grade: uniform pass across all frames for cinematic consistency
- Overlay: optional week/date progression text
- Output: H.264 MP4, portrait orientation, iPad-optimized resolution (1080×1440 or 2160×2880)
- Music: to be added (user selects track)

## Key Dependencies

- `sips` — built-in macOS, used for HEIC→JPEG conversion and EXIF date reading
- `ffmpeg` — video assembly, Ken Burns effects, transitions, encoding
- Python 3.9.6 — orchestration scripts

## Known Constraints

- File `0355_<nil>.jpg` has no EXIF date — sorted to end of sequence (likely not a pregnancy photo; review before video build)
- Color correction deferred to video pipeline — do not modify 03_cropped/ files individually
- 01_raw/ is the source of truth — never delete or modify
