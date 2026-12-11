# Infinite Canvas companion

The canvas integration is a separate gateway plugin that submits this node set
through the local gateway. It is versioned in this repository so the UI and the
ComfyUI plugin stay in sync.

Layout in this repository:

```text
canvas/workflow-tela-studio/
  plugin.json
  gateway/index.js
  workflows/registry.json
  workflows/tela-studio.json
```

Mapping:

| Canvas field | Workflow input |
| --- | --- |
| prompt | sampler prompt |
| size.width / size.height | width / height |
| seconds | duration |
| images[0..8] | `参考图1` .. `参考图9` |
| videos[0..2] | `参考视频1` .. `参考视频3` |
| audios[0..2] | `参考音频1` .. `参考音频3` |
| telaStudioProfile | steps / sampler / LoRA |

Acceptance test: submit 9 images + 3 videos from the canvas, confirm the video
node renders the result in the canvas, and verify progress reporting.

## Install

The canvas plugin is not installed by `install.py`. Copy it into the local
gateway plugin directory and restart the gateway:

```powershell
Copy-Item -Recurse .\canvas\workflow-tela-studio `
  "$env:WUJIE_GATEWAY\data\plugins\workflow-tela-studio"
```

Then restart the gateway from the launcher (or
`POST http://127.0.0.1:8297/restart-gateway`).

## Verified on 2026-12-11

| Check | Result |
| --- | --- |
| Model appears in canvas | `H3 ( Tela Studio )` |
| Canvas T2VA | success, 2.333 s, video card rendered |
| Speed tier applied | 6 steps + Pika LoRA |
| 9 images + 3 videos | success through the same workflow, 640×1152 |
