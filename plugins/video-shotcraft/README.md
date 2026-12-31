<div align="center">

<img src="./assets/logo-approved.png" width="92" height="92" alt="video-shotcraft logo">

# Video Shotcraft

**一句话提示词 → 前置完整剪辑脚本 → 124 张动效配方卡 + FFmpeg/Remotion 双引擎自动成片**

*产品宣传片 · AI 混合短片 · 口播精剪包装 · 剪映草稿交接 — 确定性、可审阅、可断点续跑。*

[![License](https://img.shields.io/badge/License-Apache%202.0-285444)](LICENSE)
[![Cards](https://img.shields.io/badge/Shot%20Cards-124%20%2F%20150%20styles-d3923c)](docs/shot-prompts.md)
[![Engines](https://img.shields.io/badge/Engines-FFmpeg%20%2B%20Remotion-1f6feb)](#双引擎与前置脚本机制)
[![Hosts](https://img.shields.io/badge/Hosts-Codex%20%7C%20ZCode%20%7C%20Claude%20%7C%20Kimi%20%7C%20DSH-0969da)](#安装)

**简体中文** · [English](README.en.md)

[一句话开拍](#一句话开拍) ·
[124 卡动效图鉴](docs/shot-prompts.md) ·
[官方宣传片](assets/promo/video-shotcraft-promo.mp4) ·
[双引擎与脚本机制](#双引擎与前置脚本机制) ·
[生态协同](#生态协同) ·
[安装](#安装)

---

<img src="./assets/readme/promo-preview.gif" width="88%" alt="Video Shotcraft 官方 5 镜宣传片预览：brand-ink-open → spotlight-hero-card → card-stack → axis-rescale-shock → outro-group-photo-launch">

<br>

<sub>▲ 上图由本插件自身通过 <code>compile-script → quote → run</code> 真实渲染产出（<a href="assets/promo/video-shotcraft-promo.mp4">观看完整 1080p/720p 成片 MP4</a> · <a href="assets/promo/spec.json">查看脚本规格</a>）</sub>

<br>

<img src="./assets/readme/shot-strip.png" width="100%" alt="5 镜联排关键帧：开场压印、聚光灯推近、扇面卡堆、活体数据爆表、发布会合影收场">

</div>

---

## 为什么做 Video Shotcraft？

传统 AI 视频生成一遇到**软件界面、精准文字、数据图表**就容易糊掉或变形；而纯代码渲染（如原生 Remotion 工程）又要求每次手写大量 TSX，一旦报错就卡死。

**Video Shotcraft 把两条路合二为一**：
1. **先出脚本，再动刀**：任何剪辑动作开始前，先根据你的提示词编译出一份完整的确定性剪辑脚本（`VideoPlan v1.2.0`），锁定全片配色、节奏、BGM、每镜卡片与预算。
2. **150 种动效免手写 TSX**：内置 **124 张动效配方卡 / 150 个样式**的 JSON Props 注入层（支持 `ClipCard` 无缝嵌入实拍或 AI 视频），一句话即可直接调用。
3. **不重跑、不翻车、可交接**：支持内容寻址分段缓存（改一句文案只重渲那一镜）、`rough` 短样确认、14 项硬门禁质检，成片后可直接在 **Motion Workbench** 可视化微调或导出给 **剪映草稿**。

---

## 一句话开拍

安装后无需记复杂命令，直接在对话里说出你想做的视频（更多现成提示词见 **[📘 124 张卡 / 150 式提示词大全](docs/shot-prompts.md)**）：

| 你对 AI 说 | 插件自动完成的事 |
|---|---|
| `用 brand-ink-open 开场，再用 spotlight-hero-card 和 card-stack 给我的产品做一个 15 秒宣传片` | 按 `promo-energy-arc` 骨架编译前置剪辑脚本 → `quote` 报价 → 渲 `rough` 短样 → 确认后出成片 + Workbench |
| `把这个口播录音和录屏做个精剪，关键句插入 chart-live-moves 数据卡片` | 联动 `volcengine-design` ASR 词级时间轴 → 切去气口 → 在关键词锚点自动触发 Remotion 数据动效 |
| `用 minimax-design 生成的 3 段产品视频，用 quad-split-parallel-scenes 拼成高能转场片` | 通过 `ClipCard` 交叉淡化循环包装 AI 视频 → 统一画幅与混音 → 14 项媒体硬门禁校验交付 |
| `把刚才那条成片导出成剪映草稿，我要自己调字幕` | 自动渲染干净无字幕 `plate.mp4` 底片 → 生成 `jianying-job/v2` 交接给 `jianying-draft` |

---

## 10 大类 124 卡 / 150 式动效图鉴

所有动效源自 [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)（Apache-2.0），已全部完成本地索引与 JSON Props 适配。点击分类直接查看**每张卡的提示词示例与 JSON 片段**：

| 分类 | 卡片 / 样式数 | 代表动效卡 | 适用场景 | 提示词直达 |
|---|:---:|---|---|---|
| **Opening & Brand** | 11 卡 / 11 式 | `brand-ink-open` · `spotlight-hero-card` · `crane-rise-reveal` | 品牌字标压印、聚光灯立传、航拍俯冲 | [查看开场提示词](docs/shot-prompts.md#opening) |
| **Typography** | 22 卡 / 25 式 | `blur-slide` · `brace-expand` · `countdown-arc-scatter` | 标题揭示、花括号展开、数字仪表盘倒计时 | [查看文字提示词](docs/shot-prompts.md#typography) |
| **UI Entrance** | 21 卡 / 22 式 | `card-stack` · `deck-deal-flyin` · `clipcard-looping` | 卡片扇面展开、发牌飞入、视频卡片循环 | [查看界面提示词](docs/shot-prompts.md#ui-entrance) |
| **Camera** | 10 卡 / 13 式 | `cursor-flyover` · `crash-zoom-punch` · `exploded-view` | 光标巡航指点、一拍急推、3D 空间炸开 | [查看运镜提示词](docs/shot-prompts.md#camera) |
| **Data** | 5 卡 / 9 式 | `chart-live-moves` · `before-after-slider-scrub` | 坐标轴爆表重标、点阵重组、前后对比拉杆 | [查看数据提示词](docs/shot-prompts.md#data) |
| **Interaction** | 11 卡 / 13 式 | `type-and-filter` · `autolayout-gap-dial` | 真实打字筛选、参数拨盘驱动布局 | [查看交互提示词](docs/shot-prompts.md#interaction) |
| **Transitions** | 15 卡 / 19 式 | `card-flock-tumble` · `circle-match-iris` · `whip-pan` | 扑克翻飞爆炸、圆心匹配切、甩镜急刹 | [查看转场提示词](docs/shot-prompts.md#transition) |
| **Rhythm** | 8 卡 / 8 式 | `paparazzi-flash` · `beat-step-list-theme-cycle` | 快门连闪定格、三通道音乐卡拍器 | [查看节奏提示词](docs/shot-prompts.md#rhythm) |
| **Effects** | 15 卡 / 23 式 | `brand-frame-snap` · `aurora-bloom-bg-flip` | 品牌画框硬翻色、极光暗场反转 | [查看光影提示词](docs/shot-prompts.md#effects) |
| **Outro** | 6 卡 / 7 式 | `outro-group-photo-launch` · `input-morph-assemble` | 发布会全员合影、对话框变形收束成 Logo | [查看收场提示词](docs/shot-prompts.md#outro) |

> 本地随时可用 CLI 检索：`node bin/video-shotcraft cards list --category opening` 或 `node bin/video-shotcraft cards inspect brand-ink-open`。

---

## 双引擎与前置脚本机制

```text
用户提示词 + 本地/上游素材
        │
        ▼  [1. 前置剪辑脚本编译]
  compile-script ──► VideoPlan v1.2.0 (themeTokens + clips + audioRole 唯一性校验)
        │
        ▼  [2. 免费报价与短样审批]
  quote --stage rough ──► approval.json (绑定 planHash + editHash)
        │
        ▼  [3. 双引擎内容寻址渲染]
  ├── engine: "ffmpeg"   ──► 本地零依赖极速粗剪、口播切片、混音终混
  └── engine: "remotion" ──► 用户级沙箱 (~/.partme/shotcraft-runtime) + 本机 Chrome
        │
        ▼  [4. 14 硬门禁 + 8 语义门禁 + 多端交付]
  evaluate & accept ──► 成片 MP4 + workbench.ts (工作台) + jianying-job/v2 (剪映)
```

### 为什么不轻易“跳过脚本”？
- **防翻车**：`validate-plan` 在渲染第 1 帧前拦截未知卡片、越界素材路径、以及多条 `music` 主配乐打架（`audioRole` 冲突）。
- **省时间**：每个片段按参数计算 `segmentKey` 哈希，后续只改某一句字幕或配色时，其余已渲染片段 100% 命中缓存秒过。
- **不臃肿**：插件包本体仅数 MB（不含 `node_modules` 与大体积示例图）；纯 FFmpeg 剪辑零 npm 依赖，仅在首次使用 Remotion 动效卡时运行一次 `bootstrap` 按需初始化沙箱并复用本机浏览器。

---

## 生态协同（Full AIGC Plugins）

本插件是 [Full AIGC Plugins](https://github.com/partme-ai/full-aigc-plugins) 的成片总装中心，天然对接兄弟插件：
- **配音与口播时间轴**：消费 `volcengine-design` 豆包 TTS 与词级 ASR（`words.jsonl`），在说话关键词处自动触发动效卡。
- **AI 视频与 3D 素材**：消费 `minimax-design` / `dreamina-design` / `image-factory` / `blender-design` 产出的带回执素材，通过 `ClipCard` 无缝嵌入动效模板。
- **专业剪辑精修**：通过 `export-jianying` 一键导出 `jianying-job/v2`，交给 `jianying-draft`（Rust 单栈）生成跨平台可编辑剪映草稿。

---

## 多平台 AI 配音（默认关闭，凭据走环境变量）

插件内置 **10 家国内外主流语音合成（TTS）适配器**（零额外 npm 依赖，**默认不启用**，仅在显式调用 `tts synthesize` 且本地已配置对应环境变量时触发；不会把任何密钥写入仓库或台账）：

| 区域 | 平台 ID | 服务商 / 默认模型 | 需要配置的环境变量 |
|---|---|---|---|
| 国内 | `bailian` | 阿里云百炼 `qwen3-tts-flash`（Cherry 等） | `export DASHSCOPE_API_KEY="sk-..."` |
| 国内 | `volcengine` | 火山引擎 / 豆包语音合成 | `export VOLCENGINE_APPID="..." VOLCENGINE_ACCESS_TOKEN="..."` |
| 国内 | `mimo` | 小米 MiMo-TTS `mimo-v2.5-tts` | `export MIMO_API_KEY="..."` |
| 国内 | `minimax` | MiniMax 语音合成 `speech-02-hd` | `export MINIMAX_API_KEY="..."`（可选 `MINIMAX_GROUP_ID`） |
| 国内 | `xfyun` | 讯飞语音合成 WebAPI | `export XFYUN_APPID="..." XFYUN_API_KEY="..." XFYUN_API_SECRET="..."` |
| 国内 | `qianfan` | 百度千帆语音合成 | `export QIANFAN_API_KEY="bce-v3/..."` |
| 国外 | `openai` | OpenAI Audio Speech `gpt-4o-mini-tts` | `export OPENAI_API_KEY="sk-..."`（可选 `OPENAI_BASE_URL`） |
| 国外 | `elevenlabs` | ElevenLabs `eleven_multilingual_v2` | `export ELEVENLABS_API_KEY="..."` |
| 国外 | `azure` | Microsoft Azure AI Speech | `export AZURE_SPEECH_KEY="..." AZURE_SPEECH_REGION="eastasia"` |
| 国外 | `google` | Google Cloud Text-to-Speech | `export GOOGLE_TTS_API_KEY="AIza..."` |

```bash
# 查看当前环境哪些 TTS 平台已就绪（只返回 true/false，不打印密钥）
node bin/video-shotcraft tts providers

# 使用已配置的平台合成旁白（未配环境变量会直接报错并提示 export 命令）
node bin/video-shotcraft tts synthesize --provider bailian --text "一句提示词，开启 Video Shotcraft。" --out voice.wav
```

---

## 安装与快速上手

### 安装

```bash
# Codex
codex plugin marketplace add partme-ai/full-aigc-plugins
codex plugin add video-shotcraft@full-aigc-plugins
```

### CLI 常用命令

```bash
node bin/video-shotcraft probe                                  # 环境与沙箱状态探测
node bin/video-shotcraft bootstrap                              # 首次使用 Remotion 动效卡时初始化沙箱
node bin/video-shotcraft cards list                             # 列出全部 124 张动效卡
node bin/video-shotcraft cards inspect brand-ink-open           # 查看单卡参数 Schema 与节奏命门
node bin/video-shotcraft compile-script spec.json --out plan.json
node bin/video-shotcraft validate-plan plan.json
node bin/video-shotcraft quote plan.json --stage rough
node bin/video-shotcraft run plan.json --stage rough --approval rough-approval.json
node bin/video-shotcraft export-jianying plan.json.job.json plan.json --out jianying-job.json
```

### 开发与验证

```bash
node --test tests/*.test.mjs
python3 -m pytest tests/test_skill_vendor.py
```

---

## 许可证与致谢

- **代码与文档**：[Apache-2.0](LICENSE)。
- **上游致谢**：124 张动效配方卡、组件库与 Workbench 源自 [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)（Apache-2.0）；拉片与审阅技能源自 [eternityspring/reelbench-skills](https://github.com/eternityspring/reelbench-skills)（Apache-2.0）；视觉评审 Rubric 灵感源自 `achimala/dream-loop`（MIT）。详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
- **Remotion 渲染引擎许可**：仅在使用 Remotion 动效引擎时涉及 [Remotion License](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)（个人与 ≤3 人小团队免费，4 人及以上公司商业使用需确认官方许可）。
