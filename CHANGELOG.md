# Changelog

## 0.3.0 — 2026-12-11

- Added model residency: a long-lived `resident_worker.py` keeps the H3 engine
  loaded between jobs and reuses it when the engine options are unchanged.
- ComfyUI can reclaim the worker through `model_management.free_memory`;
  Tela's own pre-run cleanup is excluded so it does not evict the worker.
- Resident budget and `H3_HOST_*` limits are reused for the next job.
- Measured on 640×1152 / 2.333 s / 6-step Pika: 55.2 s cold, 47.4 s warm
  (~14% faster); the second run logs `cache prompt=hit sheet=hit guide=hit`.
- Set `TELA_STUDIO_RESIDENCY=0` to disable residency.

## 0.2.0 — 2026-12-11

- Added the Infinite Canvas companion plugin
  `canvas/workflow-tela-studio` with the model label `H3 ( Tela Studio )`.
- Maps 9 images, 3 videos and 3 audios to `参考图1..9`, `参考视频1..3` and
  `参考音频1..3`; supports text, first/last frame and reference modes.
- Speed tiers: `Pika 6步` and `标准 8步`.
- Gateway: added a `loader: "video"` binding that links `LoadVideo` directly
  to VIDEO inputs, and raised standalone audio references from 2 to 3.
- Verified from the canvas: model listed, T2VA generation completed and the
  video card rendered with a playable blob.
- Verified the same workflow with 9 images + 3 videos through `/v1/videos`
  (640×1152, 56 frames, 24 fps, 2.333 s).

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
