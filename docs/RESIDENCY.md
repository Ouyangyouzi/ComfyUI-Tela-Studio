# Model residency

`resident_worker.py` keeps the H3 engine loaded between ComfyUI jobs. The
first job starts the worker and loads the checkpoint, text encoder, VAEs and
LoRAs. Later jobs with the same options reuse the engine directly.

## Measured

Test: 640×1152, 2.333 s, 6 steps, Pika LoRA, Tela 0.5.19.

| Run | Wall time | Task time | Engine |
| --- | --- | --- | --- |
| Cold | 57.7 s | 55.2 s | `open` + `dit_load` |
| Warm | 48.3 s | 47.4 s | `reuse`, all caches hit |

The warm run saves about 7.8 s (14%) on a short clip. The saving is mostly
fixed startup cost, so longer clips keep the same absolute saving.

## Release rules

The worker is released when:

- ComfyUI calls `model_management.free_memory` with at least 512 MB while
  Tela is not in its own preparation phase;
- ComfyUI unloads all models from the UI (`/free`);
- ComfyUI exits;
- `TELA_STUDIO_RESIDENCY=0` is set, which disables residency entirely.

Tela's own `free_comfy_memory()` call before a job sets an internal
`_PREPARING` flag, so `unload_all_models()` does not evict the resident
worker.

## Inspect

The worker log is written to `%TEMP%\tela-studio-resident.log`. A warm job
prints:

```text
[tela-studio] engine=reuse size=640x1152 frames=53
cache prompt=hit sheet=hit guide=hit sound=hit
```

A cold job prints `engine=open` and `dit_load ...`.

## Caveats

- The worker holds roughly 6 GB host RAM and the configured VRAM budget.
- Changing the checkpoint, LoRA, VAE or runtime calls `h3_set reset`; weights
  may be reloaded even though the process stays alive.
- If another ComfyUI workflow needs the VRAM, the worker is closed and the
  next Tela job pays the cold-start cost again.
