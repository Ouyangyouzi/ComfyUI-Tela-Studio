# Infinite Canvas companion

The canvas integration is a separate gateway plugin that submits this node set
through the local gateway. It is versioned in this repository so the UI and the
ComfyUI plugin stay in sync.

Planned layout:

```text
canvas/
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
| images[0..8] | reference images 1..9 |
| videos[0..2] | reference videos 1..3 |
| audios[0..2] | reference audios 1..3 |
| telaProfile | steps / sampler / LoRA |

Acceptance test: submit 9 images + 3 videos from the canvas, confirm the video
node renders the result in the canvas, and verify progress reporting.
