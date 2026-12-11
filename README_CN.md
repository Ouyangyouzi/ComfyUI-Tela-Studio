# ComfyUI Tela Studio

独立维护的 **MiniMax-H3 / Tela** ComfyUI 集成。基于 MIT 许可的
[dsAI-Q/comfyui-h3-Tela](https://github.com/dsAI-Q/comfyui-h3-Tela)，
目标是把 dsAI 与 Mie-Tela 各自的优点合并到一个可持续维护的项目里，
并跟随 [sfumato-ai/tela](https://github.com/sfumato-ai/tela) 官方运行时升级。

> 当前版本 `0.1.0` 是干净的 MIT 基线：保留 dsAI 的原生 ABI、9 图 + 3 视频 +
> 3 音频、H3 latent 输出/二采、长视频分段和显存/内存预算。已按 Tela 最新版
> `v0.5.19`（ABI 5）验证，H3 latent 续写可用。Mie-Tela 风格的模型常驻、
> 运行时管理器、H3 Image、Ref2VA 帧锁、Persona Pack 和实时预览会在后续版本
> 中独立实现。

## 为什么以 dsAI 为底座

- dsAI 使用 MIT 许可，可以合法派生、修改和再发布。
- 原生调用 H3 动态库，一次输出画面、音频、mp4 和真实 `video_latent`。
- 原生支持 9 张参考图、3 段参考视频、3 段参考音频，不需要额外补丁。
- 单个采样节点覆盖 T2VA / FL2VA / Ref2VA，接线简单。
- 内置长视频分段、重叠混合、窗口锚点和内存上限。

Mie-Tela 目前**没有 LICENSE 文件**，默认保留所有权利。因此本项目不复制它的
源码，只参考其公开功能设计，独立实现同等能力。

## 已具备

| 能力 | 状态 |
| --- | --- |
| 文生视频 T2VA | 可用 |
| 首尾帧 FL2VA | 可用 |
| 多模态参考 Ref2VA | 9 图 + 3 视频 + 3 音频 |
| H3 `video_latent` 输出 | 可用 |
| H3 Latent 二采 / 续写 | 可用（需要 Tela 0.5.19+） |
| 长视频 1–60 秒、2–16 段 | 可用 |
| 多 LoRA 栈、branch / fold | 可用 |
| 显存 / 内存预算 | 可用 |
| 原生 ABI，无 mp4 回解码 | 可用 |
| Tela 最新版 v0.5.19 支持 | 已测试 |
| 模型常驻 | 可用（0.3.0） |
| 运行时安装 / 回滚 | 规划中 |
| H3 Image、帧锁、Persona Pack | 规划中 |
| 无界画布伴侣插件 | 规划中 |

详细计划见 [docs/ROADMAP.md](docs/ROADMAP.md)。

## 安装

```powershell
cd ComfyUI/custom_nodes
git clone https://github.com/Ouyangyouzi/ComfyUI-Tela-Studio.git
cd ComfyUI-Tela-Studio
python install.py
```

首次运行会自动下载官方 Tela 运行时（约 600 MB）。也可以把官方
`tela-windows-x86_64.zip` 放到插件根目录后运行 `python install.py` 离线安装。
安装后运行 `python scripts/check-runtime.ps1` 可确认版本、ABI 和 latent 支持。

模型放到 ComfyUI 的 `models/`：

- `diffusion_models/`：H3 视频 checkpoint（ref2va / fl2va）
- `text_encoders/`：`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`（推荐）
  或官方 BF16；Tela 原生 ABI 不接受 convrot-256 int8 的 `embed_tokens`
- `vae/`：`minimax_h3_video_vae_int8_convrot.safetensors`、`minimax_h3_audio_vae_fp32.safetensors`
- `loras/`：可选的加速 / 人物 / 风格 LoRA

## 与上游同步

```powershell
git remote add upstream https://github.com/dsAI-Q/comfyui-h3-Tela.git
.\scripts\sync-upstream.ps1
```

同步策略、冲突处理和 Tela 运行时升级流程见 [docs/UPSTREAM.md](docs/UPSTREAM.md)。

## 许可

MIT。原始版权归 dsAI-Q，修改部分归 Ouyangyouzi。详见 `LICENSE` 与 `NOTICE.md`。
