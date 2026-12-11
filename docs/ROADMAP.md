# Roadmap

## P0 — Public baseline (0.1.x)

- MIT attribution and NOTICE.
- CI: syntax check and unit tests.
- CI workflow definition is ready in `docs/ci.yml`; activate it after granting
  the CLI token the `workflow` scope.
- Upstream sync procedure.
- Documented feature matrix.

## P1 — Infinite Canvas companion

- Gateway workflow JSON for the single sampler node.
- Upload mapping for 9 images + 3 videos + 3 audios.
- Progress and preview forwarding.
- End-to-end test from the canvas, not only from the terminal.

## P2 — Model residency

- Long-lived ABI worker with a JSON-line protocol.
- Reuse the loaded engine when checkpoint, LoRA and runtime are unchanged.
- Park or release VRAM when ComfyUI asks for memory.
- Target: at least 25% faster on the second consecutive generation,
  measured on 9 images + 3 videos.

## P3 — Runtime manager

- Version manifest with SHA-256 for Windows and Linux.
- Install, update, rollback and verify nodes.
- Never auto-update without an explicit user action.

## P4 — Mie-parity features

- H3 Image node.
- Ref2VA first/last frame locks.
- Persona Pack.
- Real progress events and live preview.

## P5 — Long-form ads

- Segment planner UI for 15/30/60 s.
- Overlap quality presets.
- Latent continuation between segments.
- Optional face/mouth post-process hook.

## Non-goals

- Vendoring Tela runtime binaries.
- Copying unlicensed code.
- Breaking node IDs used by existing workflows.
