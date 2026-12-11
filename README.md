# ComfyUI Tela Studio

An independently maintained **MiniMax-H3 / Tela** integration for ComfyUI.
It is derived from the MIT-licensed
[dsAI-Q/comfyui-h3-Tela](https://github.com/dsAI-Q/comfyui-h3-Tela) and aims to
combine the strengths of dsAI and Mie-Tela while tracking the official
[sfumato-ai/tela](https://github.com/sfumato-ai/tela) runtime.

> Version `0.1.0` is a clean MIT baseline: native H3 ABI, 9 reference images,
> 3 reference videos, 3 reference audios, H3 latent output/refinement, long-video
> segmentation and VRAM/RAM budgets. Tested against the latest Tela `v0.5.19`
> (ABI 5), including latent continuation. Mie-style model residency, runtime
> manager, H3 Image, Ref2VA frame locks, Persona Pack and live preview are
> planned as independent implementations.

## Why dsAI as the base

- MIT licensed, so derivative work and redistribution are allowed.
- Native H3 dynamic-library calls return image, audio, mp4 and a real
  `video_latent` in one pass.
- Native support for 9 images, 3 videos and 3 audios without patches.
- One sampler node covers T2VA / FL2VA / Ref2VA.
- Built-in long-video segmentation, overlap blending and memory caps.

Mie-Tela currently has **no LICENSE file**, which means all rights are reserved.
This project therefore does not copy its source code; features are implemented
independently from public behavior.

## Status

| Capability | Status |
| --- | --- |
| T2VA | Available |
| FL2VA first/last frame | Available |
| Ref2VA multi-reference | 9 images + 3 videos + 3 audios |
| `video_latent` output | Available |
| H3 latent refinement / continuation | Available with Tela 0.5.19+ |
| Long video 1–60 s, 2–16 segments | Available |
| Multi-LoRA stack, branch / fold | Available |
| VRAM / RAM budgets | Available |
| Native ABI, no mp4 round-trip | Available |
| Latest Tela v0.5.19 | Tested |
| Model residency | Available (0.3.0) |
| Runtime install / rollback | Planned |
| H3 Image, frame locks, Persona Pack | Planned |
| Infinite Canvas companion | Planned |

See [docs/ROADMAP.md](docs/ROADMAP.md).

## Install

```powershell
cd ComfyUI/custom_nodes
git clone https://github.com/Ouyangyouzi/ComfyUI-Tela-Studio.git
cd ComfyUI-Tela-Studio
python install.py
```

The first run downloads the official Tela runtime (~600 MB). Offline install:
place `tela-windows-x86_64.zip` next to `install.py` and run `python install.py`.
Run `python scripts/check-runtime.ps1` to verify version, ABI and latent support.

## Upstream sync

```powershell
git remote add upstream https://github.com/dsAI-Q/comfyui-h3-Tela.git
.\scripts\sync-upstream.ps1
```

See [docs/UPSTREAM.md](docs/UPSTREAM.md) for merge rules and runtime upgrades.

## License

MIT. Original copyright (c) 2026 dsAI-Q; modifications (c) 2026 Ouyangyouzi.
See `LICENSE` and `NOTICE.md`.
