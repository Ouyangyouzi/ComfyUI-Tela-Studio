# Changelog

## 0.1.1 — 2026-12-11

- Fixed `ffmpeg` discovery for Tela 0.5.19, whose archive no longer ships
  `ffmpeg.exe` in `bin/`. The plugin now checks `TELA_FFMPEG`, the runtime
  `bin/`, `imageio-ffmpeg` and `PATH`.
- Added an `ffmpeg -i` fallback when `ffprobe` is unavailable, covering
  reference-video size, FPS, frame count, audio presence and sample rate.
- Verified T2VA and Ref2VA (image + video reference) on Tela 0.5.19.

## 0.1.0 — 2026-12-11

- Initial public baseline derived from `dsAI-Q/comfyui-h3-Tela` 0.3.5 (MIT).
- Preserved native H3 ABI, 9 images + 3 videos + 3 audios, H3 latent I/O,
  long-video segmentation and VRAM/RAM budgets.
- Added project attribution, upstream sync documentation, roadmap and CI.
