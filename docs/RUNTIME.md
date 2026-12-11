# Tela runtime support

## Tested version

| Item | Value |
| --- | --- |
| Latest official release | `v0.5.19` |
| H3 ABI | 5 |
| Windows build used for testing | `tela-windows-x86_64-cu134.zip` |
| SHA-256 | `1c328d872eb660052d00bacc461a8aa99a33a66af8dccd65aa86fc667d748f50` |
| Linux build | supported through the official release archives |

The machine-readable copy is `runtime_manifest.json`.

## Version policy

- `install.py` and `runtime.py` resolve `releases/latest`, so a fresh install
  always gets the newest official runtime.
- The activated runtime is recorded in `.runtime/active.json` with version and
  ABI, so upgrades can be audited and rolled back.
- Runtimes are never committed to this repository.
- Every release of this plugin records the tested Tela version in
  `CHANGELOG.md` and `runtime_manifest.json`.

## Feature gates

| Feature | Minimum runtime |
| --- | --- |
| Multi reference video | `v0.5.1` (ABI 4+) |
| Multi reference audio | `v0.5.8` (ABI 5) |
| H3 latent output | `v0.5.8` (ABI 5) |
| H3 latent canvas / continuation | `v0.5.19` |
| H3 Image | `v0.5.19` |

`backend.supports_latent_canvas()` probes the binary for the `--canvas` +
`latent.safetensors` markers, so older runtimes fail with a clear message
instead of producing a broken render.

## Text encoder compatibility

Tela's native ABI rejects ComfyUI convrot-256 INT8 rotations in
`embed_tokens`. Use one of:

- `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (tested)
- an official BF16 text encoder
- another canonical Tela W4A8 / NVFP4 checkpoint

`qwen3vl_8b_int8_convrot.safetensors` fails with:
`text_encoder: embed_tokens uses unsupported ComfyUI convrot-256 int8 rotation`.

## Upgrade

```powershell
python install.py --update
python scripts/check-runtime.ps1
```

After upgrading:

1. Confirm `sfumato tela 0.5.19 (abi v5)` or newer.
2. Run a 9-image + 3-video smoke test.
3. Keep the previous runtime directory until the test passes.

## Rollback

The previous runtime stays under `.runtime/tela-<version>/`. Restore
`.runtime/active.json` to the previous entry, or run `install.py` with the
older archive placed next to it.
