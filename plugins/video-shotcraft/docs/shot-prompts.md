# 124 张动效配方卡 / 150 式可视化图鉴与提示词指南

> **怎么用最省力**：先在各分类顶部的「一眼视觉选型表」里按画面挑出你要的镜头，再复制下方对应提示词即可。`video-shotcraft` 会先编译出确定性的 `VideoPlan` 前置剪辑脚本，经你确认后再调用 Remotion / FFmpeg 双引擎渲染成片。

---

## 三套即用整片公式（直接整段复制开拍）

| 成片目标 | 时长 | 推荐镜头串（开场 → 主体 → 高潮/收场） | 直接复制这句话对 AI 说 |
|---|:---:|---|---|
| **极简产品宣传片** | `15s` | `brand-ink-open` → `spotlight-hero-card` → `card-stack` | `用 brand-ink-open 开场，再用 spotlight-hero-card 聚焦核心功能，最后用 card-stack 展示 7 个特色模块，给【产品名】做一条 15 秒宣传片。` |
| **数据与增长发布片** | `25s` | `crane-rise-reveal` → `cursor-flyover` → `axis-rescale-shock` → `outro-group-photo-launch` | `用 crane-rise-reveal 从控制台单行拉起开场，接 cursor-flyover 巡航四个功能区，用 axis-rescale-shock 演活增长爆表，最后 outro-group-photo-launch 合影收尾。` |
| **高能品牌快剪** | `20s` | `text-as-mask` → `beat-step-list-theme-cycle` → `card-flock-tumble` → `input-morph-assemble` | `用 text-as-mask 大字透出界面开场，接 beat-step-list-theme-cycle 踩鼓点切换气质词，然后 card-flock-tumble 翻飞爆裂出 Slogan，最后 input-morph-assemble 收束成 Logo。` |

---

## 10 大功能分类直达

| 分类 | 卡 / 式 | 解决什么问题 |
|---|:---:|---|
| [**Opening & Brand（品牌开场）**](#opening) | 11 卡 / 11 式 | 负责前 3–6 秒定下视觉基调与第一印象：先立品牌名号，或用聚光/拉升/遮罩把观众拉进产品世界。 |
| [**Typography（文字演绎）**](#typography) | 22 卡 / 25 式 | 用于口号、主张、核心数字或步骤字幕的独立字卡演绎，兼具呼吸位与视觉记忆点。 |
| [**UI Entrance（界面入场）**](#ui-entrance) | 21 卡 / 22 式 | 让产品截图、卡片墙、集成图谱或列表面板以符合真实物理与空间关系的方式登场。 |
| [**Camera（2.5D / 3D 运镜）**](#camera) | 10 卡 / 13 式 | 在单一页面或 3D 舞台内通过俯冲、巡航、斜掠与环绕，替代枯燥的多段平切。 |
| [**Data（活体数据图表）**](#data) | 5 卡 / 9 式 | 把增长、实时监控、用户构成与前后对比变成“有剧情的图表”或可拖拽对比滑块。 |
| [**Interaction（交互因果）**](#interaction) | 11 卡 / 13 式 | 用打字筛选、拨盘调参、点击切换与语音输入等真实 UI 因果，演活“产品怎么工作”。 |
| [**Transitions（转场切镜）**](#transition) | 15 卡 / 19 式 | 在两段场景之间通过形状匹配、百叶窗、整屏顶推或翻飞坍缩完成叙事换挡。 |
| [**Rhythm（节拍硬切）**](#rhythm) | 8 卡 / 8 式 | 卡准音乐鼓点的高密度连闪、色块拍点轮播与速度斜坡，制造全片情绪峰值。 |
| [**Light & Emphasis（光影与强调）**](#effects) | 15 卡 / 23 式 | 为画面加装品牌画框、扫光、聚光唤醒、暗场反转与 HUD 锁定等质感包装层。 |
| [**Outro（发布会收场）**](#outro) | 6 卡 / 7 式 | 收束全片，把界面要素、颗粒或对话框坍缩成简洁有力的品牌 Logo 与 CTA 落版。 |

---

<a id="opening"></a>
## Opening & Brand（品牌开场）

> 负责前 3–6 秒定下视觉基调与第一印象：先立品牌名号，或用聚光/拉升/遮罩把观众拉进产品世界。（共 **11 张卡 / 11 个样式**）

### opening 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`brand-ink-open`](#style-brand-ink-open) | <img src="../assets/card-previews/brand-ink-open.jpg" width="440" alt="brand-ink-open 4格过程预览"> | **浅米纸墨 · 极简字标**<br>先立名号再进产品，安静有质感，落定后完整静止 1 秒 | `3.5s`<br>低 |
| [`crane-rise-reveal`](#style-crane-rise-reveal) | <img src="../assets/card-previews/crane-rise-reveal.jpg" width="440" alt="crane-rise-reveal 4格过程预览"> | **浅灰面板 · 细节→全局**<br>先看一行真实指标特写，升降臂拉起露出整面控制台 | `5.5s`<br>中高 |
| [`dataviz-landscape-open`](#style-dataviz-landscape-open) | <img src="../assets/card-previews/dataviz-landscape-open.jpg" width="440" alt="dataviz-landscape-open 4格过程预览"> | **暗绿夜幕 · 数据地景**<br>宏观抽象开场，多条发光数据流汇入主干线，配一句产品主张 | `5.0s`<br>低开缓升 |
| [`fracture`](#style-fracture) | <img src="../assets/card-previews/fracture.jpg" width="440" alt="fracture 4格过程预览"> | **深蓝夜场 · 3D 碎裂聚合**<br>开场炸裂感：5×5 碎片聚成产品海报后再次旋转飞散，卡重音 BGM | `5.2s`<br>高 |
| [`icon-field-colorize`](#style-icon-field-colorize) | <img src="../assets/card-previews/icon-field-colorize.jpg" width="440" alt="icon-field-colorize 4格过程预览"> | **暗底→暖橙爆彩 · 图标宇宙**<br>先铺满灰阶能力/集成图标阵，再一瞬间横扫点亮全屏品牌色 | `5.7s`<br>中 |
| [`letterspace-materialize`](#style-letterspace-materialize) | <img src="../assets/card-previews/letterspace-materialize.jpg" width="440" alt="letterspace-materialize 4格过程预览"> | **深色氛围 · 宽字距描画**<br>极安静仪式感：大字距细骨架品牌词连续手写式显影 | `3.5s`<br>低 |
| [`magician-card-flourish`](#style-magician-card-flourish) | <img src="../assets/card-previews/magician-card-flourish.jpg" width="440" alt="magician-card-flourish 4格过程预览"> | **午夜蓝暗场 · 星芒飞牌**<br>单张主角海报从蓝色星芒里旋转飞出硬定格，右侧逐行揭开文案 | `5.2s`<br>高 |
| [`orbit-ring-title-open`](#style-orbit-ring-title-open) | <img src="../assets/card-previews/orbit-ring-title-open.jpg" width="440" alt="orbit-ring-title-open 4格过程预览"> | **深墨绿 · 8 卡公转 + 荧光标**<br>展示“我们有一整套场景/模板”，8 张活画面环绕居中标题公转 | `5.0s`<br>中 |
| [`spotlight-hero-card`](#style-spotlight-hero-card) | <img src="../assets/card-previews/spotlight-hero-card.jpg" width="440" alt="spotlight-hero-card 4格过程预览"> | **剧场暗光 · 聚光单卡主角**<br>剧场关灯，一束钨丝聚光灯扫过页面锁定一张核心功能卡并推近描边 | `5.7s`<br>中 |
| [`stroke-segment-build`](#style-stroke-segment-build) | <img src="../assets/card-previews/stroke-segment-build.jpg" width="440" alt="stroke-segment-build 4格过程预览"> | **极简底 · 断笔悬念拼字**<br>吊足悬念：十几段笔画乱序点亮，最后半秒才拼出完整品牌词或大数字 | `5.5s`<br>低起中收 |
| [`text-as-mask`](#style-text-as-mask) | <img src="../assets/card-previews/text-as-mask.jpg" width="440" alt="text-as-mask 4格过程预览"> | **瓷白→暗场 · 大字门框穿透**<br>口号与界面二合一：巨型大字里透出产品面板，结尾猛冲进大字接管全屏 | `5.5s`<br>中高 |

<a id="card-brand-ink-open"></a>
<a id="style-brand-ink-open"></a>
### `brand-ink-open`

![brand-ink-open 4格过程预览](../assets/card-previews/brand-ink-open.jpg)

- **默认时长 / 能量**：`3.5s`（104f @ 30fps） · 低（起步位，为后续镜头留爬升空间）
- **画面怎么演**：墨线十字准星描画→字标逐字压印→打字机副标→满一秒静止再上浮消散
- **什么时候选它**：品牌开场；任何"先立名号再进产品"的片头
- **推荐接棒下一镜**：`spotlight-hero-card / card-stack`
- **实战提示词示例**（可直接复制改字）：
  > 用 brand-ink-open 做一个 3.5 秒开场：暖白纸底画铜金十字准星，逐字压印产品名「FlowPilot」，下方打字机打出「AUTOMATE EVERY WORKFLOW」，停满 1 秒后上浮淡出接下一镜。

<details>
<summary>展开 <code>brand-ink-open</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"brand-ink-open","style":"brand-ink-open","durationSeconds":3.5,"props":{"title":"FlowPilot","subtitle":"AUTOMATE EVERY WORKFLOW","accentColor":"#285444"}}
```

- **时序参考**：约 2.8s（83f）
- **导演意图**：第一拍先给品牌记忆点：观众在任何产品画面出现之前，先看清并记住名字。安静、纸墨质感、有一个完整的静止时刻。

</details>

<a id="card-crane-rise-reveal"></a>
<a id="style-crane-rise-reveal"></a>
### `crane-rise-reveal`

![crane-rise-reveal 4格过程预览](../assets/card-previews/crane-rise-reveal.jpg)

- **默认时长 / 能量**：`5.5s`（165f @ 30fps） · 中高（持续单向运动，无冲击拍）
- **画面怎么演**：升降臂拉升揭示——开场怼在一行数据特写，相机沿 Y 轴减速升起后拉，行行涌入直到整面 dashboard 铺满全幅
- **什么时候选它**："从细节到全局"的开场定场；与 drone-dive-landing（全局→单点俯冲）互为反向
- **推荐接棒下一镜**：`cursor-flyover / chart-live-moves`
- **实战提示词示例**（可直接复制改字）：
  > 用 crane-rise-reveal 做一个 5.5 秒定场开场：先特写产品任务列表的一行数据，相机平稳拉升后退，展开整面实时控制台与顶部总计数值「48,210」。

<details>
<summary>展开 <code>crane-rise-reveal</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"crane-rise-reveal","style":"crane-rise-reveal","durationSeconds":5.5,"props":{"title":"Render Queue","subtitle":"From one row to the full operations wall","accentColor":"#1f6feb"}}
```

- **时序参考**：5.5s（165f：特写 hold 24f + 拉升 102f + 落定/余波/静止 39f）
- **导演意图**：开场定场库内已有 drone-dive-landing——从上帝视角砸进 hero 特写， "全局→焦点"。本卡是它的镜像："焦点→全局"——先怼在一行真实数据上 让观众看清"这是什么"，再升降臂式拉升后退，一排排内容涌入画面， 最后整面产品铺满——"你看到的这一行，只是这一面墙的一格"。 适合以产品体量/内容丰富度为卖点的开场；两卡同片只用一个方向。

</details>

<a id="card-dataviz-landscape-open"></a>
<a id="style-dataviz-landscape-open"></a>
### `dataviz-landscape-open`

![dataviz-landscape-open 4格过程预览](../assets/card-previews/dataviz-landscape-open.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 低开缓升（起步位，为后续爬升留空间）
- **画面怎么演**：暗场支流线束地景开场——多条流线汇入主干、虚构 ID 标签浮在线上、相机重景深低速飞越
- **什么时候选它**：品牌级抽象开场（"数据宇宙"隐喻），接亮场产品段或字标；与 glow-flyline-moves 分工：那卡是段落内卡片之间的连线叙事，本卡是开场专用的全画幅地景
- **推荐接棒下一镜**：`orbit-ring-title-open / spotlight-hero-card`
- **实战提示词示例**（可直接复制改字）：
  > 用 dataviz-landscape-open 做一个 6 秒抽象开场：深黑夜景中多条翠绿数据支流向前汇聚，主标落「Every shot, one film.」，适合作为 AI 或数据平台的宏大序幕。

<details>
<summary>展开 <code>dataviz-landscape-open</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"dataviz-landscape-open","style":"dataviz-landscape-open","durationSeconds":5,"props":{"title":"Every shot, one film.","subtitle":"DATA-DRIVEN PIPELINE","accentColor":"#9ee85a"}}
```

- **时序参考**：5–8s（开场氛围段，一支片 ≤1 次；demo 180f）
- **导演意图**：Linear Releases 发布片开场实证的品牌级开场品类：把产品背后的数据世界 拍成一片**暗场地景**——支流线束从画面深处汇入一条主干（"无数工作流 汇成一个产品"的隐喻），真实感来自三样东西：①虚构 issue/任务 ID 标签 浮在线上（demo 用 video-shotcraft 的镜头号 + 运镜名：每条支流是一个镜头，汇成一支成片）（观众认出"这是我每天看到的那种东西"）；②重景深——近景大虚焦 流过、中景标签清晰可读、远景渐隐，三层纵深让平面 SVG 读作空间； ③相机低速匀稳飞越——这是氛围段不是炫技段，速度感交给后面的镜头。 手搓 UI 合规依据：非复刻场景（页面上不存在此画面），按核心理念 1 修订版走质量+表达明确性门槛。

</details>

<a id="card-fracture"></a>
<a id="style-fracture"></a>
### `fracture`

![fracture 4格过程预览](../assets/card-previews/fracture.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 高（两头高能、中段静止，适合压 BGM 重音起收）
- **画面怎么演**：5×5 瓦片从 3D 碎片态按中心波纹逐圈聚合成整面海报，停一拍亮字，随后全部碎片背离中心加速旋转飞出画面
- **什么时候选它**：开场第一镜"从混沌到成形"的品牌/海报揭示；倒放或只取后半可作硬转场
- **推荐接棒下一镜**：`text-as-mask / card-flock-tumble`
- **实战提示词示例**（可直接复制改字）：
  > 用 fracture 做一个 5.2 秒高能开场：25 块 3D 碎片聚合成主视觉卡片，停 1 秒亮出产品名「Nexus Studio」后再次旋散退场，切入正文。

<details>
<summary>展开 <code>fracture</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"fracture","style":"fracture","durationSeconds":5.2,"props":{"title":"Nexus Studio","subtitle":"INTRODUCING","accentColor":"#60a5fa"}}
```

- **时序参考**：约 5.2s（156f@30fps；聚合 0–2.6s · hold 1s · 飞散 1.5s）
- **导演意图**：把"产品成形"拍成物理事件：碎片从三维空间各自带着旋转飞回原位，观众看着一面完整画面从无序中长出来；hold 读字后再整体炸出画面，把注意力干净地交给下一镜。进出对称，一支素材可正反两用。

</details>

<a id="card-icon-field-colorize"></a>
<a id="style-icon-field-colorize"></a>
### `icon-field-colorize`

![icon-field-colorize 4格过程预览](../assets/card-previews/icon-field-colorize.jpg)

- **默认时长 / 能量**：`5.7s`（170f @ 30fps） · 中（浮现是铺垫，翻色瞬间是唯一爆点）
- **画面怎么演**：灰阶小图标点阵错峰浮现铺满全屏，停一拍后多道品牌色横带波纹极快向下扫翻全场——"功能全景先摆满，品牌一瞬间点亮"的开场/收束卡
- **什么时候选它**：开场铺陈产品能力面（图标=功能宇宙）再一举打上品牌色；功能集合页、生态/集成规模展示、片头 logo 前垫场
- **推荐接棒下一镜**：`integration-hub-map / card-stack`
- **实战提示词示例**（可直接复制改字）：
  > 用 icon-field-colorize 做一个 5.7 秒生态开场：百余枚工具图标依次浮现铺满屏幕，随后品牌暖橙色带自上而下瞬间翻亮全场，弹出「Every tool, one place.」。

<details>
<summary>展开 <code>icon-field-colorize</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"icon-field-colorize","style":"icon-field-colorize","durationSeconds":5.7,"props":{"title":"Every tool, one place.","subtitle":"120+ INTEGRATIONS","accentColor":"#f97316"}}
```

- **时序参考**：浮现 ~45f 错峰 + 静置 ~10f + 翻色 12–45f + 终态静置；全段 3–6s（demo 170f：翻色走 30f 档 + 标题落版 + 终态 hold 1s）
- **导演意图**：先用灰阶把"多"摆足——上百个小图标错峰浮进来铺满画面，灰阶保证 读作背景纹理不抢戏；停一拍让观众意识到"摆满了"，然后品牌色以 横带波纹形式极快扫过全场，灰世界一瞬间被点亮。命门在**翻色不是 同帧硬翻**：原片实测是 ~0.5s 内多道色波依次向下快扫（蓝先覆盖全场， 橙/绿/红依次覆盖更低行带），终态呈四色横带分层——波纹感让"点亮" 有方向和速度，硬翻只读作换了张图。

</details>

<a id="card-letterspace-materialize"></a>
<a id="style-letterspace-materialize"></a>
### `letterspace-materialize`

![letterspace-materialize 4格过程预览](../assets/card-previews/letterspace-materialize.jpg)

- **默认时长 / 能量**：`3.5s`（105f @ 30fps） · 低（静谧仪式感，一次呼吸完成）
- **画面怎么演**：大字距字标全字符并行连续描画结晶——所有字母同帧起笔、笔画像手写一样连续生长、同帧齐收成词；氛围底景上的品牌字标显影
- **什么时候选它**：片尾/片头品牌字标登场（大字距细骨架字标；demo 为 video-shotcraft 全小写）；章节题字；needs 静谧/高级感的收束帧
- **推荐接棒下一镜**：`paper-title-card / brand-frame-snap`
- **实战提示词示例**（可直接复制改字）：
  > 用 letterspace-materialize 做一个 3.7 秒品牌片头：暗场微光背景下，细骨架字标「shotcraft」全字母同步连笔生长结晶并稳态静置。

<details>
<summary>展开 <code>letterspace-materialize</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"letterspace-materialize","style":"letterspace-materialize","durationSeconds":3.5,"props":{"title":"shotcraft","subtitle":"PRECISION MOTION SYSTEM","accentColor":"#d3923c"}}
```

- **时序参考**：静置 ~15f + 描画 ~50f + 终态静置 ≥30f；全段 3–4s
- **导演意图**：字标不是淡入也不是打字机，而是"结晶"：全部字母的笔画同时 开始连续生长，像一只看不见的手同时写所有字母，同一瞬间齐收 成词。两个命门：**连续**（笔画必须是连续画出的过程，不许遮罩 分段——先半截再另半截会被读穿；任何中间帧都该像"写到一半"）； **同步**（所有字母同帧起笔、同帧完成——逐字错峰是打字机语义， 这里是整词一体的仪式感）。

</details>

<a id="card-magician-card-flourish"></a>
<a id="style-magician-card-flourish"></a>
### `magician-card-flourish`

![magician-card-flourish 4格过程预览](../assets/card-previews/magician-card-flourish.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 高（一次性爆点，定格后即静）
- **画面怎么演**：午夜蓝暗场上蓝色星芒闪现 0.3s（X 形针状光束旋转 90°+中心辉光放射小光芒），卡片从闪光点弹射而出——极速自旋弧线飞向镜头、自旋随靠近衰减、瞬间硬定格（卡高 86% 画高）、光脉冲 + sheen 扫光，右侧文案随后逐行揭示
- **什么时候选它**：单张卡片/海报/封面的魔术性登场（片头主视觉、产品卡揭晓）；纯黑暗场；需要"变出来"仪式感的爆点
- **推荐接棒下一镜**：`spotlight-hero-card / card-flip-reveal`
- **实战提示词示例**（可直接复制改字）：
  > 用 magician-card-flourish 做一个 5.2 秒产品揭晓：星芒闪现后核心产品卡高速自旋飞至左侧定格并扫光，右侧依次揭示标题「Launch Film」与核心卖点。

<details>
<summary>展开 <code>magician-card-flourish</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"magician-card-flourish","style":"magician-card-flourish","durationSeconds":5.2,"props":{"title":"Launch Film","subtitle":"Cinematic product videos crafted in seconds","accentColor":"#3b82f6"}}
```

- **时序参考**：156f（闪光 0.3s + 飞行 1.6s + 定格/扫光/文案揭示 + hold 3.3s；全段 5.2s）
- **导演意图**：魔术师甩牌：一道蓝色星芒闪过，卡片仿佛从光里被变出来——从画面 中心极远处（视觉上一个小点）弹射而出，沿弧线极速自旋飞向镜头， 到达中心瞬间硬定格成近满幅展示。三个魔术感命门：**闪光先行** （光是"变"的仪式，0.3s 短促干脆）、**弹射节奏**（起飞慢速蓄力→ 急加速踢出→弧线段减速抵达，slow-in→burst→decelerating arc）、 **定格即静**（无减速尾巴无回弹，13 整圈自旋保证定格恰为正面）。

</details>

<a id="card-orbit-ring-title-open"></a>
<a id="style-orbit-ring-title-open"></a>
### `orbit-ring-title-open`

![orbit-ring-title-open 4格过程预览](../assets/card-previews/orbit-ring-title-open.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（唯一的持续运动是匀速公转，全片只有马克块横扫一次冲击）
- **画面怎么演**：石墨暗场上八张 16:9 暗色内容卡按 45° 均布在 720×380 椭圆上匀速公转（卡身永不倾斜，纵深只由 sin θ 给出 ±12% 缩放、z 序与远处压暗失焦），环撑开期间卡内容冻结首帧、f24 之后八张一起开播；居中两级标题逐字解糊下沉落定，关键词到位那一刻荧光马克块自左横扫铺满、扫过处字反白为墨，mono 副行随后浮出；可选末段整行失焦淡出、环继续转着交棒下一镜
- **什么时候选它**：开场第一镜 = 「这个产品有一整套东西」；素材库/模板库/功能矩阵/案例集的门面拍；需要用真实运动的产品画面托住一句主张，而不是把截图摆成静态九宫格
- **推荐接棒下一镜**：`card-stack / carousel-3d`
- **实战提示词示例**（可直接复制改字）：
  > 用 orbit-ring-title-open 做一个 5 秒矩阵开场：8 张暗色界面卡片在椭圆形轨道匀速公转，居中落定大字「让每个想法成片」，关键词亮荧光绿马克块。

<details>
<summary>展开 <code>orbit-ring-title-open</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"orbit-ring-title-open","style":"orbit-ring-title-open","durationSeconds":5,"props":{"title":"让每个想法成片","subtitle":"8 WORKFLOWS READY TO RUN","accentColor":"#a3e635"}}
```

- **时序参考**：150f（5s@30fps；马克块 f64 落定后 2.9s 稳态巡回 + 极缓推近；开 HANDOFF_EXIT 时 f118 起退场交棒）
- **导演意图**：开场想说"我们有一整套东西"，最常见的做法是把截图排成网格——但网格是静止的，观众 读到的是"一堆图片"，不是"一套会动的产品"。这张卡把陈列改成**环形巡回**：八张卡沿 椭圆匀速公转，永远有卡在进画、有卡在出画，画面自带"还有更多"的暗示，而标题稳稳 钉在正中间不受影响。 关键的取舍是**卡内容要真的在播**。静态截图上环，观众只会认出"轮播图"；卡里跑着真 动效，同一个环立刻变成"产品在工作"。但八张卡同时开播会八个动效抢戏，谁也读不进去 ——所以入场期把卡内容**冻结在首帧**，等环撑开、标题起手之后再统一开播。观众的注意 力顺序因此是：先认出这是一圈产品画面 → 读标题 → 才注意到卡里都在动。

</details>

<a id="card-spotlight-hero-card"></a>
<a id="style-spotlight-hero-card"></a>
### `spotlight-hero-card`

![spotlight-hero-card 4格过程预览](../assets/card-previews/spotlight-hero-card.jpg)

- **默认时长 / 能量**：`5.7s`（172f @ 30fps） · 中（质感最高的一镜，节奏慢而稳）
- **画面怎么演**：关灯的剧场里一束钨丝聚光（带体积光柱）扫过页面锁定一张卡，斜侧推进后卡片弹起悬浮、香槟色光束沿轮廓两圈、连同 3D 注记一起贴回原位
- **什么时候选它**："单一主角"式产品开场；把一个核心对象（卡片/条目/模块）立成全片主角
- **推荐接棒下一镜**：`card-stack / cursor-flyover`
- **实战提示词示例**（可直接复制改字）：
  > 用 spotlight-hero-card 做一个 5.7 秒主角镜：暗场聚光灯游走锁定中间卡片，相机斜侧推进，卡片弹起悬浮并被香槟金光束绕边扫描两圈后贴回原位。

<details>
<summary>展开 <code>spotlight-hero-card</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"spotlight-hero-card","style":"spotlight-hero-card","durationSeconds":5.7,"props":{"title":"Confidence-routed Cascade","subtitle":"Your core feature, in spotlight.","accentColor":"#e5a95e"}}
```

- **时序参考**：172f（约 5.7s；锁定 f34 → 触地 f142 → 30f 真静止 hold）
- **导演意图**：开场只讲一件事：这一张卡就是产品的原子单位。聚光灯替观众做视线引导，弹起悬浮给它体积和重量，轮廓光束是"扫描/检视"的隐喻，最后贴回原位表示它属于这个页面。

</details>

<a id="card-stroke-segment-build"></a>
<a id="style-stroke-segment-build"></a>
### `stroke-segment-build`

![stroke-segment-build 4格过程预览](../assets/card-previews/stroke-segment-build.jpg)

- **默认时长 / 能量**：`5.5s`（165f @ 30fps） · 低起中收（悬念型，落位帧是能量点）
- **画面怎么演**：断笔成字——标题拆成十几段互不相连的笔画乱序逐段点亮，前 70% 不可读，末段落位瞬间语义"啪"地成立
- **什么时候选它**：开场吊悬念的产品名/大数字揭晓；一支片 ≤1 次；与 type-assembly/draw-svg-trace 分工：那些是"看着字被组装/描画"，本卡是"意义延迟揭晓"
- **推荐接棒下一镜**：`axis-rescale-shock / crash-zoom-punch`
- **实战提示词示例**（可直接复制改字）：
  > 用 stroke-segment-build 做一个 5.5 秒悬念开场：打散的几何笔画逐段乱序点亮，在 3.5 秒处聚合成完整产品名或核心数字「10×」并稳态停留 2 秒。

<details>
<summary>展开 <code>stroke-segment-build</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"stroke-segment-build","style":"stroke-segment-build","durationSeconds":5.5,"props":{"title":"10× FASTER","subtitle":"BUILT FOR SPEED","accentColor":"#285444"}}
```

- **时序参考**：165f（5.5s；揭晓 f105 后 hold 2s）
- **导演意图**：《异形》片头判例：标题不是被画出来的，是"显影"出来的——拆成离散 笔画段乱序点亮，观众前 70% 时间只看到神秘碎段，最后几段落位的瞬间 突然读出是什么字。"认出的那一刻"就是钩子，钩子的强度取决于 不可读期撑多久、钥匙段压多晚。

</details>

<a id="card-text-as-mask"></a>
<a id="style-text-as-mask"></a>
### `text-as-mask`

![text-as-mask 4格过程预览](../assets/card-previews/text-as-mask.jpg)

- **默认时长 / 能量**：`5.5s`（165f @ 30fps） · 中高（漂移段沉稳，接管段一次爆发）
- **画面怎么演**：文字视频遮罩——瓷白舞台上切出超粗大标题字，字内部透出缓慢平移的暗色实时产品面板，结尾吸一口气后字形指数冲入放大 46 倍溢出、内部画面接管全屏
- **什么时候选它**：品牌词/口号与产品画面二合一的开场或章节卡；字是门、产品在门里
- **推荐接棒下一镜**：`cursor-flyover / chart-live-moves`
- **实战提示词示例**（可直接复制改字）：
  > 用 text-as-mask 做一个 5.5 秒转入开场：白底巨字「SCALE」内部透出实时滚动的深色监控面板，结尾镜头突然冲入字母内部让控制台界面接管全屏。

<details>
<summary>展开 <code>text-as-mask</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"text-as-mask","style":"text-as-mask","durationSeconds":5.5,"props":{"title":"SCALE","subtitle":"From one prompt to production","accentColor":"#1f6feb"}}
```

- **时序参考**：165f（入场 18f + 字内漂移 78f + 吸气 8f + 冲入接管 24f + 落定/hold 37f）
- **导演意图**：标题和产品画面抢屏幕是老问题——先字后画慢，画上压字挤。这一式让 两者同体：字形就是遮罩，产品只透过笔画显形，观众同时读到词和画面 质感；结尾字形胀开溢出画幅，产品自然接管全屏——"从品牌词走进产品" 一条镜头说完，兼任章节转场（与 transition-travel A 字腔穿越同族： 那边是镜头钻进字腔，这边是字形自己胀开，前者相机动、后者门动）。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="typography"></a>
## Typography（文字演绎）

> 用于口号、主张、核心数字或步骤字幕的独立字卡演绎，兼具呼吸位与视觉记忆点。（共 **22 张卡 / 25 个样式**）

### typography 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`blur-slide`](#style-blur-slide) | <img src="../assets/card-previews/blur-slide.jpg" width="440" alt="blur-slide 4格过程预览"> | 几乎所有标题/副标题成对出现的场合；产品页首屏文案、章节小标题；需要专业但不抢戏的默认… | `4.0s`<br>低 |
| [`brace-expand`](#style-brace-expand) | <img src="../assets/card-previews/brace-expand.jpg" width="440" alt="brace-expand 4格过程预览"> | 开发者/技术产品的标题字卡；章节开场；需要一个符号完成揭示的极简一拍 | `4.0s`<br>中 |
| [`countdown-arc-scatter`](#style-countdown-arc-scatter) | <img src="../assets/card-previews/countdown-arc-scatter.jpg" width="440" alt="countdown-arc-scatter 4格过程预览"> | 倒计时/时长承诺类文案（5 min to install）；数据揭晓的一拍；需要仪表盘… | `3.3s`<br>高 |
| [`document-typewriter-reveal`](#style-document-typewriter-reveal) | <img src="../assets/card-previews/document-typewriter-reveal.jpg" width="440" alt="document-typewriter-reveal 4格过程预览"> | 文档/报告/笔记类功能镜头；信息密度最高的一拍 | `5.0s`<br>低中 |
| [`flying-words`](#style-flying-words) | <img src="../assets/card-previews/flying-words.jpg" width="440" alt="flying-words 4格过程预览"> | 关键词云/能力清单的动态背景；片头片尾的信息量垫底层；需要纵深穿越感的转场 | `6.0s`<br>高 |
| [`glitch-cycle`](#style-glitch-cycle) | <img src="../assets/card-previews/glitch-cycle.jpg" width="440" alt="glitch-cycle 4格过程预览"> | 加载/构建/部署过程的状态播报；技术型片头的系统自述；需要机器口吻推进时间的一段垫底 | `5.6s`<br>中高 |
| [`gradient-word-sweep`](#style-gradient-word-sweep) | <img src="../assets/card-previews/gradient-word-sweep.jpg" width="440" alt="gradient-word-sweep 4格过程预览"> | 标语里给单个动词/卖点词充能（Supercharged/faster/AI…）；能量高… | `3.5s`<br>高 |
| [`lead-word-zoom-assemble`](#style-lead-word-zoom-assemble) | <img src="../assets/card-previews/lead-word-zoom-assemble.jpg" width="440" alt="lead-word-zoom-assemble 4格过程预览"> | 品牌名/产品名的 Introducing 字卡；发布会式开场第二镜；一句话主张需要先让… | `2.8s`<br>中高 |
| [`marker-underline-title`](#style-marker-underline-title) | <img src="../assets/card-previews/marker-underline-title.jpg" width="440" alt="marker-underline-title 4格过程预览"> | 标题里强调单个关键词（new/free/AI…）；手写感/人味的品牌调性；正文标注式强调 | `2.5s`<br>低 |
| [`outline-word-fill`](#style-outline-word-fill) | <img src="../assets/card-previews/outline-word-fill.jpg" width="440" alt="outline-word-fill 4格过程预览"> | 单词式利益点/口号的重锤一拍；节奏卡点上的钉子镜；深底品牌片的强调帧 | `3.0s`<br>高 |
| [`paper-title-card`](#style-paper-title-card) | <img src="../assets/card-previews/paper-title-card.jpg" width="440" alt="paper-title-card 4格过程预览"> | 章节转场/价值主张字卡；重要功能出场前的引导卡；全片呼吸位 | `1.8s`<br>低 |
| [`pill-chip-slot-cycle-handled`](#style-pill-chip-slot-cycle-handled) | <img src="../assets/card-previews/pill-chip-slot-cycle-handled.jpg" width="440" alt="pill-chip-slot-cycle-handled 4格过程预览"> | 我们替你搞定 ___ 这类句式卖点；SaaS 功能列举的一句话收口；浅底品牌片主视觉一拍 | `5.0s`<br>中 |
| [`pill-slot-cycle`](#style-pill-slot-cycle) | <img src="../assets/card-previews/pill-slot-cycle.jpg" width="440" alt="pill-slot-cycle 4格过程预览"> | 功能列举类文案的最优雅解法（比逐条列表快、比字符级滚动有语义）；一句话卖点 + 多个动… | `5.0s`<br>中 |
| [`text-column-converge`](#style-text-column-converge) | <img src="../assets/card-previews/text-column-converge.jpg" width="440" alt="text-column-converge 4格过程预览"> | 特性清单收束到产品名/口号的段落（NEW × 一串特性 → NEW <产品名>式）；发… | `6.0s`<br>中低 |
| [`title-demote-to-label`](#style-title-demote-to-label) | <img src="../assets/card-previews/title-demote-to-label.jpg" width="440" alt="title-demote-to-label 4格过程预览"> | 章节开场（标题先当主角再让位给内容）；教程/功能演示片的小节交接；B 式给文字/编辑类… | `8.2s`<br>低中 |
| [`split-text-stagger`](#style-split-text-stagger)<br><sub>所属卡：`type-assembly-moves`</sub> | <img src="../assets/card-previews/split-text-stagger.jpg" width="440" alt="split-text-stagger 4格过程预览"> | 通用默认；利落理性 | `4.3s`<br>A 中 / B 中高 / C 中 |
| [`drift-assembly`](#style-drift-assembly)<br><sub>所属卡：`type-assembly-moves`</sub> | <img src="../assets/card-previews/drift-assembly.jpg" width="440" alt="drift-assembly 4格过程预览"> | 品牌名/片头级亮相 | `5.0s`<br>A 中 / B 中高 / C 中 |
| [`text-on-path`](#style-text-on-path)<br><sub>所属卡：`type-assembly-moves`</sub> | <img src="../assets/card-previews/text-on-path.jpg" width="440" alt="text-on-path 4格过程预览"> | 曲线有语义时（增长线/流程线） | `5.3s`<br>A 中 / B 中高 / C 中 |
| [`letter-drop-physics`](#style-letter-drop-physics) | <img src="../assets/card-previews/letter-drop-physics.jpg" width="440" alt="letter-drop-physics 4格过程预览"> | 轻松调性开场；活物感的标题破冰 | `5.0s`<br>中高 |
| [`font-weight-pump`](#style-font-weight-pump)<br><sub>所属卡：`type-rhythm-sync`</sub> | <img src="../assets/card-previews/font-weight-pump.jpg" width="440" alt="font-weight-pump 4格过程预览"> | 音乐驱动的高能段；标题当低音炮 | `5.5s`<br>A 高 |
| [`karaoke-fill-sync`](#style-karaoke-fill-sync)<br><sub>所属卡：`type-rhythm-sync`</sub> | <img src="../assets/card-previews/karaoke-fill-sync.jpg" width="440" alt="karaoke-fill-sync 4格过程预览"> | 旁白/口播强调段；多词标语的视线引导 | `5.0s`<br>A 高 |
| [`error-retype`](#style-error-retype) | <img src="../assets/card-previews/error-retype.jpg" width="440" alt="error-retype 4格过程预览"> | slogan 字卡的改口戏；否定式文案 | `5.3s`<br>中低 |
| [`vertical-word-roll-blur-cycle`](#style-vertical-word-roll-blur-cycle) | <img src="../assets/card-previews/vertical-word-roll-blur-cycle.jpg" width="440" alt="vertical-word-roll-blur-cycle 4格过程预览"> | Crafted for ___ / Built for ___ 这类句干 + 受众/对… | `5.0s`<br>中 |
| [`word-relay-filmstrip`](#style-word-relay-filmstrip) | <img src="../assets/card-previews/word-relay-filmstrip.jpg" width="440" alt="word-relay-filmstrip 4格过程预览"> | 一个主体 × 多种能力的枚举段（Shotcraft frames/builds/shi… | `6.0s`<br>中低 |
| [`word-relay-geometry`](#style-word-relay-geometry) | <img src="../assets/card-previews/word-relay-geometry.jpg" width="440" alt="word-relay-geometry 4格过程预览"> | 三点式利益陈述（更快/更好/更强）；品牌价值观段落；需要一词一世界的中段推进 | `6.0s`<br>中高 |

<a id="card-blur-slide"></a>
<a id="style-blur-slide"></a>
### `blur-slide`

![blur-slide 4格过程预览](../assets/card-previews/blur-slide.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 低（一次性收敛，无峰值无循环）
- **画面怎么演**：标题逐词入场，y 0.38em→0 + blur 18→0 + opacity 0→1 三通道走同一条 ease-out 同步收敛，词间隔约 4f；副标题在标题收完前就错峰跟进
- **什么时候选它**：几乎所有标题/副标题成对出现的场合；产品页首屏文案、章节小标题；需要"专业但不抢戏"的默认文字 reveal
- **实战提示词示例**（可直接复制改字）：
  > 用 `blur-slide` 做一个 4.0 秒文字镜头：围绕「几乎所有标题/副标题成对出现的场合；产品页首屏文案、章…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>blur-slide</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"blur-slide","style":"blur-slide","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"几乎所有标题/副标题成对出现的场合；产品页首屏文案、章节小标题；需要专…","accentColor":"#285444"}}
```

- **时序参考**：约 4.0s（120f@30fps）
- **导演意图**：这是文字 reveal 的**默认解**——没有奇观、没有机械感，只是把词一个个 柔和地放到位。它的专业感全来自一件事：y、blur、opacity 三个通道共用 同一个进度 `p`、同一条缓动，所以词是"从虚焦里浮出来"而不是"滑进来 顺便淡一下"。当一支片里已经有别的重手法（乱码/滚轮），标题就该 用这一卡，让位给主角。

</details>

<a id="card-brace-expand"></a>
<a id="style-brace-expand"></a>
### `brace-expand`

![brace-expand 4格过程预览](../assets/card-previews/brace-expand.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 中（单次过冲是唯一峰值，其余静止）
- **画面怎么演**：一对紧贴的小花括号先在正中出现，随即带一次过冲向左右弹开并放大到标题级，文字 clip 宽度严格绑括号内缘、像被拉开幕布般从中间揭示，落定后字距再细微松弛
- **什么时候选它**：开发者/技术产品的标题字卡；章节开场；需要"一个符号完成揭示"的极简一拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `brace-expand` 做一个 4.0 秒文字镜头：围绕「开发者/技术产品的标题字卡；章节开场；需要一个符号完成…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>brace-expand</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"brace-expand","style":"brace-expand","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"开发者/技术产品的标题字卡；章节开场；需要一个符号完成揭示的极简一拍","accentColor":"#285444"}}
```

- **时序参考**：约 4s（120f@30fps：光标 0–6f → 6f 小括号硬切 → 14f 弹开 → 40–64f 字距松弛 → 副标 → hold）
- **导演意图**：标题揭示的手法里，本卡最省：不做遮罩条、不做逐字、不做位移——只让 一对括号往两边走，文字被"括出来"。它天生带代码语感（`{}` 是花括号）， 所以在技术产品语境里读作"这就是内容本体"。命门是 clip 宽度**必须严格 绑括号位置**：一旦文字自己淡入或自己擦入，括号就退化成装饰，幕布感全失。

</details>

<a id="card-countdown-arc-scatter"></a>
<a id="style-countdown-arc-scatter"></a>
### `countdown-arc-scatter`

![countdown-arc-scatter 4格过程预览](../assets/card-previews/countdown-arc-scatter.jpg)

- **默认时长 / 能量**：`3.3s`（100f @ 30fps） · 高（96° 大幅扫动压进 ~20 帧，纯冲击）
- **画面怎么演**：纸面表盘 9 个等大数字沿大弧切向排布，整盘扫过 96° 后减速急停，"5" 停在弧顶随即平移落位成标题首字符，其余数字带 blur 原地散去，标题逐词模糊淡入、末词转强调色
- **什么时候选它**：倒计时/时长承诺类文案（"5 min to install"）；数据揭晓的一拍；需要"仪表盘"语汇的浅底短镜
- **实战提示词示例**（可直接复制改字）：
  > 用 `countdown-arc-scatter` 做一个 3.3 秒文字镜头：围绕「倒计时/时长承诺类文案（5 min to instal…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>countdown-arc-scatter</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"countdown-arc-scatter","style":"countdown-arc-scatter","durationSeconds":3.3,"props":{"title":"你的产品主标题","subtitle":"倒计时/时长承诺类文案（5 min to install）；数据揭晓的…","accentColor":"#285444"}}
```

- **时序参考**：约 3.3s（100f@30fps：扫动 ~30f + 落位 20f + 标题成句 + hold 22f；最短可压到 33f 单拍）
- **导演意图**："5 分钟装完"写成静态字卡没人信。表盘扫过的做法把这个数字放进一个 **量程**里：45、35、28、22、17、10 一路扫过去，停在 5——观众看到的是 "从很多降到很少"，数字自带论证。停下后 "5" 不消失而是**平移变成标题的 首字符**，一个元素完成从仪表到文案的身份切换，这是本卡最值钱的一手。

</details>

<a id="card-document-typewriter-reveal"></a>
<a id="style-document-typewriter-reveal"></a>
### `document-typewriter-reveal`

![document-typewriter-reveal 4格过程预览](../assets/card-previews/document-typewriter-reveal.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 低中（信息密度最高，节奏放稳让观众读字）
- **画面怎么演**：悬浮在暗场里的整页真排版文档窗口在光标后自己"写"出来、侧栏跟进、历史条目逐个落入轨道，相机从斜侧标题特写一路后撤到全窗
- **什么时候选它**：文档/报告/笔记类功能镜头；信息密度最高的一拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `document-typewriter-reveal` 做一个 5.0 秒文字镜头：围绕「文档/报告/笔记类功能镜头；信息密度最高的一拍」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>document-typewriter-reveal</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"document-typewriter-reveal","style":"document-typewriter-reveal","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"文档/报告/笔记类功能镜头；信息密度最高的一拍","accentColor":"#285444"}}
```

- **时序参考**：150f（约 5s，含 history-list-stack 尾段与标语 hold）
- **导演意图**：观众会读清屏幕上每个字——这一镜的说服力全在"文档是真的"。打字机式写入把静态页面变成"正在被写出来的文档"，侧栏历史条目落入补上"持续产出"的时间纵深。

</details>

<a id="card-flying-words"></a>
<a id="style-flying-words"></a>
### `flying-words`

![flying-words 4格过程预览](../assets/card-previews/flying-words.jpg)

- **默认时长 / 能量**：`6.0s`（180f @ 30fps） · 高（全屏持续 3D 位移，画面无一刻静止）
- **画面怎么演**：22 个关键词按黄金角铺在扁椭圆截面上，沿 z 轴从远处飞到相机前擦身而过，透明度走 [0,1,0.5,0.2,0] 生命曲线，跑满 2 整圈首尾无缝
- **什么时候选它**：关键词云/能力清单的动态背景；片头片尾的"信息量"垫底层；需要纵深穿越感的转场
- **实战提示词示例**（可直接复制改字）：
  > 用 `flying-words` 做一个 6.0 秒文字镜头：围绕「关键词云/能力清单的动态背景；片头片尾的信息量垫底层；…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>flying-words</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"flying-words","style":"flying-words","durationSeconds":6,"props":{"title":"你的产品主标题","subtitle":"关键词云/能力清单的动态背景；片头片尾的信息量垫底层；需要纵深穿越感的…","accentColor":"#285444"}}
```

- **时序参考**：约 6.0s（180f@30fps，2 个完整循环，可无缝接续）
- **导演意图**：关键词列举最土的做法是堆一屏静态词云。词语隧道把同一批词**摊到时间轴上**： 远处生成、由小变大、擦过镜头消失，观众永远只在读三五个词，但主观感受是 "词很多"。它是背景层不是主角层——相机不动、元素动，所以前景压一层标题 或 UI 完全不打架。词表整体替换成项目关键词即可，不改一行运动逻辑。

</details>

<a id="card-glitch-cycle"></a>
<a id="style-glitch-cycle"></a>
### `glitch-cycle`

![glitch-cycle 4格过程预览](../assets/card-previews/glitch-cycle.jpg)

- **默认时长 / 能量**：`5.6s`（168f @ 30fps） · 中高（持续的高频噪声脉冲，切换点是峰值）
- **画面怎么演**：同一行等宽槽位循环轮播 4 条状态短语，每条头尾按概率关键帧 [1,0,0,0.1,0,0,1] 全乱码、中段偶发单字抖动，切换瞬间叠 RGB 分离与整行位移；末条概率收 0 保证收尾干净
- **什么时候选它**：加载/构建/部署过程的状态播报；技术型片头的"系统自述"；需要机器口吻推进时间的一段垫底
- **实战提示词示例**（可直接复制改字）：
  > 用 `glitch-cycle` 做一个 5.6 秒文字镜头：围绕「加载/构建/部署过程的状态播报；技术型片头的系统自述；…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>glitch-cycle</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"glitch-cycle","style":"glitch-cycle","durationSeconds":5.6,"props":{"title":"你的产品主标题","subtitle":"加载/构建/部署过程的状态播报；技术型片头的系统自述；需要机器口吻推进…","accentColor":"#285444"}}
```

- **时序参考**：约 5.6s（168f@30fps；demo 每条短语 38f，末条延续到片尾作收尾 hold）
- **导演意图**：状态播报最笨的做法是四行字逐条淡入。轮播把它们压进**一个槽位**： 短语头尾用乱码"熔断"再"凝固"，中段几乎干净只偶尔抽一下——观众读到的 是"系统在一步步推进"，而不是四条独立文案。乱码浓度是这卡的语法： 浓 = 正在切换，淡 = 正在这一状态里。底部进度条把四拍串成一条时间线， 最后一条把概率收到 0，落定即结束。

</details>

<a id="card-gradient-word-sweep"></a>
<a id="style-gradient-word-sweep"></a>
### `gradient-word-sweep`

![gradient-word-sweep 4格过程预览](../assets/card-previews/gradient-word-sweep.jpg)

- **默认时长 / 能量**：`3.5s`（105f @ 30fps） · 高（一词爆点，前后都该让位）
- **画面怎么演**：黑底标语里关键词被渐变彩光从左到右快速扫过"充能"——波前字符辉光最强向后衰减，填满后字符间勾连细紫红闪电、整词稳态泛光呼吸
- **什么时候选它**：标语里给单个动词/卖点词充能（Supercharged/faster/AI…）；能量高潮段的文字戏；黑场品牌片的口号帧
- **实战提示词示例**（可直接复制改字）：
  > 用 `gradient-word-sweep` 做一个 3.5 秒文字镜头：围绕「标语里给单个动词/卖点词充能（Supercharged…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>gradient-word-sweep</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"gradient-word-sweep","style":"gradient-word-sweep","durationSeconds":3.5,"props":{"title":"你的产品主标题","subtitle":"标语里给单个动词/卖点词充能（Supercharged/faster/…","accentColor":"#285444"}}
```

- **时序参考**：扫充 ~15–20f（要快）+ 稳态闪电呼吸 1–2s；全段 2.5–3.5s
- **导演意图**：整句白字里只有关键词被"通电"：渐变彩光从左到右快速扫过字符， 像能量注入——扫过的瞬间最亮（波前尾迹），随后衰减到稳态； 填满后字符之间跳起勾连的细闪电，词保持泛光呼吸。三个命门： **快**（扫充 15–20f，慢了读作进度条）、**波前最亮**（刚点亮的 字符效果最强，没有这个梯度就是静态渐变裁切）、**辉光克制** （AE 式多层泛光但别糊成一团，闪电细而稀疏才是点缀）。

</details>

<a id="card-lead-word-zoom-assemble"></a>
<a id="style-lead-word-zoom-assemble"></a>
### `lead-word-zoom-assemble`

![lead-word-zoom-assemble 4格过程预览](../assets/card-previews/lead-word-zoom-assemble.jpg)

- **默认时长 / 能量**：`2.8s`（84f @ 30fps） · 中高（起手就是满画面的大字，但全程只有一次运动，没有二次冲击）
- **画面怎么演**：首词以 2.3 倍字号占据画面中央、hold 期间继续推近 6%，随后一条曲线同时完成「缩回终字号」与「整行左滑归位」，后续词各自从槽位右侧 0.5em 被推进来；支点横向钉首词中心、纵向钉基线（挂载时实测），整行上移的同一时窗副行浮出，停一拍后整幕 crash-zoom 推近失焦交棒
- **什么时候选它**：品牌名/产品名的 Introducing 字卡；发布会式开场第二镜；一句话主张需要"先让一个词占满画面、再把整句补齐"的场合
- **实战提示词示例**（可直接复制改字）：
  > 用 `lead-word-zoom-assemble` 做一个 2.8 秒文字镜头：围绕「品牌名/产品名的 Introducing 字卡；发布会…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>lead-word-zoom-assemble</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"lead-word-zoom-assemble","style":"lead-word-zoom-assemble","durationSeconds":2.8,"props":{"title":"你的产品主标题","subtitle":"品牌名/产品名的 Introducing 字卡；发布会式开场第二镜；一…","accentColor":"#285444"}}
```

- **时序参考**：约 2.8s（84f@30fps；组句 f36 完成、上移与副行 f32–46、静止 26f、末 12f crash）
- **导演意图**：字卡最容易犯的错是"整句一起淡入"——观众同时收到 5 个词，一个都没记住。这张卡把 阅读顺序做成**物理顺序**：先只给一个词，而且大到占满画面、还在继续朝观众推近，观众 被迫先读它；然后这个词退回自己在句子里的尺寸和位置，整句围绕它长出来。落定时观众 已经读过两遍主词。 真正的手感命门不是缩放曲线，而是**支点**。首词从"画面正中"走到"行内第三个字符的 位置"，如果支点取行盒中心，缩放和左滑会各自把字往两边拽，末尾几帧基线抖得肉眼可见。 把 `transform-origin` 横向钉在首词中心、纵向钉在基线，这两点全程不动，整行就只是 "收小"，没有任何漂移。

</details>

<a id="card-marker-underline-title"></a>
<a id="style-marker-underline-title"></a>
### `marker-underline-title`

![marker-underline-title 4格过程预览](../assets/card-previews/marker-underline-title.jpg)

- **默认时长 / 能量**：`2.5s`（75f @ 30fps） · 低（一笔点睛，不抢标题的戏）
- **画面怎么演**：大标题落定后，关键词下方马克笔下划线从左到右快速描画——变宽笔形、毛糙边缘、微上斜跟随斜体字势，贴着字底
- **什么时候选它**：标题里强调单个关键词（new/free/AI…）；手写感/人味的品牌调性；正文标注式强调
- **实战提示词示例**（可直接复制改字）：
  > 用 `marker-underline-title` 做一个 2.5 秒文字镜头：围绕「标题里强调单个关键词（new/free/AI…）；手写…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>marker-underline-title</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"marker-underline-title","style":"marker-underline-title","durationSeconds":2.5,"props":{"title":"你的产品主标题","subtitle":"标题里强调单个关键词（new/free/AI…）；手写感/人味的品牌调…","accentColor":"#285444"}}
```

- **时序参考**：标题落定 +4~8f 后起笔，划线 8–12f，总 1–1.5s
- **导演意图**：打印体标题里突然出现一笔手绘马克笔，用材质反差把一个词从 排版里拎出来——像人拿笔在海报上圈重点。命门有三：**快** （8–12f 一笔呵成，慢了读作加载条）、**近**（贴着字底，离远了 读作分隔线不是强调）、**跟字势**（斜体词的划线必须左低右高 微上斜——斜向画反是最容易犯且一眼假的错，判例见已知坑）。

</details>

<a id="card-outline-word-fill"></a>
<a id="style-outline-word-fill"></a>
### `outline-word-fill`

![outline-word-fill 4格过程预览](../assets/card-previews/outline-word-fill.jpg)

- **默认时长 / 能量**：`3.0s`（90f @ 30fps） · 高（3.2 倍收缩 + 瞬时点亮，短时高冲击）
- **画面怎么演**：空心词（细暖灰描边、500 字重）从 3.2 倍急缓收缩落位，虚线大圆随后从 2.8 倍收到字周围并缓慢自转，左右水平虚线从画框边缘内伸；描边先微微增亮，实心白热字在一帧内硬切点亮，一闪辉光即定格
- **什么时候选它**：单词式利益点/口号的重锤一拍；节奏卡点上的"钉子"镜；深底品牌片的强调帧
- **实战提示词示例**（可直接复制改字）：
  > 用 `outline-word-fill` 做一个 3.0 秒文字镜头：围绕「单词式利益点/口号的重锤一拍；节奏卡点上的钉子镜；深底…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>outline-word-fill</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"outline-word-fill","style":"outline-word-fill","durationSeconds":3,"props":{"title":"你的产品主标题","subtitle":"单词式利益点/口号的重锤一拍；节奏卡点上的钉子镜；深底品牌片的强调帧","accentColor":"#285444"}}
```

- **时序参考**：约 3.0s（90f@30fps，短促单拍 + 36f 落定）
- **导演意图**：一个词要打成钉子，靠的不是慢慢淡入而是**两次落定**：先是巨大空心字 急速收缩到位（这是尺寸的落定），再是描边在一帧内变实心白（这是质感的 落定）。中间那 1.5s 的虚线圆收缩与水平虚线内伸是"瞄准"过程——技术 制图语汇，让点亮那一下读作"确认"。填充**必须是瞬时**的：慢扫填充会把 钉子变成缓慢的美化动画。

</details>

<a id="card-paper-title-card"></a>
<a id="style-paper-title-card"></a>
### `paper-title-card`

![paper-title-card 4格过程预览](../assets/card-previews/paper-title-card.jpg)

- **默认时长 / 能量**：`1.8s`（55f @ 30fps） · 低（呼吸位，隔开两段高能镜头）
- **画面怎么演**：一句话逐词压印上纸、一个词标强调色斜体、短划线收束
- **什么时候选它**：章节转场/价值主张字卡；重要功能出场前的引导卡；全片呼吸位
- **实战提示词示例**（可直接复制改字）：
  > 用 `paper-title-card` 做一个 1.8 秒文字镜头：围绕「章节转场/价值主张字卡；重要功能出场前的引导卡；全片呼…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>paper-title-card</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"paper-title-card","style":"paper-title-card","durationSeconds":1.8,"props":{"title":"你的产品主标题","subtitle":"章节转场/价值主张字卡；重要功能出场前的引导卡；全片呼吸位","accentColor":"#285444"}}
```

- **时序参考**：1.7–1.8s（50–55f）
- **导演意图**：在两段产品画面之间给观众一句话的喘息：说清"接下来看什么、它值什么"。letterpress 压印质感让字卡与纸墨风格的产品画面同属一个世界。

</details>

<a id="card-pill-chip-slot-cycle-handled"></a>
<a id="style-pill-chip-slot-cycle-handled"></a>
### `pill-chip-slot-cycle-handled`

![pill-chip-slot-cycle-handled 4格过程预览](../assets/card-previews/pill-chip-slot-cycle-handled.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（三拍稳定节拍，宽度伸缩是唯一的连续运动）
- **画面怎么演**：白底句式 "Your `chip` Handled" 里深色胶囊内词竖向滚轮轮换，胶囊宽度按预量文本宽插值平滑伸缩、两侧文字被自然挤开收拢，胶囊上下露出 13% 透明度的灰色幽灵项
- **什么时候选它**："我们替你搞定 ___" 这类句式卖点；SaaS 功能列举的一句话收口；浅底品牌片主视觉一拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `pill-chip-slot-cycle-handled` 做一个 5.0 秒文字镜头：围绕「我们替你搞定 ___ 这类句式卖点；SaaS 功能列举…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>pill-chip-slot-cycle-handled</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"pill-chip-slot-cycle-handled","style":"pill-chip-slot-cycle-handled","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"我们替你搞定 ___ 这类句式卖点；SaaS 功能列举的一句话收口；浅…","accentColor":"#285444"}}
```

- **时序参考**：约 5.0s（150f@30fps：静置 → 3 次切换（0.25/0.47/0.69）→ 尾部静置）
- **导演意图**：词槽轮换有两派：让句子躲开变化（宽度固定的滚轮），或者让句子**接受** 变化（胶囊撑宽、两侧文字被挤开）。这卡是后者，代价是必须把宽度算准， 回报是句子读起来活的——"Your" 和 "Handled" 被推着走，观众感到胶囊里 的词有分量。上下露出的灰色幽灵项是第二个记号：它明示"这是个可以滚的 列表"，让观众预期还有下一个词。

</details>

<a id="card-pill-slot-cycle"></a>
<a id="style-pill-slot-cycle"></a>
### `pill-slot-cycle`

![pill-slot-cycle 4格过程预览](../assets/card-previews/pill-slot-cycle.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（稳定节拍器，无峰值）
- **画面怎么演**：句中词槽轮换——固定句干钉死不动，句尾 pill 徽章每 ~0.7s 老虎机滚一格（旧的上飞加速淡出、新的从下带模糊滑入），连换 N 个功能词后落成完整句子收束
- **什么时候选它**："功能列举"类文案的最优雅解法（比逐条列表快、比字符级滚动有语义）；一句话卖点 + 多个动词短语的段落
- **实战提示词示例**（可直接复制改字）：
  > 用 `pill-slot-cycle` 做一个 5.0 秒文字镜头：围绕「功能列举类文案的最优雅解法（比逐条列表快、比字符级滚动…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>pill-slot-cycle</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"pill-slot-cycle","style":"pill-slot-cycle","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"功能列举类文案的最优雅解法（比逐条列表快、比字符级滚动有语义）；一句话…","accentColor":"#285444"}}
```

- **时序参考**：入场 12f + 每拍 21f × 词数 + 收束 14f + hold；6 词约 6.7s（demo 200f，含 48f 完整句 hold）
- **导演意图**：罗列六个功能，列表要六行、逐条淡入要六拍还占满屏。词槽轮换把它们 塞进**一句话的一个槽位**里：句干 "One skill to ___"（demo 讲 video-shotcraft：Storyboard it → Capture the page → Move the camera → Cut on the beat → Design the sound → Render the film）是承诺，槽里 滚过的每个 pill 是证据，最后 pill 飞走、"do it all." 落位——证据 列举完毕，结论盖章。结构自带三幕：承诺→列举→收束。命门是句干 **纹丝不动**：观众的眼睛全程钉在槽位上，句干一晃列举感就散。

</details>

<a id="card-text-column-converge"></a>
<a id="style-text-column-converge"></a>
### `text-column-converge`

![text-column-converge 4格过程预览](../assets/card-previews/text-column-converge.jpg)

- **默认时长 / 能量**：`6.0s`（180f @ 30fps） · 中低（机器节奏、小字规格清单气质，不是砸字）
- **画面怎么演**：双词对峙合拢——左"NEW"右特性词钉死在等屏边距两侧硬切轮换、全程零收缩，换到最后一词才唯一一次 ease-in-out 滑到居中咬合成短语，下方小字近乎硬切浮现；收尾揭晓型文字卡
- **什么时候选它**：特性清单收束到产品名/口号的段落（"NEW × 一串特性 → NEW <产品名>"式）；发布会式 recap、版本号揭晓
- **实战提示词示例**（可直接复制改字）：
  > 用 `text-column-converge` 做一个 6.0 秒文字镜头：围绕「特性清单收束到产品名/口号的段落（NEW × 一串特性…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>text-column-converge</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"text-column-converge","style":"text-column-converge","durationSeconds":6,"props":{"title":"你的产品主标题","subtitle":"特性清单收束到产品名/口号的段落（NEW × 一串特性 → NEW <…","accentColor":"#285444"}}
```

- **时序参考**：轮换 7–16f/词 × 8–9 词 + 合拢 ~36f + 小字后静置；全段约 5–6s
- **导演意图**：两词分踞左右像目录页对峙，观众以为只是轮换字幕；直到最后一词 停稳才发现左右其实是同一句话的两半——唯一一次连续合拢把整段 轮换追认为"悬念铺垫"。命门是**钉死**：轮换期两词位置一像素不动、 左右屏边距完全相等（原片实测 412 vs 413@1280），任何渐进收缩都会 提前剧透合拢、把揭晓稀释成进度条。合拢只许发生一次，且必须在 最后一词之后——这是收尾揭晓，不是持续动效。

</details>

<a id="card-title-demote-to-label"></a>
<a id="style-title-demote-to-label"></a>
### `title-demote-to-label`

![title-demote-to-label 4格过程预览](../assets/card-previews/title-demote-to-label.jpg)

- **默认时长 / 能量**：`8.2s`（246f @ 30fps） · 低中（版式变换型，氛围镜头）
- **画面怎么演**：大标题降格为节标签两式——A 大标题居中显影站稳一拍后连续缩小 0.3x 平移到左上角落成小节标签、内容区在其下生长；B 同套路但登场时带文本选中态高亮块扫入再撤掉
- **什么时候选它**：章节开场（标题先当主角再让位给内容）；教程/功能演示片的小节交接；B 式给"文字/编辑"类产品加身份暗示
- **实战提示词示例**（可直接复制改字）：
  > 用 `title-demote-to-label` 做一个 8.2 秒文字镜头：围绕「章节开场（标题先当主角再让位给内容）；教程/功能演示片…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>title-demote-to-label</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"title-demote-to-label","style":"title-demote-to-label","durationSeconds":8.2,"props":{"title":"你的产品主标题","subtitle":"章节开场（标题先当主角再让位给内容）；教程/功能演示片的小节交接；B …","accentColor":"#285444"}}
```

- **时序参考**：A ~3.7s（112f）/ B ~4.5s（134f）；demo 两式串播 246f
- **导演意图**：章节标题的常规命运是"出现→消失→内容登场"，标题和内容互不认识。 本卡让标题**降格而不退场**：居中大字站稳一拍宣告主题，然后一次连续 补间缩到 0.3x 飞到左上角，落成这一节的栏目标签——它还在屏幕上， 只是从主角变成了门牌。观众获得免费的空间记忆：刚才那个大词就是 现在左上角那个小词，本节讲的就是它。内容骨架在降格进行中就开始 生长，交接零空档。

</details>

<a id="card-type-assembly-moves"></a>
### `type-assembly-moves`（含 3 个变体样式）

- **家族共性**：文字集结三式——split-text-stagger 逐字裂升、letterform-drift-assembly 漂移合拢、text-on-path 沿线流入
- **适用场景**：大标题/标语的入场；与 type-entrance-moves、document-typewriter-reveal 同属标题入场大品类，全片 ≤2 种 · **能量**：A 中 / B 中高 / C 中

<a id="style-split-text-stagger"></a>
#### 变体 `split-text-stagger`

![split-text-stagger 4格过程预览](../assets/card-previews/split-text-stagger.jpg)

- **默认时长**：`4.3s`（130f @ 30fps）
- **动作亮点**：每字 overflow 盒内 translateY(115%→0) 带 10% 过冲，delay i×2f，基线同步生长
- **优先场景**：通用默认；利落理性
- **实战提示词示例**：
  > 用 `split-text-stagger` 做一个 4.3 秒文字镜头：围绕「通用默认；利落理性」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>split-text-stagger</code> JSON 片段</summary>

```json
{"card":"type-assembly-moves","style":"split-text-stagger","durationSeconds":4.3,"props":{"title":"你的产品主标题","subtitle":"通用默认；利落理性","accentColor":"#285444"}}
```

</details>

<a id="style-drift-assembly"></a>
#### 变体 `drift-assembly`

![drift-assembly 4格过程预览](../assets/card-previews/drift-assembly.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：字符 seed 方向 ±300px + blur 8px 漂入错峰归位，锁定帧加深脉冲，合体后整词呼吸 1.04
- **优先场景**：品牌名/片头级亮相
- **实战提示词示例**：
  > 用 `drift-assembly` 做一个 5.0 秒文字镜头：围绕「品牌名/片头级亮相」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>drift-assembly</code> JSON 片段</summary>

```json
{"card":"type-assembly-moves","style":"drift-assembly","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"品牌名/片头级亮相","accentColor":"#285444"}}
```

</details>

<a id="style-text-on-path"></a>
#### 变体 `text-on-path`

![text-on-path 4格过程预览](../assets/card-previews/text-on-path.jpg)

- **默认时长**：`5.3s`（160f @ 30fps）
- **动作亮点**：字符沿贝塞尔曲线鱼贯滑入（切线角旋转），到达后 12f 摆正水平
- **优先场景**：曲线有语义时（增长线/流程线）
- **实战提示词示例**：
  > 用 `text-on-path` 做一个 5.3 秒文字镜头：围绕「曲线有语义时（增长线/流程线）」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>text-on-path</code> JSON 片段</summary>

```json
{"card":"type-assembly-moves","style":"text-on-path","durationSeconds":5.3,"props":{"title":"你的产品主标题","subtitle":"曲线有语义时（增长线/流程线）","accentColor":"#285444"}}
```

</details>

<a id="card-type-entrance-moves"></a>
<a id="style-letter-drop-physics"></a>
### `type-entrance-moves`

![letter-drop-physics 4格过程预览](../assets/card-previews/letter-drop-physics.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高（物理趣味）
- **画面怎么演**：标题文字入场一式——letter-drop-physics 字符坠落（重力砸落、弹跳、歪斜站定，最后一拍集体立正归位）
- **什么时候选它**：轻松调性开场；"活物感"的标题破冰
- **实战提示词示例**（可直接复制改字）：
  > 用 `letter-drop-physics` 做一个 5.0 秒文字镜头：围绕「轻松调性开场；活物感的标题破冰」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>letter-drop-physics</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"type-entrance-moves","style":"letter-drop-physics","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"轻松调性开场；活物感的标题破冰","accentColor":"#285444"}}
```

- **时序参考**：单式 5s（含 hold 与静止收尾；动作段 ~116f，demo 150f）
- **导演意图**：标题入场库内已有打字机（沉稳文档感）和集结系（字从别处汇聚），本卡补 物理喜剧感——字符从天而降、砸地弹跳、歪歪扭扭站定，最后一拍 集体立正归位，适合轻松调性的开场破冰（demo 让品牌名「Shotcraft」砸落站定， 副标题「Every shot lands on the beat.」随归位一拍浮出）。标题入场同片 ≤2 种（P4）。

</details>

<a id="card-type-rhythm-sync"></a>
### `type-rhythm-sync`（含 2 个变体样式）

- **家族共性**：文字随声同步两式——font-weight-pump 字重脉冲（笔画随鼓点变粗弹回）与 karaoke-fill-sync 卡拉OK填色（词随旁白逐个点亮）
- **适用场景**：标题/标语与音轨强绑定的段落；A 绑节拍（鼓点），B 绑语音（旁白逐词） · **能量**：A 高（蹦迪感）/ B 中（跟读引导）

<a id="style-font-weight-pump"></a>
#### 变体 `font-weight-pump`

![font-weight-pump 4格过程预览](../assets/card-previews/font-weight-pump.jpg)

- **默认时长**：`5.5s`（165f @ 30fps）
- **动作亮点**：命中帧笔画瞬间变粗（stroke+字重跳变），~10f 衰减弹回；重音拍额外撑宽 8%
- **优先场景**：音乐驱动的高能段；标题当低音炮
- **实战提示词示例**：
  > 用 `font-weight-pump` 做一个 5.5 秒文字镜头：围绕「音乐驱动的高能段；标题当低音炮」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>font-weight-pump</code> JSON 片段</summary>

```json
{"card":"type-rhythm-sync","style":"font-weight-pump","durationSeconds":5.5,"props":{"title":"你的产品主标题","subtitle":"音乐驱动的高能段；标题当低音炮","accentColor":"#285444"}}
```

</details>

<a id="style-karaoke-fill-sync"></a>
#### 变体 `karaoke-fill-sync`

![karaoke-fill-sync 4格过程预览](../assets/card-previews/karaoke-fill-sync.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：每词深色从左到右填亮，进度跟语速，读完保持；活跃词下带读指下划线
- **优先场景**：旁白/口播强调段；多词标语的视线引导
- **实战提示词示例**：
  > 用 `karaoke-fill-sync` 做一个 5.0 秒文字镜头：围绕「旁白/口播强调段；多词标语的视线引导」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>karaoke-fill-sync</code> JSON 片段</summary>

```json
{"card":"type-rhythm-sync","style":"karaoke-fill-sync","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"旁白/口播强调段；多词标语的视线引导","accentColor":"#285444"}}
```

</details>

<a id="card-typewriter-moves"></a>
<a id="style-error-retype"></a>
### `typewriter-moves`

![error-retype 4格过程预览](../assets/card-previews/error-retype.jpg)

- **默认时长 / 能量**：`5.3s`（160f @ 30fps） · 中低
- **画面怎么演**：打字机 error-retype——误删重打的"改口"三幕剧：打出平庸词 → 犹豫 → 退格删掉 → 更快打出卖点词
- **什么时候选它**：slogan 字卡的"改口"戏；否定式文案
- **实战提示词示例**（可直接复制改字）：
  > 用 `error-retype` 做一个 5.3 秒文字镜头：围绕「slogan 字卡的改口戏；否定式文案」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>error-retype</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"typewriter-moves","style":"error-retype","durationSeconds":5.3,"props":{"title":"你的产品主标题","subtitle":"slogan 字卡的改口戏；否定式文案","accentColor":"#285444"}}
```

- **时序参考**：~5.3s（160f）
- **导演意图**：打字是唯一自带时间性的文字入场——字符一个个到来本身就是节奏， 不需要额外动效。A 式把打字当**独白**：逐字打出平庸词 （demo 眉题 Introducing video-shotcraft 下的 "just a slideshow"）→ 停顿犹豫 → 退格删掉 → 更快打出卖点词（"your cinematic crew"），犹豫-否定-宣言的 三幕剧，戏全在三档速度差里。

</details>

<a id="card-vertical-word-roll-blur-cycle"></a>
<a id="style-vertical-word-roll-blur-cycle"></a>
### `vertical-word-roll-blur-cycle`

![vertical-word-roll-blur-cycle 4格过程预览](../assets/card-previews/vertical-word-roll-blur-cycle.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（稳定三拍，无峰值）
- **画面怎么演**：句尾词换成竖向滚轮，3 次换词各 0.55s（outQuint 七成 + outBack 三成，前快后极慢带微过冲），相邻行按距离上垂直 blur 与灰度，中心词落定瞬间从灰染成强调色
- **什么时候选它**："Crafted for ___" / "Built for ___" 这类句干 + 受众/对象列举的一句话卖点；浅底品牌片的干净一拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `vertical-word-roll-blur-cycle` 做一个 5.0 秒文字镜头：围绕「Crafted for ___ / Built for…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>vertical-word-roll-blur-cycle</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"vertical-word-roll-blur-cycle","style":"vertical-word-roll-blur-cycle","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"Crafted for ___ / Built for ___ 这类句…","accentColor":"#285444"}}
```

- **时序参考**：约 5.0s（150f@30fps：静置 → 3 次换词 → 尾部整组淡出）
- **导演意图**：句尾换词的最优解是滚轮而不是淡入淡出：滚轮自带**方向**（往上翻页）， 观众知道"还有下一个"。这卡的两个身份记号是相邻行的**垂直 blur** （滚轮景深，模拟机械转筒的失焦）和落定时的**染色**（灰→强调色， "这个才是答案"）。句干（demo `Crafted for`）全程纹丝不动——眼睛钉在滚轮上， 句干一晃列举感就散。

</details>

<a id="card-word-relay-filmstrip"></a>
<a id="style-word-relay-filmstrip"></a>
### `word-relay-filmstrip`

![word-relay-filmstrip 4格过程预览](../assets/card-previews/word-relay-filmstrip.jpg)

- **默认时长 / 能量**：`6.0s`（180f @ 30fps） · 中低（编辑部气质，节奏靠切词的"咔哒"感）
- **画面怎么演**：左列黑白相间等高页面卡步进滚动（焦点卡全亮、邻卡离焦压暗）、右侧衬线大词原位接力（名词恒定+动词轮换）——切词瞬间才滚动一格，词块垂直中心与当前页面卡中点精确对齐
- **什么时候选它**："一个主体 × 多种能力"的枚举段（Shotcraft frames/builds/ships…）；作品集/案例流展示；产品多场景巡礼
- **实战提示词示例**（可直接复制改字）：
  > 用 `word-relay-filmstrip` 做一个 6.0 秒文字镜头：围绕「一个主体 × 多种能力的枚举段（Shotcraft f…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>word-relay-filmstrip</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"word-relay-filmstrip","style":"word-relay-filmstrip","durationSeconds":6,"props":{"title":"你的产品主标题","subtitle":"一个主体 × 多种能力的枚举段（Shotcraft frames/bu…","accentColor":"#285444"}}
```

- **时序参考**：每词期 ~1.5–2s × 3–4 词；demo 180f（6s）
- **导演意图**：左边是证据（页面截图胶片），右边是论点（大词）：动词换一次， 胶片就步进一格给出新证据——文字与画面互为注脚。命门是**步进制**： 左列平时完全静止，只在切词瞬间滚动一格（滚动=换证据的机械动作）， 持续滚动会让左列沦为背景装饰、切词失去"咔哒"感。第二命门是 **对齐**：大词块垂直中心必须与当前页面卡中点精确对齐（像素级）， 歪了整个版式的"编辑部严谨感"就塌了。

</details>

<a id="card-word-relay-geometry"></a>
<a id="style-word-relay-geometry"></a>
### `word-relay-geometry`

![word-relay-geometry 4格过程预览](../assets/card-previews/word-relay-geometry.jpg)

- **默认时长 / 能量**：`6.0s`（180f @ 30fps） · 中高（三拍推进 + 全程几何运动 + 背景粒子，无静止帧）
- **画面怎么演**：三个利益词各带一套专属几何接力——虚线大圆减速自转 + 彗星弧飞跑 → 三实线圆 trim 依次生长后收拢咬紧 → 镀铬金属 sheen 扫过后一拍收成纯白；旧词缩到 0.86 淡出，新词描边→填充揭示
- **什么时候选它**：三点式利益陈述（更快/更好/更强）；品牌价值观段落；需要"一词一世界"的中段推进
- **实战提示词示例**（可直接复制改字）：
  > 用 `word-relay-geometry` 做一个 6.0 秒文字镜头：围绕「三点式利益陈述（更快/更好/更强）；品牌价值观段落；需…」，主标题写「让团队效率翻倍」，副标点出核心数据或行动呼吁。

<details>
<summary>展开 <code>word-relay-geometry</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"word-relay-geometry","style":"word-relay-geometry","durationSeconds":6,"props":{"title":"你的产品主标题","subtitle":"三点式利益陈述（更快/更好/更强）；品牌价值观段落；需要一词一世界的中…","accentColor":"#285444"}}
```

- **时序参考**：约 6.0s（180f@30fps：三段各 ≈60f，段间重叠 6f）
- **导演意图**：三点式利益陈述最容易做成三张字卡硬切。接力的做法是给每个词配一套 **只属于它的几何**：虚线圆是"在转"（快）、三圆相扣并收拢是"互相咬合"（紧 / 好）、 金属扫光是"材质硬"（强）——几何本身就在替形容词做论证。第三个词 留了升格待遇（sheen 扫光 + 收白），因为它是结论。背景微尘、共用舞台光与底部 三段进度条把三拍缝成一个连续空间，不然还是三张卡。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="ui-entrance"></a>
## UI Entrance（界面入场）

> 让产品截图、卡片墙、集成图谱或列表面板以符合真实物理与空间关系的方式登场。（共 **21 张卡 / 22 个样式**）

### ui-entrance 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`avatar-bracket-carousel`](#style-avatar-bracket-carousel) | <img src="../assets/card-previews/avatar-bracket-carousel.jpg" width="440" alt="avatar-bracket-carousel 4格过程预览"> | 一个位置，多种角色的能力枚举；团队/身份/预设/人格类产品的核心一句话镜头 | `5.2s`<br>中 |
| [`bezier-source-converge-merge`](#style-bezier-source-converge-merge) | <img src="../assets/card-previews/bezier-source-converge-merge.jpg" width="440" alt="bezier-source-converge-merge 4格过程预览"> | 多源整合/统一接入/数据汇聚的核心机制镜头；集成、聚合、单一入口类产品的说明段落 | `5.6s`<br>中 |
| [`card-stack`](#style-card-stack) | <img src="../assets/card-previews/card-stack.jpg" width="440" alt="card-stack 4格过程预览"> | **清透浅灰 · 一摞变扇面**<br>展示 5–9 个模板/特性/插件：从底部快速叠成一摞，再一键摊成扇面并抽出中心主角卡 | `5.0s`<br>中高 |
| [`carousel-3d`](#style-carousel-3d) | <img src="../assets/card-previews/carousel-3d.jpg" width="440" alt="carousel-3d 4格过程预览"> | 作品集/模板库/集成清单的循环展示；需要无缝 loop 的背景拍或落地页 hero | `5.6s`<br>中 |
| [`cloner-depth-echo`](#style-cloner-depth-echo) | <img src="../assets/card-previews/cloner-depth-echo.jpg" width="440" alt="cloner-depth-echo 4格过程预览"> | 多副本/多租户/规模感/批量处理卖点；一镜讲完一个=很多 | `4.6s`<br>中 |
| [`deck-deal-flyin`](#style-deck-deal-flyin) | <img src="../assets/card-previews/deck-deal-flyin.jpg" width="440" alt="deck-deal-flyin 4格过程预览"> | 展示内容量大/源源不断汇入的列表页与卡片墙；建立信息密度的第一印象 | `5.0s`<br>高 |
| [`doc-park-left-pill-deal`](#style-doc-park-left-pill-deal) | <img src="../assets/card-previews/doc-park-left-pill-deal.jpg" width="440" alt="doc-park-left-pill-deal 4格过程预览"> | 旁白驱动的分析结论逐条给出段落；文档理解、推荐理由、审阅意见类产品的核心说明镜头 | `5.8s`<br>低 |
| [`draw-svg-trace`](#style-draw-svg-trace) | <img src="../assets/card-previews/draw-svg-trace.jpg" width="440" alt="draw-svg-trace 4格过程预览"> | 单个卡片/图表/标题的被点名入场；元素级手法（整页级蓝图描线归 wall-reveal… | `4.4s`<br>中 |
| [`contact-shadow-lift`](#style-contact-shadow-lift) | <img src="../assets/card-previews/contact-shadow-lift.jpg" width="440" alt="contact-shadow-lift 4格过程预览"> | 逐张点名强调；2.5D 段落的离面铺垫 | `5.0s`<br>A 低中 |
| [`integration-hub-map`](#style-integration-hub-map) | <img src="../assets/card-previews/integration-hub-map.jpg" width="440" alt="integration-hub-map 4格过程预览"> | 集成/生态能力段（一个产品连一切）；版本翻新叙事（旧页翻成新页）；暗场霓虹调性的功能高潮 | `5.0s`<br>中高 |
| [`list-reveal`](#style-list-reveal) | <img src="../assets/card-previews/list-reveal.jpg" width="440" alt="list-reveal 4格过程预览"> | 导航/侧边栏/设置面板的入场；任何界面自己长出来的 UI 段落，也适合做旁白铺垫时的低… | `4.0s`<br>低 |
| [`list-stack-press`](#style-list-stack-press) | <img src="../assets/card-previews/list-stack-press.jpg" width="440" alt="list-stack-press 4格过程预览"> | feed/雷达/收件箱类每天有新东西的镜头；强调持续积累的资产列表 | `2.9s`<br>中 |
| [`neon-frame-forerun`](#style-neon-frame-forerun) | <img src="../assets/card-previews/neon-frame-forerun.jpg" width="440" alt="neon-frame-forerun 4格过程预览"> | 暗场品牌片里给 UI 面板做登场仪式（框先到、内容后落）；功能区首次亮相；霓虹/赛博调… | `4.7s`<br>中高 |
| [`neon-frame-orbit-drop`](#style-neon-frame-orbit-drop) | <img src="../assets/card-previews/neon-frame-orbit-drop.jpg" width="440" alt="neon-frame-orbit-drop 4格过程预览"> | 单页 UI 的一次性隆重登场（与巡礼/逐区亮相相对）；暗场霓虹调性段落的主视觉揭幕；n… | `4.7s`<br>中高 |
| [`page-waterfall-wall`](#style-page-waterfall-wall) | <img src="../assets/card-previews/page-waterfall-wall.jpg" width="440" alt="page-waterfall-wall 4格过程预览"> | 多页面/多功能/多模板体量感段落；montage 中段铺陈或 intro 后的产品广度… | `5.0s`<br>中 |
| [`product-card-progressive-assemble`](#style-product-card-progressive-assemble) | <img src="../assets/card-previews/product-card-progressive-assemble.jpg" width="440" alt="product-card-progressive-assemble 4格过程预览"> | 商品/条目详情页的能力展示；结构化抽取自动填充数据自己长出来类叙事的主镜头 | `5.7s`<br>中 |
| [`radial-wave`](#style-radial-wave) | <img src="../assets/card-previews/radial-wave.jpg" width="440" alt="radial-wave 4格过程预览"> | 产品/品牌开场的系统上电一拍；也用作数据网格、节点地图、覆盖范围类叙事的建立镜头 | `3.8s`<br>中高 |
| [`research-card-stack-scroll`](#style-research-card-stack-scroll) | <img src="../assets/card-previews/research-card-stack-scroll.jpg" width="440" alt="research-card-stack-scroll 4格过程预览"> | 读了大量资料/处理了海量文档的量级交代；研究类、检索类、批处理类产品的能力镜头 | `4.8s`<br>中高 |
| [`row-embed`](#style-row-embed) | <img src="../assets/card-previews/row-embed.jpg" width="440" alt="row-embed 4格过程预览"> | 结构化数据长进页面的详情页/列表镜头；行级内容的批量入场 | `2.3s`<br>中 |
| [`value-stagger-gradient`](#style-value-stagger-gradient) | <img src="../assets/card-previews/value-stagger-gradient.jpg" width="440" alt="value-stagger-gradient 4格过程预览"> | 技法演示与参数化能力的展示镜头；也可直接当数据/频谱/均衡器类界面的入场 | `5.0s`<br>中高 |
| [`bento-light-up`](#style-bento-light-up)<br><sub>所属卡：`wall-reveal-moves`</sub> | <img src="../assets/card-previews/bento-light-up.jpg" width="440" alt="bento-light-up 4格过程预览"> | 内容庄重/暗场品牌段；节奏沉稳的功能总览 | `5.0s`<br>中 |
| [`wireframe-draw-on`](#style-wireframe-draw-on)<br><sub>所属卡：`wall-reveal-moves`</sub> | <img src="../assets/card-previews/wireframe-draw-on.jpg" width="440" alt="wireframe-draw-on 4格过程预览"> | 从设计到实物/从想法到产品叙事；产品首次整体亮相 | `5.0s`<br>中 |

<a id="card-avatar-bracket-carousel"></a>
<a id="style-avatar-bracket-carousel"></a>
### `avatar-bracket-carousel`

![avatar-bracket-carousel 4格过程预览](../assets/card-previews/avatar-bracket-carousel.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 中（三次等距切换构成稳定节拍器，对焦框脉冲是唯一装饰性动作）
- **画面怎么演**："Your ___ agent" 填空排版，四角对焦框钉在句中不动，头像队列在框内垂直 spring 轮换三次，入框放大清晰、出框按距离缩小淡化模糊，角色标签同步更换，切换瞬间对焦框呼吸 7%
- **什么时候选它**："一个位置，多种角色"的能力枚举；团队/身份/预设/人格类产品的核心一句话镜头
- **实战提示词示例**（可直接复制改字）：
  > 用 `avatar-bracket-carousel` 做一个 5.2 秒界面入场：用于「一个位置，多种角色的能力枚举；团队/身份/预设/人格类…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>avatar-bracket-carousel</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"avatar-bracket-carousel","style":"avatar-bracket-carousel","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"一个位置，多种角色的能力枚举；团队/身份/预设/人格类产品的核心一句话…","accentColor":"#285444"}}
```

- **时序参考**：约 5.2s（156f@30fps）
- **导演意图**："我们的 agent 能当导演、剪辑、动画师、音效师"列成四行就是一张清单。塞进一句话的一个槽位里， 它变成一个承诺加四次证明：句子不动，只有槽里的人在换。四角对焦框是这个手法的关键 ——它不参与轮换，但它把观众的眼睛钉死在那 92×92 的方框里，所以四次更换才读作 "同一个位置"而不是"四张头像飘过"。

</details>

<a id="card-bezier-source-converge-merge"></a>
<a id="style-bezier-source-converge-merge"></a>
### `bezier-source-converge-merge`

![bezier-source-converge-merge 4格过程预览](../assets/card-previews/bezier-source-converge-merge.jpg)

- **默认时长 / 能量**：`5.6s`（168f @ 30fps） · 中（长镜慢速推进，靠数据包滑行维持活性；吞并瞬间是唯一小高点）
- **画面怎么演**：左侧四个来源节点各有一条细贝塞尔曲线连向右侧同一汇聚点，曲线先错峰由左向右 draw-on，节点沿自己的曲线滑向汇聚点并三段式加速缩小到消失，强调色数据包全程沿路径滑行，吞并完成后曲线从左端反向擦除只留品牌标志（demo：白瓷圆片托 video-shotcraft 镜刻标志）
- **什么时候选它**："多源整合/统一接入/数据汇聚"的核心机制镜头；集成、聚合、单一入口类产品的说明段落
- **实战提示词示例**（可直接复制改字）：
  > 用 `bezier-source-converge-merge` 做一个 5.6 秒界面入场：用于「多源整合/统一接入/数据汇聚的核心机制镜头；集成、聚合…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>bezier-source-converge-merge</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"bezier-source-converge-merge","style":"bezier-source-converge-merge","durationSeconds":5.6,"props":{"title":"你的产品主标题","subtitle":"多源整合/统一接入/数据汇聚的核心机制镜头；集成、聚合、单一入口类产品…","accentColor":"#285444"}}
```

- **时序参考**：约 5.6s（168f@30fps）
- **导演意图**："我们把四个来源统一了"是一句抽象话。这个动效把它变成可看的物理过程：先建立四条独立 的通路（draw-on 是"连上了"），再让四个来源真的顺着通路走进同一个点并被吸进去（缩小 到 0 是"被吞并"），最后擦掉通路只留品牌标志（"现在只有一个"）。三段叙事各自有明确的 起止，观众不需要旁白就能读出因果。

</details>

<a id="card-card-stack"></a>
<a id="style-card-stack"></a>
### `card-stack`

![card-stack 4格过程预览](../assets/card-previews/card-stack.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高（入场是连续小爆发，展开段收成一次平滑的整体动作）
- **画面怎么演**：一组模板卡（demo 9 张）从屏幕下方逐张 spring 弹入、越落越快叠成一摞，全员落位后整摞一次性展成扇面——每张按序号偏转 6.5°、横移 138px，最后中心卡被抽出
- **什么时候选它**：需要交代"我们有一组东西"的产品段落；卡片墙/模板库/方案列表的建立镜头，也能当 logo 前的一拍蓄势
- **推荐接棒下一镜**：`outro-group-photo-launch / input-morph-assemble`
- **实战提示词示例**（可直接复制改字）：
  > 用 card-stack 做一个 5 秒特性展示：7 张核心功能卡片从底部依次弹簧弹入叠成一摞，随后整摞一次性展成扇面并抽出居中主打卡片，顶部落版总标题。

<details>
<summary>展开 <code>card-stack</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"card-stack","style":"card-stack","durationSeconds":5,"props":{"title":"Start from a recipe.","subtitle":"Everything ready out of the box","accentColor":"#2563eb"}}
```

- **时序参考**：约 5.0s（150f@30fps）
- **导演意图**：一摞卡先聚成一个物体，再摊开成一组物体——顺序很关键：先给"整体"再给"个体"。 观众第一眼记住的是有分量的一摞（数量感），第二眼才看清每张不一样（多样性）。 展开动作留到最后一次性完成，是为了不和入场的节拍打架。

</details>

<a id="card-carousel-3d"></a>
<a id="style-carousel-3d"></a>
### `carousel-3d`

![carousel-3d 4格过程预览](../assets/card-previews/carousel-3d.jpg)

- **默认时长 / 能量**：`5.6s`（168f @ 30fps） · 中（可无限循环的稳态运动，每 45° 一次停靠给出节拍）
- **画面怎么演**：8 张卡排成圆环整环自转一圈（匀速底 + 每 45° 一次停靠的分步），每卡只绕 Y 公转、自身 billboard 朝外，正反两层同向贴图配 backface-visibility:hidden 保证任何时刻都正立不倒置，正前方卡被点亮、环下字幕随之换字，相机全程钉在浅俯角
- **什么时候选它**：作品集/模板库/集成清单的循环展示；需要无缝 loop 的背景拍或落地页 hero
- **实战提示词示例**（可直接复制改字）：
  > 用 `carousel-3d` 做一个 5.6 秒界面入场：用于「作品集/模板库/集成清单的循环展示；需要无缝 loop…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>carousel-3d</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"carousel-3d","style":"carousel-3d","durationSeconds":5.6,"props":{"title":"你的产品主标题","subtitle":"作品集/模板库/集成清单的循环展示；需要无缝 loop 的背景拍或落地…","accentColor":"#285444"}}
```

- **时序参考**：约 5.6s（168f@30fps）
- **导演意图**：展示"一组东西"最省事的办法是排成一排横滑，但横滑有起点和终点。环形没有——它天然 循环，观众看多久都不会觉得"放完了"。这张卡真正要解决的是环形 carousel 最容易翻车 的点：卡片背面。方案是双面同向贴图，所以从环内看和从环外看是同一张正立的卡，环转一圈 不会有任何一帧出现镜像或倒置。

</details>

<a id="card-cloner-depth-echo"></a>
<a id="style-cloner-depth-echo"></a>
### `cloner-depth-echo`

![cloner-depth-echo 4格过程预览](../assets/card-previews/cloner-depth-echo.jpg)

- **默认时长 / 能量**：`4.6s`（138f @ 30fps） · 中（陈列-收束型）
- **画面怎么演**：克隆纵队——主卡瞬间"复印"出 7 个半透明分身沿斜向纵深排开成队，停一拍后全体加速吸回本体合一+弹跳
- **什么时候选它**："多副本/多租户/规模感/批量处理"卖点；一镜讲完"一个=很多"
- **实战提示词示例**（可直接复制改字）：
  > 用 `cloner-depth-echo` 做一个 4.6 秒界面入场：用于「多副本/多租户/规模感/批量处理卖点；一镜讲完一个=很多」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>cloner-depth-echo</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"cloner-depth-echo","style":"cloner-depth-echo","durationSeconds":4.6,"props":{"title":"你的产品主标题","subtitle":"多副本/多租户/规模感/批量处理卖点；一镜讲完一个=很多","accentColor":"#285444"}}
```

- **时序参考**：138f（约 4.6s）
- **导演意图**：Spline/C4D Cloner 语汇的 UI 翻译：一张主卡"啪"地复印出 7 个克隆体 沿 Z 轴向后等距排开（间隔 250px、透明度 100%→28% 递减、越远越只剩轮廓）， 错峰弹出成纵队；停 ~32f 让观众数得清"有很多个"；然后全体 ease-in 加速吸回 本体合一，合体瞬间本体弹 1.06x 收束。demo 把"一个=很多"落到具体卖点： 一张 video-shotcraft 渲染卡（launch-film）×8 个镜头，合体时卡底 8 个镜头位同时点亮，标题落「One prompt. / Eight shots.」。与 depth-layer-moves 视差 （不同内容分层）分工：这是**同一内容**的等距重影阵列，语义是规模 不是空间。

</details>

<a id="card-deck-deal-flyin"></a>
<a id="style-deck-deal-flyin"></a>
### `deck-deal-flyin`

![deck-deal-flyin 4格过程预览](../assets/card-previews/deck-deal-flyin.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 高（节奏爬升段主力，不放开场第一镜）
- **画面怎么演**：暗色石墨桌面上的实体牌堆特写环绕开局，灯从牌堆亮到旁边的页面板，一摞卡像发牌一样硬加速甩进网格，相机追着发牌升起后仰、落在整块满板的跑道式俯瞰上定格
- **什么时候选它**：展示"内容量大/源源不断汇入"的列表页与卡片墙；建立信息密度的第一印象
- **实战提示词示例**（可直接复制改字）：
  > 用 `deck-deal-flyin` 做一个 5.0 秒界面入场：用于「展示内容量大/源源不断汇入的列表页与卡片墙；建立信息密…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>deck-deal-flyin</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"deck-deal-flyin","style":"deck-deal-flyin","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"展示内容量大/源源不断汇入的列表页与卡片墙；建立信息密度的第一印象","accentColor":"#285444"}}
```

- **时序参考**：150f（约 5s：0–36 牌堆特写 + 预备，36–~101 发牌，108–150 满板 hold）
- **导演意图**：先给悬念（这一摞是什么？），再给答案（是几十个项目，它们自己飞进页面各就各位）。观众要感受到"东西源源不断地涌进来"，每张卡带着急迫感砸到位。

</details>

<a id="card-doc-park-left-pill-deal"></a>
<a id="style-doc-park-left-pill-deal"></a>
### `doc-park-left-pill-deal`

![doc-park-left-pill-deal 4格过程预览](../assets/card-previews/doc-park-left-pill-deal.jpg)

- **默认时长 / 能量**：`5.8s`（174f @ 30fps） · 低（慢发牌节奏，全片无峰值；靠自动滚动维持活性）
- **画面怎么演**：文档不淡出而是向左滑出只露约 35% 宽并微缩到 0.92，右侧按旁白节奏慢速发牌三张白底描边药丸（outBack 弹入），每张落定后其下方字幕逐词加深、下一张到来前整句淡出，左侧文档全程极缓慢自动滚动保持"正在被读"
- **什么时候选它**：旁白驱动的"分析结论逐条给出"段落；文档理解、推荐理由、审阅意见类产品的核心说明镜头
- **实战提示词示例**（可直接复制改字）：
  > 用 `doc-park-left-pill-deal` 做一个 5.8 秒界面入场：用于「旁白驱动的分析结论逐条给出段落；文档理解、推荐理由、审…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>doc-park-left-pill-deal</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"doc-park-left-pill-deal","style":"doc-park-left-pill-deal","durationSeconds":5.8,"props":{"title":"你的产品主标题","subtitle":"旁白驱动的分析结论逐条给出段落；文档理解、推荐理由、审阅意见类产品的核…","accentColor":"#285444"}}
```

- **时序参考**：约 5.8s（174f@30fps）
- **导演意图**：结论要一条一条给，观众才记得住。但如果把来源文档淡出，结论就变成了空中楼阁——观众 不知道这些话从哪来。这张卡的解法是**让来源留在画面里**：文档靠左驻留只露一截，还在 缓慢滚动（说明它正在被读），右侧的每条结论都是从这份文档里长出来的。发牌节奏刻意慢， 是为了给旁白留出说完一句的时间。

</details>

<a id="card-draw-svg-trace"></a>
<a id="style-draw-svg-trace"></a>
### `draw-svg-trace`

![draw-svg-trace 4格过程预览](../assets/card-previews/draw-svg-trace.jpg)

- **默认时长 / 能量**：`4.4s`（132f @ 30fps） · 中
- **画面怎么演**：描边生长圈注——一条带笔头的墨线沿元素轮廓跑一圈把它"画"出来，闭合瞬间闪黑交棒、内容淡入；同套路可给标题画下划线
- **什么时候选它**：单个卡片/图表/标题的被点名入场；元素级手法（整页级蓝图描线归 wall-reveal-moves B 式）
- **实战提示词示例**（可直接复制改字）：
  > 用 `draw-svg-trace` 做一个 4.4 秒界面入场：用于「单个卡片/图表/标题的被点名入场；元素级手法（整页级蓝…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>draw-svg-trace</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"draw-svg-trace","style":"draw-svg-trace","durationSeconds":4.4,"props":{"title":"你的产品主标题","subtitle":"单个卡片/图表/标题的被点名入场；元素级手法（整页级蓝图描线归 wal…","accentColor":"#285444"}}
```

- **时序参考**：132f（预告 10f + 描边 40f + 闪黑交棒 16f + 下划线 18f + hold 40f，约 4.4s）
- **导演意图**："画出来"是纸墨审美里最顺手的入场隐喻：元素不是飞进来也不是淡进来， 而是被一支看不见的笔当场描出来。库内 wall-reveal-moves B 式已有整页 蓝图版（全屏线框逐段画+区域点亮），本卡是它的**元素级特写版**—— 一条线、一个主体、一次闭合，笔头可见、方向可读，适合"接下来讲它" 的点名时刻。第二用法是标题下划线生长：同一套路 18f 短版，给重点词 一笔手绘强调，与马克笔审美 token 天然同族。

</details>

<a id="card-element-body-moves"></a>
<a id="style-contact-shadow-lift"></a>
### `element-body-moves`

![contact-shadow-lift 4格过程预览](../assets/card-previews/contact-shadow-lift.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · A 低中
- **画面怎么演**：元素身体感——contact-shadow-lift 接触阴影离面抬升：卡抬起时桌上的阴影同步放大变淡，纸片离桌被阴影证明
- **什么时候选它**：逐张点名强调；2.5D 段落的离面铺垫
- **实战提示词示例**（可直接复制改字）：
  > 用 `contact-shadow-lift` 做一个 5.0 秒界面入场：用于「逐张点名强调；2.5D 段落的离面铺垫」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>contact-shadow-lift</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"element-body-moves","style":"contact-shadow-lift","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"逐张点名强调；2.5D 段落的离面铺垫","accentColor":"#285444"}}
```

- **时序参考**：A 150f 5s
- **导演意图**：库内运动卡全在管"位置在变"——飞入、滑动、弹跳，元素本身始终是刚体。 这一式管**身体在变**：给悬浮一个可信的证据——卡抬起时正下方阴影同步放大变淡， 纸片离桌，staging 法则给 2.5D 运镜垫的物理台词。与 CameraMotionBlur 的区别： 快门拖影是相机的事，离面抬升是身体的事。

</details>

<a id="card-integration-hub-map"></a>
<a id="style-integration-hub-map"></a>
### `integration-hub-map`

![integration-hub-map 4格过程预览](../assets/card-previews/integration-hub-map.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高（翻面是爆点，输送段是余韵）
- **画面怎么演**：旧页面一次性快翻 180°（侧棱瞬间亮闪）落成新中枢页，五个集成 app 图标同帧弹现、随即五条彩虹光管同帧齐连，光管内输送脉冲持续流动——"翻开新一页，生态一齐接入"
- **什么时候选它**：集成/生态能力段（一个产品连一切）；版本翻新叙事（旧页翻成新页）；暗场霓虹调性的功能高潮
- **实战提示词示例**（可直接复制改字）：
  > 用 `integration-hub-map` 做一个 5.0 秒界面入场：用于「集成/生态能力段（一个产品连一切）；版本翻新叙事（旧页…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>integration-hub-map</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"integration-hub-map","style":"integration-hub-map","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"集成/生态能力段（一个产品连一切）；版本翻新叙事（旧页翻成新页）；暗场…","accentColor":"#285444"}}
```

- **时序参考**：前摇 ~0.5s + 快翻 ~1.2s + 图标齐现 → 光管齐连两拍 ~0.7s + 输送呼吸 ≥1.5s；全段 4.5–5s
- **导演意图**：翻面是"换时代"：旧文档页整个翻转 180° 得到新中枢页——必须是 完整翻面不是转个角度（判例），翻的动作**快翻+尾段减速**、一口气 完成无分段停顿（"匀速"判例：用户说的匀速=无停顿，不是字面 linear；90° 侧棱停顿版被裁）。侧棱时刻只"闪一下"（1–3f 脉冲， 长光晕平台被裁）。接入是**两拍制**：五图标同帧弹现（第一拍）→ 五管同帧起画齐连（第二拍）——齐，才读作"生态一次到位"；错峰 逐个连读作逐个谈判（两轮被裁）。连通后光管内亮脉冲沿图标→中枢 方向持续循环，"输送感"是终态的生命。

</details>

<a id="card-list-reveal"></a>
<a id="style-list-reveal"></a>
### `list-reveal`

![list-reveal 4格过程预览](../assets/card-previews/list-reveal.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 低（稳定节拍，无峰值；靠漂移维持画面不死）
- **画面怎么演**：垂直菜单 6 项按 10f 的间隔依次 scale 找位、软 back 轻微过冲落定，同时整个列表容器全程匀速上移——逐项入场与整体漂移是两层不相干的运动
- **什么时候选它**：导航/侧边栏/设置面板的入场；任何"界面自己长出来"的 UI 段落，也适合做旁白铺垫时的低能量底
- **实战提示词示例**（可直接复制改字）：
  > 用 `list-reveal` 做一个 4.0 秒界面入场：用于「导航/侧边栏/设置面板的入场；任何界面自己长出来的 U…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>list-reveal</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"list-reveal","style":"list-reveal","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"导航/侧边栏/设置面板的入场；任何界面自己长出来的 UI 段落，也适合…","accentColor":"#285444"}}
```

- **时序参考**：约 4s（120f@30fps）
- **导演意图**：列表逐项淡入是最容易做得死板的一类动效：每项动完就停，画面在两项之间是完全静止的。 这张卡的解法是给容器加一层与逐项入场无关的慢速漂移——局部在"找位"，整体在"呼吸"。 观众读得清每一项，同时画面从头到尾没有一帧是钉死的。

</details>

<a id="card-list-stack-press"></a>
<a id="style-list-stack-press"></a>
### `list-stack-press`

![list-stack-press 4格过程预览](../assets/card-previews/list-stack-press.jpg)

- **默认时长 / 能量**：`2.9s`（88f @ 30fps） · 中
- **画面怎么演**：列表卡从画面底部逐张飞上摞起，每张落地压弹整摞、计数器同步跳一格
- **什么时候选它**：feed/雷达/收件箱类"每天有新东西"的镜头；强调持续积累的资产列表
- **实战提示词示例**（可直接复制改字）：
  > 用 `list-stack-press` 做一个 2.9 秒界面入场：用于「feed/雷达/收件箱类每天有新东西的镜头；强调持续积…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>list-stack-press</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"list-stack-press","style":"list-stack-press","durationSeconds":2.9,"props":{"title":"你的产品主标题","subtitle":"feed/雷达/收件箱类每天有新东西的镜头；强调持续积累的资产列表","accentColor":"#285444"}}
```

- **时序参考**：约 3s（18–88f）
- **导演意图**："堆叠有重量"：每张新卡落上来，已落定的整摞被压下再弹回——观众从物理反馈里读出"这是实打实攒下来的东西"。计数器同步跳格把数量感钉死。

</details>

<a id="card-neon-frame-forerun"></a>
<a id="style-neon-frame-forerun"></a>
### `neon-frame-forerun`

![neon-frame-forerun 4格过程预览](../assets/card-previews/neon-frame-forerun.jpg)

- **默认时长 / 能量**：`4.7s`（140f @ 30fps） · 中高（三层动作叠进，但都服务同一次登场）
- **画面怎么演**：强透视直角霓虹框自左缘两头奔画先行成型，页面在框内由暗转亮，同时框内组件/文字从 3D 上空带同形软影错峰贴落、随页面点亮同步完成贴合，背景霓虹群（demo 为同形框纵深回声隧道）终段熄灭让位
- **什么时候选它**：暗场品牌片里给 UI 面板做"登场仪式"（框先到、内容后落）；功能区首次亮相；霓虹/赛博调性的段落开场
- **实战提示词示例**（可直接复制改字）：
  > 用 `neon-frame-forerun` 做一个 4.7 秒界面入场：用于「暗场品牌片里给 UI 面板做登场仪式（框先到、内容后落…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>neon-frame-forerun</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"neon-frame-forerun","style":"neon-frame-forerun","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"暗场品牌片里给 UI 面板做登场仪式（框先到、内容后落）；功能区首次亮…","accentColor":"#285444"}}
```

- **时序参考**：框奔画 ~0.7s + 点亮&贴落 ~2.7s + 背景熄灭收束 ~1s；全段 4–4.7s（demo 140f）
- **导演意图**：先立框后填肉：霓虹线框像跑道灯一样两头奔画圈出位置，宣告 "这里要出现东西"；页面在框内由暗转亮的同时，组件从空中带影 贴落——观众看见界面被"安放"进框里。三层动作（框奔画/页面点亮/ 组件贴落）必须**同步咬合**：贴落进程与点亮进程同步推进、稍滞后 收尾，框光最终并入面板辉光。背景霓虹管群终段熄灭，把亮度让给 主角完成收束。

</details>

<a id="card-neon-frame-orbit-drop"></a>
<a id="style-neon-frame-orbit-drop"></a>
### `neon-frame-orbit-drop`

![neon-frame-orbit-drop 4格过程预览](../assets/card-previews/neon-frame-orbit-drop.jpg)

- **默认时长 / 能量**：`4.7s`（140f @ 30fps） · 中高（一次性的大动作，落定即静）
- **画面怎么演**：霓虹框先行描框后，镜头绕页面左→右弧线旋转，页面全部组件/文字**同帧**从空中往下贴合（同形软影同步收敛）——整体登场式的框内安放
- **什么时候选它**：单页 UI 的一次性隆重登场（与巡礼/逐区亮相相对）；暗场霓虹调性段落的主视觉揭幕；neon-frame-forerun 的姊妹镜
- **实战提示词示例**（可直接复制改字）：
  > 用 `neon-frame-orbit-drop` 做一个 4.7 秒界面入场：用于「单页 UI 的一次性隆重登场（与巡礼/逐区亮相相对）；…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>neon-frame-orbit-drop</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"neon-frame-orbit-drop","style":"neon-frame-orbit-drop","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"单页 UI 的一次性隆重登场（与巡礼/逐区亮相相对）；暗场霓虹调性段落…","accentColor":"#285444"}}
```

- **时序参考**：描框 ~0.5s + 旋转&同时贴落 ~2.5s + 落定 ~1s；全段 ~4.7s（140f，旋转到 128f 收住后留落定）
- **导演意图**：neon-frame-forerun 的孪生变体：同样框先行、内容后落，但镜头 不是固定的——从页面左侧视角连续弧线旋转到右侧视角，旋转进行 的同时全部组件从空中贴落。命门是**同时贴合**：所有组件和文字 同帧起落、同帧贴合、软影同步消失——这是"整体登场"的语法 （判例：错峰版被裁"应该是所有组件和文字同时从空中往下贴合"）。 错峰贴落属于巡礼镜（graze-face-tour），一页一次性亮相 必须齐落，节奏语义不能混用。

</details>

<a id="card-page-waterfall-wall"></a>
<a id="style-page-waterfall-wall"></a>
### `page-waterfall-wall`

![page-waterfall-wall 4格过程预览](../assets/card-previews/page-waterfall-wall.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（流动陈列型）
- **画面怎么演**：页面瀑布墙——真实页面截图切成 3–4 列在 3D 后仰墙面上差速反向无限滚动，视差 + 镜头缓推做"内容多到流不完"的一览
- **什么时候选它**："多页面/多功能/多模板"体量感段落；montage 中段铺陈或 intro 后的产品广度镜头
- **实战提示词示例**（可直接复制改字）：
  > 用 `page-waterfall-wall` 做一个 5.0 秒界面入场：用于「多页面/多功能/多模板体量感段落；montage 中段…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>page-waterfall-wall</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"page-waterfall-wall","style":"page-waterfall-wall","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"多页面/多功能/多模板体量感段落；montage 中段铺陈或 intr…","accentColor":"#285444"}}
```

- **时序参考**：4–6s（无限循环体，时长由段落需要裁）
- **导演意图**：流动式一览：让观众在几秒内"看到很多页面流过"，读感是体量而非细节。 与 outro-group-photo-launch 分工：那是**聚拢式**一览（元素飞来围住 字标定格合影，语义"属于同一产品"），本卡是**流动式**一览（内容持续 流过不定格，语义"还有很多没给你看完"）。 与 wall-reveal-moves 分工：那是整墙**入场动作**，本卡是墙的**持续状态**， 可用那卡入场后交棒本卡续流。

</details>

<a id="card-product-card-progressive-assemble"></a>
<a id="style-product-card-progressive-assemble"></a>
### `product-card-progressive-assemble`

![product-card-progressive-assemble 4格过程预览](../assets/card-previews/product-card-progressive-assemble.jpg)

- **默认时长 / 能量**：`5.7s`（172f @ 30fps） · 中（连续小事件密集排布，无单点爆发；靠前推保持推进感）
- **画面怎么演**：详情卡像被逐字段抓取般自建——一枚"填充光标"领先跳格，图→标题→分类 pill 依次 pop→原价出现后被划线降级、强调色新价 spring 跳出→正文逐行揭示且高亮块由左向右刷过→色卡点亮→按钮填满，整卡全程极慢 scale 前推
- **什么时候选它**：商品/条目详情页的能力展示；"结构化抽取""自动填充""数据自己长出来"类叙事的主镜头
- **实战提示词示例**（可直接复制改字）：
  > 用 `product-card-progressive-assemble` 做一个 5.7 秒界面入场：用于「商品/条目详情页的能力展示；结构化抽取自动填充数据自己…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>product-card-progressive-assemble</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"product-card-progressive-assemble","style":"product-card-progressive-assemble","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"商品/条目详情页的能力展示；结构化抽取自动填充数据自己长出来类叙事的主…","accentColor":"#285444"}}
```

- **时序参考**：约 5.7s（172f@30fps）
- **导演意图**：一张详情卡直接淡入，观众只看到"有一张卡"。逐字段落位则把卡变成一份**正在被填写的 表单**：每个字段各自到位，观众的注意力被牵着走一遍卡的信息结构——图在哪、标题在哪、 价格在哪、正文重点在哪。价格划线降级是全片唯一的语义事件（不是"出现"而是"改变"）， 所以它被安排在中段最显眼的位置。

</details>

<a id="card-radial-wave"></a>
<a id="style-radial-wave"></a>
### `radial-wave`

![radial-wave 4格过程预览](../assets/card-previews/radial-wave.jpg)

- **默认时长 / 能量**：`3.8s`（114f @ 30fps） · 中高（起手爆发一次，波前过后转为常亮低能量底子）
- **画面怎么演**：17×9 圆点阵列按到波源的欧氏距离错峰点亮，每点 scale 过冲到 1.5 再落回常亮，第一道波扫完后第二道亮蓝脉冲从外圈反向收拢回中心
- **什么时候选它**：产品/品牌开场的"系统上电"一拍；也用作数据网格、节点地图、覆盖范围类叙事的建立镜头
- **实战提示词示例**（可直接复制改字）：
  > 用 `radial-wave` 做一个 3.8 秒界面入场：用于「产品/品牌开场的系统上电一拍；也用作数据网格、节点地图…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>radial-wave</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"radial-wave","style":"radial-wave","durationSeconds":3.8,"props":{"title":"你的产品主标题","subtitle":"产品/品牌开场的系统上电一拍；也用作数据网格、节点地图、覆盖范围类叙事…","accentColor":"#285444"}}
```

- **时序参考**：约 3.8s（114f@30fps）
- **导演意图**：把"很多点同时存在"这件静态事实，改写成"能量从一个源头扩散到全体"的动态事实。观众 看到的不是一张点阵图，而是一次通电：中心先亮，亮度像水波推过去，走完之后整张阵列 留在常亮态——为下一拍要放的内容铺好底。第二道反向波是回执，告诉观众这个系统会回应。

</details>

<a id="card-research-card-stack-scroll"></a>
<a id="style-research-card-stack-scroll"></a>
### `research-card-stack-scroll`

![research-card-stack-scroll 4格过程预览](../assets/card-previews/research-card-stack-scroll.jpg)

- **默认时长 / 能量**：`4.8s`（144f @ 30fps） · 中高（匀速高频，无爆发但持续压迫）
- **画面怎么演**：深色论文卡每 12 帧一张沿右下轴线飞入中心叠压，落位带 1 帧压缩，只有最上一张全清晰渲染标题+作者+摘要，下方卡按堆积深度递增模糊变暗只露标题条，背景横向 grid 同步下移做速度参照
- **什么时候选它**："读了大量资料/处理了海量文档"的量级交代；研究类、检索类、批处理类产品的能力镜头
- **实战提示词示例**（可直接复制改字）：
  > 用 `research-card-stack-scroll` 做一个 4.8 秒界面入场：用于「读了大量资料/处理了海量文档的量级交代；研究类、检索类…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>research-card-stack-scroll</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"research-card-stack-scroll","style":"research-card-stack-scroll","durationSeconds":4.8,"props":{"title":"你的产品主标题","subtitle":"读了大量资料/处理了海量文档的量级交代；研究类、检索类、批处理类产品的…","accentColor":"#285444"}}
```

- **时序参考**：约 4.8s（144f@30fps）
- **导演意图**：要说的是"数量"，但一次给 13 张卡会读成一堵墙。改成流水线：卡一张一张进，每张都被 读过（最上一张永远是全文渲染的那张），读完就沉进堆里变模糊。观众感受到的是持续不断 的吞吐量，而不是一个静态的堆。背景 grid 同速下移是速度参照——没有它，堆积会读作 "卡在原地缩小"。

</details>

<a id="card-row-embed"></a>
<a id="style-row-embed"></a>
### `row-embed`

![row-embed 4格过程预览](../assets/card-previews/row-embed.jpg)

- **默认时长 / 能量**：`2.3s`（68f @ 30fps） · 中
- **画面怎么演**：内容行像卡片一样从空中降下、rotateX 收平、嵌入瞬间底边亮一道强调色的缝
- **什么时候选它**："结构化数据长进页面"的详情页/列表镜头；行级内容的批量入场
- **实战提示词示例**（可直接复制改字）：
  > 用 `row-embed` 做一个 2.3 秒界面入场：用于「结构化数据长进页面的详情页/列表镜头；行级内容的批量入场」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>row-embed</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"row-embed","style":"row-embed","durationSeconds":2.3,"props":{"title":"你的产品主标题","subtitle":"结构化数据长进页面的详情页/列表镜头；行级内容的批量入场","accentColor":"#285444"}}
```

- **时序参考**：约 2s（12–68f）
- **导演意图**：详情页的行不是"显示出来"而是"长进去"——每一行从空中降下并严丝合缝嵌入页面布局，嵌入瞬间的强调色缝是"咔哒"扣上的视觉拟音。

</details>

<a id="card-value-stagger-gradient"></a>
<a id="style-value-stagger-gradient"></a>
### `value-stagger-gradient`

![value-stagger-gradient 4格过程预览](../assets/card-previews/value-stagger-gradient.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高（第一拍是连续铺开，第二拍中心脉冲是明确的一次峰值）
- **画面怎么演**：16 根柱入场时 delay 是时间错峰，同时高度/色相/位移/模糊四个属性各自铺成从首到末的数值梯度；第二拍把错峰原点换成中心，脉冲幅度以中心为最大重新铺开
- **什么时候选它**：技法演示与参数化能力的展示镜头；也可直接当数据/频谱/均衡器类界面的入场
- **实战提示词示例**（可直接复制改字）：
  > 用 `value-stagger-gradient` 做一个 5.0 秒界面入场：用于「技法演示与参数化能力的展示镜头；也可直接当数据/频谱/…」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>value-stagger-gradient</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"value-stagger-gradient","style":"value-stagger-gradient","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"技法演示与参数化能力的展示镜头；也可直接当数据/频谱/均衡器类界面的入场","accentColor":"#285444"}}
```

- **时序参考**：约 5.0s（150f@30fps）
- **导演意图**：stagger 通常只被用来错开时间。这张卡要说的是它还能错开**值**——同一个索引既决定 "什么时候动"，也决定"动到多少"。两拍是一组对照实验：第一拍原点在首位（梯度从左到 右单调铺开），第二拍原点换到中心（梯度以中轴对称铺开）。观众看到的不是两个动画， 而是同一个配方换了一个参数。屏幕上的代码字幕同步换成对应的 stagger 调用，明说这件事。

</details>

<a id="card-wall-reveal-moves"></a>
### `wall-reveal-moves`（含 2 个变体样式）

- **家族共性**：整墙批量入场两式——bento 逐格点亮、蓝图描线成形，全部原位显形不位移，与 deck-deal-flyin 的飞入位移型互补成品类矩阵
- **适用场景**：功能墙/卡片墙/整页界面的整体亮相；内容已在原位、要"显形"而非"涌入"的段落 · **能量**：中

<a id="style-bento-light-up"></a>
#### 变体 `bento-light-up`

![bento-light-up 4格过程预览](../assets/card-previews/bento-light-up.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：暗场 3×2 bento 墙压暗待命，琥珀流光逐格描边一圈、内容随即提亮上浮，全亮后镜头缓推收住
- **优先场景**：内容庄重/暗场品牌段；节奏沉稳的功能总览
- **实战提示词示例**：
  > 用 `bento-light-up` 做一个 5.0 秒界面入场：用于「内容庄重/暗场品牌段；节奏沉稳的功能总览」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>bento-light-up</code> JSON 片段</summary>

```json
{"card":"wall-reveal-moves","style":"bento-light-up","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"内容庄重/暗场品牌段；节奏沉稳的功能总览","accentColor":"#285444"}}
```

</details>

<a id="style-wireframe-draw-on"></a>
#### 变体 `wireframe-draw-on`

![wireframe-draw-on 4格过程预览](../assets/card-previews/wireframe-draw-on.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：界面先以 SVG 细线蓝图分组描画，再一条琥珀发光竖线左→右扫过，扫过处线框实体化成真实界面
- **优先场景**："从设计到实物/从想法到产品"叙事；产品首次整体亮相
- **实战提示词示例**：
  > 用 `wireframe-draw-on` 做一个 5.0 秒界面入场：用于「从设计到实物/从想法到产品叙事；产品首次整体亮相」，按画面动线依次亮出产品核心模块与标题标注。

<details>
<summary>展开 <code>wireframe-draw-on</code> JSON 片段</summary>

```json
{"card":"wall-reveal-moves","style":"wireframe-draw-on","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"从设计到实物/从想法到产品叙事；产品首次整体亮相","accentColor":"#285444"}}
```

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="camera"></a>
## Camera（2.5D / 3D 运镜）

> 在单一页面或 3D 舞台内通过俯冲、巡航、斜掠与环绕，替代枯燥的多段平切。（共 **10 张卡 / 13 个样式**）

### camera 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`basic-3d-scene`](#style-basic-3d-scene) | <img src="../assets/card-previews/basic-3d-scene.jpg" width="440" alt="basic-3d-scene 4格过程预览"> | 概念/路线图/三步法的空间化讲述；替代平面 slides 的每一步都换个空间视角 | `7.5s`<br>中 |
| [`crash-zoom-punch`](#style-crash-zoom-punch) | <img src="../assets/card-previews/crash-zoom-punch.jpg" width="440" alt="crash-zoom-punch 4格过程预览"> | 功能段点名镜头——把观众视线一拍按到目标卡/模块上；强调级用撞停 | `4.4s`<br>高 |
| [`cursor-flyover`](#style-cursor-flyover) | <img src="../assets/card-previews/cursor-flyover.jpg" width="440" alt="cursor-flyover 4格过程预览"> | 单页产品的功能巡览：一镜带观众看完四个功能区，光标当导游手指 | `8.0s`<br>中 |
| [`multiplane`](#style-multiplane) | <img src="../assets/card-previews/multiplane.jpg" width="440" alt="multiplane 4格过程预览"> | 平面截图要有厚度的段落：卡组 / 列表 / 整页的横向巡览 | `5.5s`<br>中 |
| [`graze-face-tour`](#style-graze-face-tour) | <img src="../assets/card-previews/graze-face-tour.jpg" width="440" alt="graze-face-tour 4格过程预览"> | 功能区巡礼（把 UI 当地景飞掠）；配合暗场+霓虹缘光做产品内部世界段落；界面内容逐区… | `5.0s`<br>中高 |
| [`tilt-reveal`](#style-tilt-reveal)<br><sub>所属卡：`overhead-camera-moves`</sub> | <img src="../assets/card-previews/tilt-reveal.jpg" width="440" alt="tilt-reveal 4格过程预览"> | 开场 establishing；单主体 | `4.0s`<br>A 中 / B 中高 |
| [`overhead-tabletop-drop`](#style-overhead-tabletop-drop)<br><sub>所属卡：`overhead-camera-moves`</sub> | <img src="../assets/card-previews/overhead-tabletop-drop.jpg" width="440" alt="overhead-tabletop-drop 4格过程预览"> | 多页巡视后择一；转场/开场两用 | `4.7s`<br>A 中 / B 中高 |
| [`exploded-view`](#style-exploded-view)<br><sub>所属卡：`space-camera-moves`</sub> | <img src="../assets/card-previews/exploded-view.jpg" width="440" alt="exploded-view 4格过程预览"> | 架构/组成展示：这个产品里有什么；模块总览段 | `5.7s`<br>高 |
| [`drone-dive-landing`](#style-drone-dive-landing)<br><sub>所属卡：`space-camera-moves`</sub> | <img src="../assets/card-previews/drone-dive-landing.jpg" width="440" alt="drone-dive-landing 4格过程预览"> | 开场定场→入题；全局地图砸进单点的章节启动 | `3.5s`<br>高 |
| [`steep-tilt-glide`](#style-steep-tilt-glide) | <img src="../assets/card-previews/steep-tilt-glide.jpg" width="440" alt="steep-tilt-glide 4格过程预览"> | 长页面/多区块 UI 的炫技巡览（内容依次滑过固定机位）；暗场霓虹调性；与贴面运镜卡互… | `4.0s`<br>中高 |
| [`bullet-time-freeze-orbit`](#style-bullet-time-freeze-orbit)<br><sub>所属卡：`tension-camera-moves`</sub> | <img src="../assets/card-previews/bullet-time-freeze-orbit.jpg" width="440" alt="bullet-time-freeze-orbit 4格过程预览"> | 核心数据/图表的加冕时刻；值得停表看的一格 | `5.7s`<br>A 高 / B 低收 |
| [`pull-back-isolation`](#style-pull-back-isolation)<br><sub>所属卡：`tension-camera-moves`</sub> | <img src="../assets/card-previews/pull-back-isolation.jpg" width="440" alt="pull-back-isolation 4格过程预览"> | 结尾收束；全片只为这一个数字的谢幕 | `5.0s`<br>A 高 / B 低收 |
| [`terminal-3d`](#style-terminal-3d) | <img src="../assets/card-previews/terminal-3d.jpg" width="440" alt="terminal-3d 4格过程预览"> | 开发者产品的 CLI/工作流演示：把三步命令拍成三站空间旅程 | `8.2s`<br>中 |

<a id="card-basic-3d-scene"></a>
<a id="style-basic-3d-scene"></a>
### `basic-3d-scene`

![basic-3d-scene 4格过程预览](../assets/card-previews/basic-3d-scene.jpg)

- **默认时长 / 能量**：`7.5s`（225f @ 30fps） · 中（每次转场有空间惊喜，停留段安静读卡）
- **画面怎么演**：impress.js 式空间演示：卡片以不同位置/旋转/缩放散布 3D 空间，相机取各步姿态之逆依次飞行对齐，末步拉到 OVERVIEW 总览
- **什么时候选它**：概念/路线图/三步法的空间化讲述；替代平面 slides 的"每一步都换个空间视角"
- **实战提示词示例**（可直接复制改字）：
  > 用 `basic-3d-scene` 做一个 7.5 秒运镜段落：适合「概念/路线图/三步法的空间化讲述；替代平面 slide…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>basic-3d-scene</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"basic-3d-scene","style":"basic-3d-scene","durationSeconds":7.5,"props":{"title":"你的产品主标题","subtitle":"概念/路线图/三步法的空间化讲述；替代平面 slides 的每一步都换…","accentColor":"#285444"}}
```

- **时序参考**：约 7.5s（225f@30fps；四站，三段飞行 28/32/32f，每站停留 ≥30f）
- **导演意图**：把"翻页"变成"在想法的空间里旅行"：每张卡不仅有位置还有姿态（第二站世界左转 38°、第三站整个画框侧躺 90°），相机对齐它时观众的世界也跟着转——空间变化本身成为"进入新章节"的仪式感。

</details>

<a id="card-crash-zoom-punch"></a>
<a id="style-crash-zoom-punch"></a>
### `crash-zoom-punch`

![crash-zoom-punch 4格过程预览](../assets/card-previews/crash-zoom-punch.jpg)

- **默认时长 / 能量**：`4.4s`（132f @ 30fps） · 高（瞬时冲击，非持续高能）
- **画面怎么演**：全景一拍急推到目标特写（6f），落位二选一——过冲回弹（弹性）或撞停震屏（重量）
- **什么时候选它**：功能段"点名"镜头——把观众视线一拍按到目标卡/模块上；强调级用撞停
- **实战提示词示例**（可直接复制改字）：
  > 用 `crash-zoom-punch` 做一个 4.4 秒运镜段落：适合「功能段点名镜头——把观众视线一拍按到目标卡/模块上；强…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>crash-zoom-punch</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"crash-zoom-punch","style":"crash-zoom-punch","durationSeconds":4.4,"props":{"title":"你的产品主标题","subtitle":"功能段点名镜头——把观众视线一拍按到目标卡/模块上；强调级用撞停","accentColor":"#285444"}}
```

- **时序参考**：约 0.5s 动作 + 前后 hold（动作 6–11f，前 hold ≥30f 建立全景、后 hold ≥45f 读特写）
- **导演意图**：慢推近（spotlight-hero-card）是"请看"，急推是"看这个！"——一拍之内 从全景砸到特写，视线没有选择余地。落位质感分两款：回弹是弹性 （"看这个"），撞停震屏是重量（"就是它"），按强调级选。

</details>

<a id="card-cursor-flyover"></a>
<a id="style-cursor-flyover"></a>
### `cursor-flyover`

![cursor-flyover 4格过程预览](../assets/card-previews/cursor-flyover.jpg)

- **默认时长 / 能量**：`8.0s`（240f @ 30fps） · 中（等距巡航，节奏靠点击涟漪打点）
- **画面怎么演**：整页俯瞰后，相机依次飞到四个功能区 zoom-in 特写，SVG 光标先一步到位指点、点击留下涟漪并触发界面响应，最后拉回俯瞰
- **什么时候选它**：单页产品的功能巡览：一镜带观众看完四个功能区，光标当"导游手指"
- **实战提示词示例**（可直接复制改字）：
  > 用 `cursor-flyover` 做一个 8.0 秒运镜段落：适合「单页产品的功能巡览：一镜带观众看完四个功能区，光标当导…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>cursor-flyover</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"cursor-flyover","style":"cursor-flyover","durationSeconds":8,"props":{"title":"你的产品主标题","subtitle":"单页产品的功能巡览：一镜带观众看完四个功能区，光标当导游手指","accentColor":"#285444"}}
```

- **时序参考**：约 8.0s（240f@30fps；俯瞰 22f · 四站各 44f（飞行 20f + 停留 24f）· 拉回 24f · hold 18f）
- **导演意图**：替代"四个功能四段剪辑"的省镜方案：一个连续相机把四个角串成一条参观动线，光标是观众的注意力代理——它到哪、点哪，观众就看哪。空间连续让功能之间的位置关系也被顺带记住。

</details>

<a id="card-depth-layer-moves"></a>
<a id="style-multiplane"></a>
### `depth-layer-moves`

![multiplane 4格过程预览](../assets/card-previews/multiplane.jpg)

- **默认时长 / 能量**：`5.5s`（165f @ 30fps） · 中（质感型）
- **画面怎么演**：分层深度运镜——多层视差滑轨：3 层速度梯度横移出纵深，滑轨落定时主角浮起
- **什么时候选它**：平面截图要"有厚度"的段落：卡组 / 列表 / 整页的横向巡览
- **实战提示词示例**（可直接复制改字）：
  > 用 `multiplane` 做一个 5.5 秒运镜段落：适合「平面截图要有厚度的段落：卡组 / 列表 / 整页的横向…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>multiplane</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"depth-layer-moves","style":"multiplane","durationSeconds":5.5,"props":{"title":"你的产品主标题","subtitle":"平面截图要有厚度的段落：卡组 / 列表 / 整页的横向巡览","accentColor":"#285444"}}
```

- **时序参考**：4–5.5s 持续（demo 165f）
- **导演意图**：整页平移是"看页面"，分层深度是"在页面的空间里"。视差滑轨给横移 加纵深（迪士尼多平面摄影机原理，Linear 片同款质感）。

</details>

<a id="card-graze-face-tour"></a>
<a id="style-graze-face-tour"></a>
### `graze-face-tour`

![graze-face-tour 4格过程预览](../assets/card-previews/graze-face-tour.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高（运镜持续推进+元素连续落位，信息密度高）
- **画面怎么演**：大倾角贴面游走特写——镜头贴着 UI 表面低飞掠过（侧栏树/顶栏/列表当地形），页面文字初始悬浮在界面上空带同形软影，随镜头行进先后加速贴落回界面
- **什么时候选它**：功能区巡礼（把 UI 当地景飞掠）；配合暗场+霓虹缘光做产品"内部世界"段落；界面内容逐区登场
- **实战提示词示例**（可直接复制改字）：
  > 用 `graze-face-tour` 做一个 5.0 秒运镜段落：适合「功能区巡礼（把 UI 当地景飞掠）；配合暗场+霓虹缘光…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>graze-face-tour</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"graze-face-tour","style":"graze-face-tour","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"功能区巡礼（把 UI 当地景飞掠）；配合暗场+霓虹缘光做产品内部世界段…","accentColor":"#285444"}}
```

- **时序参考**：单段 4–5s；可多段接力延长
- **导演意图**：把 UI 拍成地形：大倾角特写让侧栏树、导航、列表行变成掠过的地貌， 浅景深强化"贴面"。戏眼是**文字空中贴落**：文字/组件不是原地淡入， 而是悬浮在界面上空（3D z 轴抬高），在空中时往界面投同形软影， 随镜头行进先后加速贴落、影子随高度收敛消失——观众看见界面在 镜头经过时"完成自己"。影子是可感命门：没有影子，悬浮读作 普通位移入场；有影子，空间关系瞬间成立。

</details>

<a id="card-overhead-camera-moves"></a>
### `overhead-camera-moves`（含 2 个变体样式）

- **家族共性**：俯拍揭示两式——tilt-reveal 俯仰抬正揭示、overhead-tabletop-drop 桌面卡阵横滑骤降扎入
- **适用场景**：用"俯仰角"讲故事的开场/转场：单页 establishing 用 A，多页巡视择一扎入用 B · **能量**：A 中 / B 中高

<a id="style-tilt-reveal"></a>
#### 变体 `tilt-reveal`

![tilt-reveal 4格过程预览](../assets/card-previews/tilt-reveal.jpg)

- **默认时长**：`4.0s`（120f @ 30fps）
- **动作亮点**：perspective 容器内整页 rotateX -80° 平躺，~43f 抬正，rotateX/scale/translateY 共用 out-cubic，末端轻过冲
- **优先场景**：开场 establishing；单主体
- **实战提示词示例**：
  > 用 `tilt-reveal` 做一个 4.0 秒运镜段落：适合「开场 establishing；单主体」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>tilt-reveal</code> JSON 片段</summary>

```json
{"card":"overhead-camera-moves","style":"tilt-reveal","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"开场 establishing；单主体","accentColor":"#285444"}}
```

</details>

<a id="style-overhead-tabletop-drop"></a>
#### 变体 `overhead-tabletop-drop`

![overhead-tabletop-drop 4格过程预览](../assets/card-previews/overhead-tabletop-drop.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：卡阵平躺 rotateX 62°，pan 段只动 translateX 横滑掠过，drop 段角度/缩放/位移三通道同跑扎入落版
- **优先场景**：多页巡视后择一；转场/开场两用
- **实战提示词示例**：
  > 用 `overhead-tabletop-drop` 做一个 4.7 秒运镜段落：适合「多页巡视后择一；转场/开场两用」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>overhead-tabletop-drop</code> JSON 片段</summary>

```json
{"card":"overhead-camera-moves","style":"overhead-tabletop-drop","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"多页巡视后择一；转场/开场两用","accentColor":"#285444"}}
```

</details>

<a id="card-space-camera-moves"></a>
### `space-camera-moves`（含 2 个变体样式）

- **家族共性**：3D 空间化运镜两式——exploded-view 爆炸分解（构件沿 Z 炸开再合体）、drone-dive-landing 无人机俯冲降落
- **适用场景**：把平面页面当 3D 实体拍的高光段落；两式都是"大动作"，一支片合计 ≤2 次 · **能量**：高

<a id="style-exploded-view"></a>
#### 变体 `exploded-view`

![exploded-view 4格过程预览](../assets/card-previews/exploded-view.jpg)

- **默认时长**：`5.7s`（170f @ 30fps）
- **动作亮点**：整页 3D 倾斜后构件沿 Z 轴错峰炸开悬停，一拍后逆序合体震屏收口
- **优先场景**：架构/组成展示："这个产品里有什么"；模块总览段
- **实战提示词示例**：
  > 用 `exploded-view` 做一个 5.7 秒运镜段落：适合「架构/组成展示：这个产品里有什么；模块总览段」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>exploded-view</code> JSON 片段</summary>

```json
{"card":"space-camera-moves","style":"exploded-view","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"架构/组成展示：这个产品里有什么；模块总览段","accentColor":"#285444"}}
```

</details>

<a id="style-drone-dive-landing"></a>
#### 变体 `drone-dive-landing`

![drone-dive-landing 4格过程预览](../assets/card-previews/drone-dive-landing.jpg)

- **默认时长**：`3.5s`（105f @ 30fps）
- **动作亮点**：近垂直俯角悬停 → 猛扎俯冲 → 气垫减速停在 hero 卡特写
- **优先场景**：开场定场→入题；全局地图砸进单点的章节启动
- **实战提示词示例**：
  > 用 `drone-dive-landing` 做一个 3.5 秒运镜段落：适合「开场定场→入题；全局地图砸进单点的章节启动」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>drone-dive-landing</code> JSON 片段</summary>

```json
{"card":"space-camera-moves","style":"drone-dive-landing","durationSeconds":3.5,"props":{"title":"你的产品主标题","subtitle":"开场定场→入题；全局地图砸进单点的章节启动","accentColor":"#285444"}}
```

</details>

<a id="card-steep-tilt-glide"></a>
<a id="style-steep-tilt-glide"></a>
### `steep-tilt-glide`

![steep-tilt-glide 4格过程预览](../assets/card-previews/steep-tilt-glide.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 中高（透视炫技+持续运动，但节奏是匀的）
- **画面怎么演**：固定镜头下直立页面以 60° 强透视侧立（右近左远），页面自身沿其 3D 横面方向滑移掠过镜头（物动镜不动），滑移带速度重影、文字组件悬空贴落、由暗揭亮
- **什么时候选它**：长页面/多区块 UI 的炫技巡览（内容依次滑过固定机位）；暗场霓虹调性；与贴面运镜卡互补的"侧掠"机位
- **实战提示词示例**（可直接复制改字）：
  > 用 `steep-tilt-glide` 做一个 4.0 秒运镜段落：适合「长页面/多区块 UI 的炫技巡览（内容依次滑过固定机位…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>steep-tilt-glide</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"steep-tilt-glide","style":"steep-tilt-glide","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"长页面/多区块 UI 的炫技巡览（内容依次滑过固定机位）；暗场霓虹调性…","accentColor":"#285444"}}
```

- **时序参考**：4s（120f）单镜；页面越宽越可拉长
- **导演意图**：把页面立成一堵斜墙：镜头钉死不动，60° 强透视让右缘贴脸、左缘 消失在灭点，页面自己沿自身平面横向滑移——内容像列车车厢一样 依次掠过。命门是**物动镜不动**：perspective/origin/rotY 全程常数， 唯一动的量是页面局部 translateX——镜头一动语义就变成运镜炫技， 这里的戏是"页面在自我展示"。角度经三轮收敛为精确 60° （-45°"不对"→-53°"再大一点"→-60°选中）。

</details>

<a id="card-tension-camera-moves"></a>
### `tension-camera-moves`（含 2 个变体样式）

- **家族共性**：情绪运镜两式——bullet-time 冻结环绕、pull-back 拉远孤立，相机替观众"感受"而非"看"
- **适用场景**：情绪节点（震撼/收束）的运镜语言；与 space-camera-moves 的"炫技大动作"互补——这两式动作小、情绪重 · **能量**：A 高 / B 低收

<a id="style-bullet-time-freeze-orbit"></a>
#### 变体 `bullet-time-freeze-orbit`

![bullet-time-freeze-orbit 4格过程预览](../assets/card-previews/bullet-time-freeze-orbit.jpg)

- **默认时长**：`5.7s`（170f @ 30fps）
- **动作亮点**：图表生长到一半全冻住，相机绕悬停的 UI 平面 rotateY 扫 55° 再回，时间恢复接着长完
- **优先场景**：核心数据/图表的加冕时刻；"值得停表看"的一格
- **实战提示词示例**：
  > 用 `bullet-time-freeze-orbit` 做一个 5.7 秒运镜段落：适合「核心数据/图表的加冕时刻；值得停表看的一格」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>bullet-time-freeze-orbit</code> JSON 片段</summary>

```json
{"card":"tension-camera-moves","style":"bullet-time-freeze-orbit","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"核心数据/图表的加冕时刻；值得停表看的一格","accentColor":"#285444"}}
```

</details>

<a id="style-pull-back-isolation"></a>
#### 变体 `pull-back-isolation`

![pull-back-isolation 4格过程预览](../assets/card-previews/pull-back-isolation.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：从发光主卡特写后拉，兄弟卡按距离错峰熄灭、背景沉黑，孤卡悬在暗场中央
- **优先场景**：结尾收束；"全片只为这一个数字"的谢幕
- **实战提示词示例**：
  > 用 `pull-back-isolation` 做一个 5.0 秒运镜段落：适合「结尾收束；全片只为这一个数字的谢幕」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>pull-back-isolation</code> JSON 片段</summary>

```json
{"card":"tension-camera-moves","style":"pull-back-isolation","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"结尾收束；全片只为这一个数字的谢幕","accentColor":"#285444"}}
```

</details>

<a id="card-terminal-3d"></a>
<a id="style-terminal-3d"></a>
### `terminal-3d`

![terminal-3d 4格过程预览](../assets/card-previews/terminal-3d.jpg)

- **默认时长 / 能量**：`8.2s`（246f @ 30fps） · 中（飞行给动感、打字给节奏，整体是沉稳的技术叙事；收在 ● READY 一记亮点）
- **画面怎么演**：三个终端窗散布 3D 空间，相机窗间飞行、途中正弦拉远，每到一窗打字机敲命令、结果逐行滑出——命令执行的空间叙事流
- **什么时候选它**：开发者产品的 CLI/工作流演示：把"三步命令"拍成三站空间旅程
- **实战提示词示例**（可直接复制改字）：
  > 用 `terminal-3d` 做一个 8.2 秒运镜段落：适合「开发者产品的 CLI/工作流演示：把三步命令拍成三站空…」，在产品画面上完成推拉或环绕聚焦，突出指定区域。

<details>
<summary>展开 <code>terminal-3d</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"terminal-3d","style":"terminal-3d","durationSeconds":8.2,"props":{"title":"你的产品主标题","subtitle":"开发者产品的 CLI/工作流演示：把三步命令拍成三站空间旅程","accentColor":"#285444"}}
```

- **时序参考**：约 8.2s（246f@30fps；三站各约 2–3s 停留 + 两段 30f 飞行）
- **导演意图**：终端输出天生是"平面滚动"的反电影语言，这张卡把它空间化：每条命令占据空间中一个实体窗口，相机像穿过机房一样逐窗拜访。飞行途中的拉远让观众瞥见"还有更多窗口"——工作流的全貌感。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="data"></a>
## Data（活体数据图表）

> 把增长、实时监控、用户构成与前后对比变成“有剧情的图表”或可拖拽对比滑块。（共 **5 张卡 / 9 个样式**）

### data 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`before-after-slider-scrub`](#style-before-after-slider-scrub) | <img src="../assets/card-previews/before-after-slider-scrub.jpg" width="440" alt="before-after-slider-scrub 4格过程预览"> | AI 增强/优化/重构类功能的效果对比段落（用前 vs 用后一镜讲清） | `5.0s`<br>中 |
| [`oscilloscope-stream`](#style-oscilloscope-stream)<br><sub>所属卡：`chart-live-moves`</sub> | <img src="../assets/card-previews/oscilloscope-stream.jpg" width="440" alt="oscilloscope-stream 4格过程预览"> | 监控/实时类产品：活着的系统 | `5.5s`<br>中高 |
| [`unit-dot-swarm-regroup`](#style-unit-dot-swarm-regroup)<br><sub>所属卡：`chart-live-moves`</sub> | <img src="../assets/card-previews/unit-dot-swarm-regroup.jpg" width="440" alt="unit-dot-swarm-regroup 4格过程预览"> | 用户量/构成叙事：每个点是一个人 | `6.4s`<br>中高 |
| [`axis-rescale-shock`](#style-axis-rescale-shock)<br><sub>所属卡：`chart-live-moves`</sub> | <img src="../assets/card-previews/axis-rescale-shock.jpg" width="440" alt="axis-rescale-shock 4格过程预览"> | **米白图表 · 数值冲顶爆表**<br>演活增长：折线顶破 100k 天花板，触发 Y 轴紧急重标到 400k | `5.6s`<br>中高 |
| [`needle-sweep-selftest`](#style-needle-sweep-selftest)<br><sub>所属卡：`gauge-readout-moves`</sub> | <img src="../assets/card-previews/needle-sweep-selftest.jpg" width="440" alt="needle-sweep-selftest 4格过程预览"> | dashboard 开场/系统就绪仪式 | `4.7s`<br>中高 |
| [`tape-scroll-fixed-pointer`](#style-tape-scroll-fixed-pointer)<br><sub>所属卡：`gauge-readout-moves`</sub> | <img src="../assets/card-previews/tape-scroll-fixed-pointer.jpg" width="440" alt="tape-scroll-fixed-pointer 4格过程预览"> | 单指标大跳变（性能翻倍/配额提升） | `5.0s`<br>中高 |
| [`changelog-scroll-brake`](#style-changelog-scroll-brake)<br><sub>所属卡：`scroll-brake-moves`</sub> | <img src="../assets/card-previews/changelog-scroll-brake.jpg" width="440" alt="changelog-scroll-brake 4格过程预览"> | changelog 段落基本款 | `5.0s`<br>高开中收 |
| [`brake-reticle-lock`](#style-brake-reticle-lock)<br><sub>所属卡：`scroll-brake-moves`</sub> | <img src="../assets/card-previews/brake-reticle-lock.jpg" width="440" alt="brake-reticle-lock 4格过程预览"> | 停点需要更强打击感的高光段 | `5.0s`<br>高开中收 |
| [`timeline-travel`](#style-timeline-travel) | <img src="../assets/card-previews/timeline-travel.jpg" width="440" alt="timeline-travel 4格过程预览"> | changelog/里程碑/发展史段落（我们一直在发货的另一种拍法）；与 scroll… | `5.3s`<br>中高 |

<a id="card-before-after-slider-scrub"></a>
<a id="style-before-after-slider-scrub"></a>
### `before-after-slider-scrub`

![before-after-slider-scrub 4格过程预览](../assets/card-previews/before-after-slider-scrub.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（快甩是打击点，慢扫是阅读期）
- **画面怎么演**：前后对比拉杆——"处理前/后"两版叠放，分割杆先猛甩后慢扫，杆过处新版"显影"揭出
- **什么时候选它**：AI 增强/优化/重构类功能的效果对比段落（"用前 vs 用后"一镜讲清）
- **实战提示词示例**（可直接复制改字）：
  > 用 `before-after-slider-scrub` 做一个 5.0 秒数据镜头：针对「AI 增强/优化/重构类功能的效果对比段落（用前 vs…」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>before-after-slider-scrub</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"before-after-slider-scrub","style":"before-after-slider-scrub","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"AI 增强/优化/重构类功能的效果对比段落（用前 vs 用后一镜讲清）","accentColor":"#285444"}}
```

- **时序参考**：4–5s
- **导演意图**：AI 图像产品发布片的标准对比语法：同一画面"处理前"（低对比灰蒙） 与"处理后"（清晰版）叠放，带圆手柄的竖分割杆先从左端猛甩到 70% （overshoot 回弹）、停一拍，再以约 1/5 的速度慢扫回来让观众看清 差异——**快甩慢扫的速度对比就是节奏**：快甩宣告"变了"， 慢扫证明"变在哪"。

</details>

<a id="card-chart-live-moves"></a>
### `chart-live-moves`（含 3 个变体样式）

- **家族共性**：活体图表三式——oscilloscope-stream 示波流线（曲线右端实时写入+突发尖峰）、unit-dot-swarm-regroup 点阵重组（点群三幕迁徙聚成数字）、axis-rescale-shock 轴爆表重标（新值冲出画框逼 y 轴重标）
- **适用场景**：数据叙事段落；分别讲"实时性"、"每个数字是一个人"、"增长装不下" · **能量**：中高（数据即剧情）

<a id="style-oscilloscope-stream"></a>
#### 变体 `oscilloscope-stream`

![oscilloscope-stream 4格过程预览](../assets/card-previews/oscilloscope-stream.jpg)

- **默认时长**：`5.5s`（165f @ 30fps）
- **动作亮点**：采样窗平移 8px/f + 余弦包络尖峰 + 刹停真静止
- **优先场景**：监控/实时类产品："活着"的系统
- **实战提示词示例**：
  > 用 `oscilloscope-stream` 做一个 5.5 秒数据镜头：针对「监控/实时类产品：活着的系统」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>oscilloscope-stream</code> JSON 片段</summary>

```json
{"card":"chart-live-moves","style":"oscilloscope-stream","durationSeconds":5.5,"props":{"title":"你的产品主标题","subtitle":"监控/实时类产品：活着的系统","accentColor":"#285444"}}
```

</details>

<a id="style-unit-dot-swarm-regroup"></a>
#### 变体 `unit-dot-swarm-regroup`

![unit-dot-swarm-regroup 4格过程预览](../assets/card-previews/unit-dot-swarm-regroup.jpg)

- **默认时长**：`6.4s`（192f @ 30fps）
- **动作亮点**：三幕 spring 错峰迁徙（stiffness 150、错峰 8f），终幕点阵拼数字
- **优先场景**：用户量/构成叙事："每个点是一个人"
- **实战提示词示例**：
  > 用 `unit-dot-swarm-regroup` 做一个 6.4 秒数据镜头：针对「用户量/构成叙事：每个点是一个人」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>unit-dot-swarm-regroup</code> JSON 片段</summary>

```json
{"card":"chart-live-moves","style":"unit-dot-swarm-regroup","durationSeconds":6.4,"props":{"title":"你的产品主标题","subtitle":"用户量/构成叙事：每个点是一个人","accentColor":"#285444"}}
```

</details>

<a id="style-axis-rescale-shock"></a>
#### 变体 `axis-rescale-shock`

![axis-rescale-shock 4格过程预览](../assets/card-previews/axis-rescale-shock.jpg)

- **默认时长**：`5.6s`（168f @ 30fps）
- **动作亮点**：冲出框 220px + 重标三联动（刻度换/网格密/旧线压扁）+ 震 8px
- **优先场景**：增长曲线高光："off the charts" 字面化
- **实战提示词示例**：
  > 用 axis-rescale-shock 做一个 5.6 秒增长高光：月活曲线飙升并冲破 100k 顶线撞向右上角数字，停半拍后 Y 轴瞬间扩尺至 400k，弹出「▲ 372% vs Nov」标签。

<details>
<summary>展开 <code>axis-rescale-shock</code> JSON 片段</summary>

```json
{"card":"chart-live-moves","style":"axis-rescale-shock","durationSeconds":5.6,"props":{"title":"Monthly Active Renders","subtitle":"FY2026 GROWTH","accentColor":"#c2410c"}}
```

</details>

<a id="card-gauge-readout-moves"></a>
### `gauge-readout-moves`（含 2 个变体样式）

- **家族共性**：仪表读数两式——needle-sweep-selftest 满弧扫针（点火自检指针甩满全弧再回落真值）与 tape-scroll-fixed-pointer 滚带定针（针不动刻度带滚过+冲刺刹车）
- **适用场景**：dashboard 开场仪式/性能指标揭晓；A 多表盘开机感，B 单指标大跳变 · **能量**：中高（机械仪式型）

<a id="style-needle-sweep-selftest"></a>
#### 变体 `needle-sweep-selftest`

![needle-sweep-selftest 4格过程预览](../assets/card-previews/needle-sweep-selftest.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：指针去程 ~12f ease-out 甩满弧，回程 ~20f 带 5-8° 过冲回摆落真值；多表错峰 3-5f；落定同帧盘下数值弹出
- **优先场景**：dashboard 开场/系统就绪仪式
- **实战提示词示例**：
  > 用 `needle-sweep-selftest` 做一个 4.7 秒数据镜头：针对「dashboard 开场/系统就绪仪式」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>needle-sweep-selftest</code> JSON 片段</summary>

```json
{"card":"gauge-readout-moves","style":"needle-sweep-selftest","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"dashboard 开场/系统就绪仪式","accentColor":"#285444"}}
```

</details>

<a id="style-tape-scroll-fixed-pointer"></a>
#### 变体 `tape-scroll-fixed-pointer`

![tape-scroll-fixed-pointer 4格过程预览](../assets/card-previews/tape-scroll-fixed-pointer.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：长刻度带 translate：慢爬段→45px/f 冲刺 ~25f→spring 刹车过冲回摆停位；窗内读数同步刷新
- **优先场景**：单指标大跳变（性能翻倍/配额提升）
- **实战提示词示例**：
  > 用 `tape-scroll-fixed-pointer` 做一个 5.0 秒数据镜头：针对「单指标大跳变（性能翻倍/配额提升）」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>tape-scroll-fixed-pointer</code> JSON 片段</summary>

```json
{"card":"gauge-readout-moves","style":"tape-scroll-fixed-pointer","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"单指标大跳变（性能翻倍/配额提升）","accentColor":"#285444"}}
```

</details>

<a id="card-scroll-brake-moves"></a>
### `scroll-brake-moves`（含 2 个变体样式）

- **家族共性**：长卷急刹两式——changelog-scroll-brake 基本款（高速长卷指数减速精准停位+目标抬升）与 brake-reticle-lock 组合款（急刹帧同帧准星咬合）
- **适用场景**：changelog/发布史/长列表段落："一直在发货，今天这条最大"；要给停点更强打击感用 B · **能量**：高开中收（速度对比型）

<a id="style-changelog-scroll-brake"></a>
#### 变体 `changelog-scroll-brake`

![changelog-scroll-brake 4格过程预览](../assets/card-previews/changelog-scroll-brake.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：translateY 扫 ~2400px（out exp 指数减速 ~50f），blur 由帧间位移差分驱动（0-6px 自动清零）；停点行 scale 1.03 抬升+阴影+3px 描边，其余 opacity 退 0.38
- **优先场景**：changelog 段落基本款
- **实战提示词示例**：
  > 用 `changelog-scroll-brake` 做一个 5.0 秒数据镜头：针对「changelog 段落基本款」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>changelog-scroll-brake</code> JSON 片段</summary>

```json
{"card":"scroll-brake-moves","style":"changelog-scroll-brake","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"changelog 段落基本款","accentColor":"#285444"}}
```

</details>

<a id="style-brake-reticle-lock"></a>
#### 变体 `brake-reticle-lock`

![brake-reticle-lock 4格过程预览](../assets/card-previews/brake-reticle-lock.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：滚动三段：sin-in 加速→cubic-out 猛减速冲过头 +30px→回弹落定；blur=v×0.12 封顶 24px；角标从 ±620/±320 画外 Easing.back(2.4) 飞入咬合，高亮 6f 内完成、标签 back(2.6) 弹出
- **优先场景**：停点需要更强打击感的高光段
- **实战提示词示例**：
  > 用 `brake-reticle-lock` 做一个 5.0 秒数据镜头：针对「停点需要更强打击感的高光段」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>brake-reticle-lock</code> JSON 片段</summary>

```json
{"card":"scroll-brake-moves","style":"brake-reticle-lock","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"停点需要更强打击感的高光段","accentColor":"#285444"}}
```

</details>

<a id="card-timeline-travel"></a>
<a id="style-timeline-travel"></a>
### `timeline-travel`

![timeline-travel 4格过程预览](../assets/card-previews/timeline-travel.jpg)

- **默认时长 / 能量**：`5.3s`（160f @ 30fps） · 中高（加速→急刹的节奏型镜头）
- **画面怎么演**：时间轴横移——镜头沿水平刻度轴加速掠过版本刻度，每过一格卡片弹立短停，末刻度急停推近
- **什么时候选它**：changelog/里程碑/发展史段落（"我们一直在发货"的另一种拍法）；与 scroll-brake-moves 分工：那卡是纵向列表急刹，本卡是横向时间旅行
- **实战提示词示例**（可直接复制改字）：
  > 用 `timeline-travel` 做一个 5.3 秒数据镜头：针对「changelog/里程碑/发展史段落（我们一直在发货…」，传入业务指标标题与对比数值，突出数值跃迁瞬间。

<details>
<summary>展开 <code>timeline-travel</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"timeline-travel","style":"timeline-travel","durationSeconds":5.3,"props":{"title":"你的产品主标题","subtitle":"changelog/里程碑/发展史段落（我们一直在发货的另一种拍法）；…","accentColor":"#285444"}}
```

- **时序参考**：4–5s
- **导演意图**：把产品的版本史拍成一次沿时间轴的旅行（《反恐王国》片头判例）： 镜头缓起→冲刺→急刹三段变速横移，v1.0/v2.0/v3.0 刻度依次掠过， 每过一格对应卡片从刻度线上 spring 弹立——历史在窗外闪过， 急停在"今天"并推近。速度本身讲"发展快"，急停讲"现在最重要"。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="interaction"></a>
## Interaction（交互因果）

> 用打字筛选、拨盘调参、点击切换与语音输入等真实 UI 因果，演活“产品怎么工作”。（共 **11 张卡 / 13 个样式**）

### interaction 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`autolayout-gap-dial`](#style-autolayout-gap-dial) | <img src="../assets/card-previews/autolayout-gap-dial.jpg" width="440" alt="autolayout-gap-dial 4格过程预览"> | 设计工具/低代码产品的改一个数、界面跟着动卖点镜头；用设计工具语义做包装的品类语言 | `5.0s`<br>中 |
| [`panel-to-canvas`](#style-panel-to-canvas)<br><sub>所属卡：`canvas-materialize-moves`</sub> | <img src="../assets/card-previews/panel-to-canvas.jpg" width="440" alt="panel-to-canvas 4格过程预览"> | 批量导入/一键上板：内容从列表态迁移为空间态 | `5.0s`<br>中 |
| [`diagram-cascade`](#style-diagram-cascade)<br><sub>所属卡：`canvas-materialize-moves`</sub> | <img src="../assets/card-previews/diagram-cascade.jpg" width="440" alt="diagram-cascade 4格过程预览"> | AI 生成结构图/脑图/ER 图：一句话长出一棵树 | `6.0s`<br>中 |
| [`chip-grid-single-select-blackout`](#style-chip-grid-single-select-blackout) | <img src="../assets/card-previews/chip-grid-single-select-blackout.jpg" width="440" alt="chip-grid-single-select-blackout 4格过程预览"> | 单选/套餐/档位选择的交互演示；选了它之后会怎样的因果镜头；价格/参数结算类链路 | `5.5s`<br>中低 |
| [`cast-ensemble`](#style-cast-ensemble) | <img src="../assets/card-previews/cast-ensemble.jpg" width="440" alt="cast-ensemble 4格过程预览"> | 画布/白板类产品全片氛围层；主内容之外需要别人也在的背景活性 | `5.2s`<br>A 低中 |
| [`glass-pill-dictation-typing`](#style-glass-pill-dictation-typing) | <img src="../assets/card-previews/glass-pill-dictation-typing.jpg" width="440" alt="glass-pill-dictation-typing 4格过程预览"> | 语音/AI 输入框的登场；跟它说话的交互提示镜头；高能段之间的一个安静过渡拍 | `3.3s`<br>低 |
| [`hashtag-to-pill-materialize`](#style-hashtag-to-pill-materialize) | <img src="../assets/card-previews/hashtag-to-pill-materialize.jpg" width="440" alt="hashtag-to-pill-materialize 4格过程预览"> | 标签/分类/关键词功能的演示段（笔记 app 打 tag、话题聚合）；输入 → 变成 … | `4.0s`<br>中 |
| [`picker-carousel-feature-cycle`](#style-picker-carousel-feature-cycle) | <img src="../assets/card-previews/picker-carousel-feature-cycle.jpg" width="440" alt="picker-carousel-feature-cycle 4格过程预览"> | 逐个念出功能名/场景名的列表镜头；选一个的交互演示；移动端产品的 picker 类控件… | `3.6s`<br>中 |
| [`segmented-thumb-hero`](#style-segmented-thumb-hero) | <img src="../assets/card-previews/segmented-thumb-hero.jpg" width="440" alt="segmented-thumb-hero 4格过程预览"> | 模式切换/二选一功能的宣告镜头（demo 的 video-shotcraft Prom… | `3.7s`<br>中 |
| [`theme-sweep-toggle`](#style-theme-sweep-toggle)<br><sub>所属卡：`theme-switch-moves`</sub> | <img src="../assets/card-previews/theme-sweep-toggle.jpg" width="440" alt="theme-sweep-toggle 4格过程预览"> | 主题功能直接展示 | `4.7s`<br>A 中 / B 中高 |
| [`palette-theme-ripple`](#style-palette-theme-ripple)<br><sub>所属卡：`theme-switch-moves`</sub> | <img src="../assets/card-previews/palette-theme-ripple.jpg" width="440" alt="palette-theme-ripple 4格过程预览"> | 命令面板+主题联动的高光段 | `5.2s`<br>A 中 / B 中高 |
| [`type-and-filter`](#style-type-and-filter) | <img src="../assets/card-previews/type-and-filter.jpg" width="440" alt="type-and-filter 4格过程预览"> | 功能演示的操作叙事段；搜索/筛选/进入详情的任何交互链路 | `2.4s`<br>中 |
| [`voice-waveform-live`](#style-voice-waveform-live) | <img src="../assets/card-previews/voice-waveform-live.jpg" width="440" alt="voice-waveform-live 4格过程预览"> | 语音输入/AI 助手正在听你说的功能镜头；无 UI 内容可展示但需要持续活性撑画面的段落 | `5.7s`<br>中 |

<a id="card-autolayout-gap-dial"></a>
<a id="style-autolayout-gap-dial"></a>
### `autolayout-gap-dial`

![autolayout-gap-dial 4格过程预览](../assets/card-previews/autolayout-gap-dial.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（工具理性型，爽点在数字与位移的锁定同步）
- **画面怎么演**：间距拨盘驱动布局——一排链接块带框选描边+缝隙间距标注，徽章数字逐格跳动、块被参数实时推开再弹簧回弹归位；"参数驱动布局"的可视化
- **什么时候选它**：设计工具/低代码产品的"改一个数、界面跟着动"卖点镜头；"用设计工具语义做包装"的品类语言
- **实战提示词示例**（可直接复制改字）：
  > 用 `autolayout-gap-dial` 做一个 5.0 秒交互演示：围绕「设计工具/低代码产品的改一个数、界面跟着动卖点镜头；用…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>autolayout-gap-dial</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"autolayout-gap-dial","style":"autolayout-gap-dial","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"设计工具/低代码产品的改一个数、界面跟着动卖点镜头；用设计工具语义做包…","accentColor":"#285444"}}
```

- **时序参考**：~5s（150f：框选入场 + 预备回收 10f + 拉松 34f + 屏息 hold 20f + 弹簧回弹 + 落定 hold）
- **导演意图**："参数改了、UI 变了"是设计工具的核心承诺，但通常拍成"点面板→切 结果"的前后对比，因果被剪掉了。本卡把因果拍成连续镜头：间距徽章 数字逐格跳，链接块**同帧**被推开，测量线实时拉长——数字就是缰绳， 布局就是马。框选描边+8 手柄+间距标注全是设计工具的母语，观众一眼 认出"这是在工具里调参数"。回程故意用欠阻尼弹簧过冲（缩到比起点 更紧再回稳），把"归位"做成一次有弹性的收尾。与 type-and-filter 分工：那是"输入内容→列表收敛"的检索因果，本卡是"拨数值→几何 重排"的参数因果。

</details>

<a id="card-canvas-materialize-moves"></a>
### `canvas-materialize-moves`（含 2 个变体样式）

- **家族共性**：内容"物化上画布"两式——panel-to-canvas 行倒卡（面板表格行沿弧线飞出、跨容器变形成画布卡片）与 diagram-cascade 级联生成树（prompt 打字后节点逐层弹出、连线先于节点生长）
- **适用场景**：AI/协作工具"生成结果落到画布上"的叙事段落；A 式讲"已有内容换了个存在形态"，B 式讲"从一句话长出一棵结构" · **能量**：中

<a id="style-panel-to-canvas"></a>
#### 变体 `panel-to-canvas`

![panel-to-canvas 4格过程预览](../assets/card-previews/panel-to-canvas.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：复选框逐个自动打勾→按钮按下→三行沿上抛弧线错峰飞出，途中行形态与卡形态交叉淡化，落位带随机倾角；面板行槽塌陷成虚线留白
- **优先场景**：批量导入/一键上板：内容从列表态迁移为空间态
- **实战提示词示例**：
  > 用 `panel-to-canvas` 做一个 5.0 秒交互演示：围绕「批量导入/一键上板：内容从列表态迁移为空间态」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>panel-to-canvas</code> JSON 片段</summary>

```json
{"card":"canvas-materialize-moves","style":"panel-to-canvas","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"批量导入/一键上板：内容从列表态迁移为空间态","accentColor":"#285444"}}
```

</details>

<a id="style-diagram-cascade"></a>
#### 变体 `diagram-cascade`

![diagram-cascade 4格过程预览](../assets/card-previews/diagram-cascade.jpg)

- **默认时长**：`6.0s`（180f @ 30fps）
- **动作亮点**：prompt 逐字敲出（敲完描边变深确认）→根（深色）→2 子→4 孙逐层弹出，折角连线描线先行 8f，成树后整棵呼吸一拍
- **优先场景**：AI 生成结构图/脑图/ER 图：一句话长出一棵树
- **实战提示词示例**：
  > 用 `diagram-cascade` 做一个 6.0 秒交互演示：围绕「AI 生成结构图/脑图/ER 图：一句话长出一棵树」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>diagram-cascade</code> JSON 片段</summary>

```json
{"card":"canvas-materialize-moves","style":"diagram-cascade","durationSeconds":6,"props":{"title":"你的产品主标题","subtitle":"AI 生成结构图/脑图/ER 图：一句话长出一棵树","accentColor":"#285444"}}
```

</details>

<a id="card-chip-grid-single-select-blackout"></a>
<a id="style-chip-grid-single-select-blackout"></a>
### `chip-grid-single-select-blackout`

![chip-grid-single-select-blackout 4格过程预览](../assets/card-previews/chip-grid-single-select-blackout.jpg)

- **默认时长 / 能量**：`5.5s`（165f @ 30fps） · 中低（唯一的爆点是那一帧灰闪，其余都在收）
- **画面怎么演**：五个选项 chip 以 3+2 居中排布逐个淡入；选中帧先插一帧灰色按压块，紧接数帧内底色变墨黑、文字变白并做 1→1.04→1 极轻回弹，其余 chip 淡到 18% 但位置锁死；随后余项归零，黑 chip 上移收窄，下方升起结算价格
- **什么时候选它**：单选/套餐/档位选择的交互演示；"选了它之后会怎样"的因果镜头；价格/参数结算类链路
- **实战提示词示例**（可直接复制改字）：
  > 用 `chip-grid-single-select-blackout` 做一个 5.5 秒交互演示：围绕「单选/套餐/档位选择的交互演示；选了它之后会怎样的因果…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>chip-grid-single-select-blackout</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"chip-grid-single-select-blackout","style":"chip-grid-single-select-blackout","durationSeconds":5.5,"props":{"title":"你的产品主标题","subtitle":"单选/套餐/档位选择的交互演示；选了它之后会怎样的因果镜头；价格/参数…","accentColor":"#285444"}}
```

- **时序参考**：约5.5s（165f@30fps）
- **导演意图**：一帧灰闪 + 三帧反黑，是把真实 UI 的 `:active → :selected` 两级状态 拆开演。观众看到的是"手指按下"再"系统确认"，而不是一次渐变。其余 chip 降到 18% 而**位置绝不移动**：一旦重排，观众会以为页面刷新了， "单选"的语义就丢了。

</details>

<a id="card-collab-cursor-moves"></a>
<a id="style-cast-ensemble"></a>
### `collab-cursor-moves`

![cast-ensemble 4格过程预览](../assets/card-previews/cast-ensemble.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · A 低中（氛围层，可垫任何时长）
- **画面怎么演**：协作光标当演员——cast-ensemble 五光标群演氛围层（错峰飞入+正弦漂移+打字 cameo+聚拢围观）
- **什么时候选它**：画布/白板类产品全片氛围层；主内容之外需要"别人也在"的背景活性
- **实战提示词示例**（可直接复制改字）：
  > 用 `cast-ensemble` 做一个 5.2 秒交互演示：围绕「画布/白板类产品全片氛围层；主内容之外需要别人也在的背…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>cast-ensemble</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"collab-cursor-moves","style":"cast-ensemble","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"画布/白板类产品全片氛围层；主内容之外需要别人也在的背景活性","accentColor":"#285444"}}
```

- **时序参考**：A ~5.2s（156f）
- **导演意图**：库内光标一直是"操作工具"（cursor-flyover 的光标 是单光标点击导览）。本卡把带身份名牌的协作光标升格成**演员**： 五枚光标错峰入场后持续漂移当氛围粒子，"团队在场"感全靠它，其中一枚 还能停下来打字（cameo 戏份）。SVG 光标+名牌 chip 成本极低、叙事密度 极高，是"协作"主题最便宜的视觉论证。

</details>

<a id="card-glass-pill-dictation-typing"></a>
<a id="style-glass-pill-dictation-typing"></a>
### `glass-pill-dictation-typing`

![glass-pill-dictation-typing 4格过程预览](../assets/card-previews/glass-pill-dictation-typing.jpg)

- **默认时长 / 能量**：`3.3s`（100f @ 30fps） · 低（全片最安静的一拍，只有光在退）
- **画面怎么演**：一条定宽玻璃胶囊以约 1.25 倍略大弹出后缓落到位，内部自左淡到右浓铺一层强调色暖光；光标先行、随后匀速打出听写句，光（连同胶囊背后的环境光）随打字进度渐渐退去，收尾成一条中性的磨砂玻璃条
- **什么时候选它**：语音/AI 输入框的登场；"跟它说话"的交互提示镜头；高能段之间的一个安静过渡拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `glass-pill-dictation-typing` 做一个 3.3 秒交互演示：围绕「语音/AI 输入框的登场；跟它说话的交互提示镜头；高能…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>glass-pill-dictation-typing</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"glass-pill-dictation-typing","style":"glass-pill-dictation-typing","durationSeconds":3.3,"props":{"title":"你的产品主标题","subtitle":"语音/AI 输入框的登场；跟它说话的交互提示镜头；高能段之间的一个安静…","accentColor":"#285444"}}
```

- **时序参考**：约3.3s（100f@30fps）
- **导演意图**：用"光随输入熄灭"讲一件很小的事：待命时它在发光（等你说话），你一开口 它就把光让给文字。3.3s 里只做三件事——弹出、打字、光退。任何额外动作 （弹跳、色变、图标动画）都会让这一拍不再是休止符。

</details>

<a id="card-hashtag-to-pill-materialize"></a>
<a id="style-hashtag-to-pill-materialize"></a>
### `hashtag-to-pill-materialize`

![hashtag-to-pill-materialize 4格过程预览](../assets/card-previews/hashtag-to-pill-materialize.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 中（干脆利落，靠硬切给劲，不靠弹跳）
- **画面怎么演**：话题词打字实体化——居中打出 "#word"（红实心光标恒亮），1 帧硬切变成宽大胶囊标签，hold 后缩小左移落到页面标签位，再 1 帧硬切揭示成品页；"两次硬切一次滑动"的节奏骨架
- **什么时候选它**：标签/分类/关键词功能的演示段（笔记 app 打 tag、话题聚合）；"输入 → 变成 UI 实体 → 归位到成品"的三段式叙事
- **实战提示词示例**（可直接复制改字）：
  > 用 `hashtag-to-pill-materialize` 做一个 4.0 秒交互演示：围绕「标签/分类/关键词功能的演示段（笔记 app 打 ta…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>hashtag-to-pill-materialize</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"hashtag-to-pill-materialize","style":"hashtag-to-pill-materialize","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"标签/分类/关键词功能的演示段（笔记 app 打 tag、话题聚合）；…","accentColor":"#285444"}}
```

- **时序参考**：120f（4s）——打字 ~40f + 硬切胶囊 hold ~18f + 缩移 ~14f + 硬切揭示后静置 ~1.2s（原片 18–21.5s）
- **导演意图**：文字变实体的常规做法是渐变/morph/展开，原片帧级拆解证明 Bear 反着 来：**实体化是 1 帧硬切**——上一帧还是文字+光标，下一帧就是完整 胶囊，无展开无 cross-fade 无回弹。硬切给的是"啪、成了"的确定感， 任何渐变都会把"实体"软化成"特效"。全段骨架是**两次硬切夹一次 滑动**：硬切实体化 → 平滑缩移归位 → 硬切揭示成品页。唯一的连续 运动（缩移）被两记硬切框住，才显得又快又稳。这个节奏骨架是命门， 三段挪动任何一段的性质（把硬切改渐变、把滑动改硬切）整卡就塌。

</details>

<a id="card-picker-carousel-feature-cycle"></a>
<a id="style-picker-carousel-feature-cycle"></a>
### `picker-carousel-feature-cycle`

![picker-carousel-feature-cycle 4格过程预览](../assets/card-previews/picker-carousel-feature-cycle.jpg)

- **默认时长 / 能量**：`3.6s`（108f @ 30fps） · 中（每一次吸附都是一个节拍点，5 拍匀速推进）
- **画面怎么演**：移动端风竖向选择器——焦点药丸不动、内容穿过它，每项带明显 outQuint 减速吸附后完全静止，按到中心距离分层控制透明度/字号/灰度，落定时药丸做 scaleY 极轻呼吸
- **什么时候选它**：逐个念出功能名/场景名的列表镜头；"选一个"的交互演示；移动端产品的 picker 类控件展示
- **实战提示词示例**（可直接复制改字）：
  > 用 `picker-carousel-feature-cycle` 做一个 3.6 秒交互演示：围绕「逐个念出功能名/场景名的列表镜头；选一个的交互演示；移…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>picker-carousel-feature-cycle</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"picker-carousel-feature-cycle","style":"picker-carousel-feature-cycle","durationSeconds":3.6,"props":{"title":"你的产品主标题","subtitle":"逐个念出功能名/场景名的列表镜头；选一个的交互演示；移动端产品的 pi…","accentColor":"#285444"}}
```

- **时序参考**：约3.6s（108f@30fps）
- **导演意图**：把"选择"这件事的物理感做出来：焦点框是固定的，是内容在滚动并被吸住。 每项停下后必须**真的静止几帧**——连续滚动读作 loading 动画，停顿才读作 "这一项被选中了"。距离衰减（透明度 + 字号 + 灰度三通道同时衰减）是让 观众视线始终锁在中间那一行的唯一手段。

</details>

<a id="card-segmented-thumb-hero"></a>
<a id="style-segmented-thumb-hero"></a>
### `segmented-thumb-hero`

![segmented-thumb-hero 4格过程预览](../assets/card-previews/segmented-thumb-hero.jpg)

- **默认时长 / 能量**：`3.7s`（110f @ 30fps） · 中（微交互特写，精致不轰）
- **画面怎么演**：分段控件 thumb 位移当主角特写——超大胶囊 segmented control 弹簧浮入，描边箭头光标画外滑入按下，白 thumb 8f ease-out 滑到另一段，到位瞬间新图标 spring 弹出、旧图标收起
- **什么时候选它**："模式切换/二选一"功能的宣告镜头（demo 的 video-shotcraft Prompt→Film、Chat→Agent 式）；一个 UI 微交互撑一整镜的特写拍法
- **实战提示词示例**（可直接复制改字）：
  > 用 `segmented-thumb-hero` 做一个 3.7 秒交互演示：围绕「模式切换/二选一功能的宣告镜头（demo 的 vide…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>segmented-thumb-hero</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"segmented-thumb-hero","style":"segmented-thumb-hero","durationSeconds":3.7,"props":{"title":"你的产品主标题","subtitle":"模式切换/二选一功能的宣告镜头（demo 的 video-shotcr…","accentColor":"#285444"}}
```

- **时序参考**：~3.5s（demo 110f：浮入 18f + 光标 24f + 点击 + 滑动 8f + 图标弹出 + hold）
- **导演意图**：产品切到新模式，通常拍法是整个界面换掉。本卡反着来：把 segmented control 放大到 1080px 宽拍特写，**thumb 那 8 帧位移本身就是叙事**—— "我们从 A 走到了 B"。没有任何页面上下文，控件即舞台。因果链完整： 光标滑入（有人来了）→ 按下+涟漪（做了决定）→ thumb 滑动（世界响应） → 新图标弹出（新身份确立）。四拍缺一不可，缺了光标就是 UI 自己在动， 缺了图标弹出就是切换没有奖励。

</details>

<a id="card-theme-switch-moves"></a>
### `theme-switch-moves`（含 2 个变体样式）

- **家族共性**：主题切换两式——theme-sweep 斜向扫场（边界扫过处就地换肤）与 palette-ripple 组合款（⌘K 面板收缩成点、涟漪从点荡开换肤）
- **适用场景**：深色模式/主题功能的叙事段落；同一 UI "在你眼前变色"而非切到新场景 · **能量**：A 中 / B 中高（组合款有完整因果链）

<a id="style-theme-sweep-toggle"></a>
#### 变体 `theme-sweep-toggle`

![theme-sweep-toggle 4格过程预览](../assets/card-previews/theme-sweep-toggle.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：深色版 clip-path polygon 15° 斜边扫场（out poly3 先快后缓 ~38f），边界 4px 白亮线+18px 辉光，扫完 2f 淡出；深版 scale 1→0.995→1 坐实
- **优先场景**：主题功能直接展示
- **实战提示词示例**：
  > 用 `theme-sweep-toggle` 做一个 4.7 秒交互演示：围绕「主题功能直接展示」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>theme-sweep-toggle</code> JSON 片段</summary>

```json
{"card":"theme-switch-moves","style":"theme-sweep-toggle","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"主题功能直接展示","accentColor":"#285444"}}
```

</details>

<a id="style-palette-theme-ripple"></a>
#### 变体 `palette-theme-ripple`

![palette-theme-ripple 4格过程预览](../assets/card-previews/palette-theme-ripple.jpg)

- **默认时长**：`5.2s`（156f @ 30fps）
- **动作亮点**：面板 back(1.9) 弹落→逐字输入→回车面板 ease-in 收缩到 0 + 白色高光核钉住位置→圆形 clip 半径 12→1250px cubic-out 荡开，边缘 5px 白环双向辉光
- **优先场景**：命令面板+主题联动的高光段
- **实战提示词示例**：
  > 用 `palette-theme-ripple` 做一个 5.2 秒交互演示：围绕「命令面板+主题联动的高光段」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>palette-theme-ripple</code> JSON 片段</summary>

```json
{"card":"theme-switch-moves","style":"palette-theme-ripple","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"命令面板+主题联动的高光段","accentColor":"#285444"}}
```

</details>

<a id="card-type-and-filter"></a>
<a id="style-type-and-filter"></a>
### `type-and-filter`

![type-and-filter 4格过程预览](../assets/card-previews/type-and-filter.jpg)

- **默认时长 / 能量**：`2.4s`（73f @ 30fps） · 中（发牌高能段之后的从容一拍）
- **画面怎么演**：真实 UI 上打字搜索、网格自己收敛成一张卡、点击穿透进详情页
- **什么时候选它**：功能演示的"操作叙事"段；搜索/筛选/进入详情的任何交互链路
- **实战提示词示例**（可直接复制改字）：
  > 用 `type-and-filter` 做一个 2.4 秒交互演示：围绕「功能演示的操作叙事段；搜索/筛选/进入详情的任何交互链路」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>type-and-filter</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"type-and-filter","style":"type-and-filter","durationSeconds":2.4,"props":{"title":"你的产品主标题","subtitle":"功能演示的操作叙事段；搜索/筛选/进入详情的任何交互链路","accentColor":"#285444"}}
```

- **时序参考**：约 2.5s（118–190f）
- **导演意图**：让观众"跟着做一遍"：看清输入了什么、页面怎么响应、点了哪里。这是全片唯一模拟真人操作的镜头，节奏必须像人手，不能像脚本。

</details>

<a id="card-voice-waveform-live"></a>
<a id="style-voice-waveform-live"></a>
### `voice-waveform-live`

![voice-waveform-live 4格过程预览](../assets/card-previews/voice-waveform-live.jpg)

- **默认时长 / 能量**：`5.7s`（172f @ 30fps） · 中（功能性活性，不是炫技）
- **画面怎么演**：录音胶囊实时声纹——64 根细竖条随"说话"起伏，说话时中部高耸、停顿缩成点线，波形从右往左滚动；说→停→说→提交塌缩的完整表演
- **什么时候选它**：语音输入/AI 助手"正在听你说"的功能镜头；无 UI 内容可展示但需要持续活性撑画面的段落
- **实战提示词示例**（可直接复制改字）：
  > 用 `voice-waveform-live` 做一个 5.7 秒交互演示：围绕「语音输入/AI 助手正在听你说的功能镜头；无 UI 内…」，真实还原输入、勾选或拨动参数后的界面即时反馈。

<details>
<summary>展开 <code>voice-waveform-live</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"voice-waveform-live","style":"voice-waveform-live","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"语音输入/AI 助手正在听你说的功能镜头；无 UI 内容可展示但需要持…","accentColor":"#285444"}}
```

- **时序参考**：172f（~5.7s：入场 14f + 说 1.4s + 停 0.8s + 说 1.4s + 提交塌缩 / 收进气泡 0.8s + hold 0.7s）
- **导演意图**：本卡是**功能性**声纹："正在听你说"的实时回执。命门在因果： 波形跟"用户说话"跳、是产品功能本身，不是跟 BGM 跳的装饰包装。 说话时波形高耸、停顿时缩成一排点线、历史向左滚出——观众从波形的起伏读出"它真的在听"，一段 6s+ 的画面全靠这份 活性撑住，不需要任何别的内容。与 gauge-readout-moves 分工：仪表是 "报一个数值"的机械仪式，本卡是"持续监听"的生命体征，没有终值。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="transition"></a>
## Transitions（转场切镜）

> 在两段场景之间通过形状匹配、百叶窗、整屏顶推或翻飞坍缩完成叙事换挡。（共 **15 张卡 / 19 个样式**）

### transition 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`bottom-push-stack-wipe`](#style-bottom-push-stack-wipe) | <img src="../assets/card-previews/bottom-push-stack-wipe.jpg" width="440" alt="bottom-push-stack-wipe 4格过程预览"> | 多章节产品片的换章骨架（每章一个卖点一种底色）；需要翻页节奏感贯穿全片的段落切换 | `5.7s`<br>中 |
| [`card-flip-reveal`](#style-card-flip-reveal) | <img src="../assets/card-previews/card-flip-reveal.jpg" width="440" alt="card-flip-reveal 4格过程预览"> | 功能→成果的成对叙事：一排功能卡逐张翻出各自的指标/结论；元素级转场卡 | `5.0s`<br>中高 |
| [`card-flock-tumble`](#style-card-flock-tumble) | <img src="../assets/card-previews/card-flock-tumble.jpg" width="440" alt="card-flock-tumble 4格过程预览"> | 能量高潮段（功能页群→品牌口号的爆点转场）；霓虹/极光暗场调性；多页面能力收束成一句话… | `4.5s`<br>极高 |
| [`circle-match-iris`](#style-circle-match-iris) | <img src="../assets/card-previews/circle-match-iris.jpg" width="440" alt="circle-match-iris 4格过程预览"> | 前景有圆形元素（头像/图标/圆钮）、后景有圆形主体（donut 图/圆环进度）的接缝；… | `5.5s`<br>中高 |
| [`gradient-transition`](#style-gradient-transition) | <img src="../assets/card-previews/gradient-transition.jpg" width="440" alt="gradient-transition 4格过程预览"> | 氛围底/章节底色的连续变奏；给静态排版段落提供活着的背景层 | `6.7s`<br>低 |
| [`line-carry-transition`](#style-line-carry-transition) | <img src="../assets/card-previews/line-carry-transition.jpg" width="440" alt="line-carry-transition 4格过程预览"> | 两个有图形亲缘的场景之间（进度条→卡框、下划线→图表轴）；一支片子的招牌转场位，Cat… | `6.3s`<br>中 |
| [`mosaic-reframe`](#style-mosaic-reframe) | <img src="../assets/card-previews/mosaic-reframe.jpg" width="440" alt="mosaic-reframe 4格过程预览"> | 同一批内容多种看法的陈列转场：作品集/模板库/相册产品的布局能力展示 | `7.1s`<br>中 |
| [`barn-door-split`](#style-barn-door-split) | <img src="../assets/card-previews/barn-door-split.jpg" width="440" alt="barn-door-split 4格过程预览"> | 新旧交替：改版前后、方案 A→方案 B | `5.0s`<br>中高 |
| [`ink-bleed-reveal`](#style-ink-bleed-reveal) | <img src="../assets/card-previews/ink-bleed-reveal.jpg" width="440" alt="ink-bleed-reveal 4格过程预览"> | 旧景→新景替换；书写感、叙事调性 | `4.3s`<br>中 |
| [`flash-cut`](#style-flash-cut)<br><sub>所属卡：`shot-transitions`</sub> | <img src="../assets/card-previews/flash-cut.jpg" width="440" alt="flash-cut 4格过程预览"> | 交互穿透、能量相近的页面→页面（库内已有，收编） | `5.0s`<br>n/a |
| [`whip-pan`](#style-whip-pan)<br><sub>所属卡：`shot-transitions`</sub> | <img src="../assets/card-previews/whip-pan.jpg" width="440" alt="whip-pan 4格过程预览"> | 快节奏功能段连打（高能量→高能量的轻快款，比 B 式省帧提速） | `4.3s`<br>n/a |
| [`mask-wipe`](#style-mask-wipe)<br><sub>所属卡：`shot-transitions`</sub> | <img src="../assets/card-previews/mask-wipe.jpg" width="440" alt="mask-wipe 4格过程预览"> | 语义化接缝：功能总览→该功能详情（点开这张卡进入它的世界） | `4.7s`<br>n/a |
| [`glitch-displace`](#style-glitch-displace) | <img src="../assets/card-previews/glitch-displace.jpg" width="440" alt="glitch-displace 4格过程预览"> | 故障/断裂语义；高潮前的暴力换页 | `4.5s`<br>高 |
| [`invisible-cut`](#style-invisible-cut)<br><sub>所属卡：`transition-hidden-cut`</sub> | <img src="../assets/card-previews/invisible-cut.jpg" width="440" alt="invisible-cut 4格过程预览"> | 想让换景完全无痕的页面→页面；伪一条 take的主力款 | `3.7s`<br>n/a |
| [`versus-slam`](#style-versus-slam)<br><sub>所属卡：`transition-hidden-cut`</sub> | <img src="../assets/card-previews/versus-slam.jpg" width="440" alt="versus-slam 4格过程预览"> | 对比/对阵语义的开屏或章节头（新旧方案、双产品、before/after） | `3.5s`<br>n/a |
| [`light-leak-burn`](#style-light-leak-burn)<br><sub>所属卡：`transition-hidden-cut`</sub> | <img src="../assets/card-previews/light-leak-burn.jpg" width="440" alt="light-leak-burn 4格过程预览"> | 想要暖调/胶片味的章节过渡；比白闪柔、有方向、有温度 | `4.3s`<br>n/a |
| [`letterform-zoom`](#style-letterform-zoom) | <img src="../assets/card-previews/letterform-zoom.jpg" width="440" alt="letterform-zoom 4格过程预览"> | 章节标题→正文；替代 D 式黑场字卡的高能量款 | `5.0s`<br>n/a |
| [`white-flash-logo-simplify-cut`](#style-white-flash-logo-simplify-cut) | <img src="../assets/card-previews/white-flash-logo-simplify-cut.jpg" width="440" alt="white-flash-logo-simplify-cut 4格过程预览"> | 品牌段落收束（华丽演绎→干净定妆）；情绪从炫技切换到正式宣告的转场拍 | `4.0s`<br>中高 |
| [`blinds-slice`](#style-blinds-slice) | <img src="../assets/card-previews/blinds-slice.jpg" width="440" alt="blinds-slice 4格过程预览"> | 翻页/推进语义；横向阅读动线页面 | `4.4s`<br>中 |

<a id="card-bottom-push-stack-wipe"></a>
<a id="style-bottom-push-stack-wipe"></a>
### `bottom-push-stack-wipe`

![bottom-push-stack-wipe 4格过程预览](../assets/card-previews/bottom-push-stack-wipe.jpg)

- **默认时长 / 能量**：`5.7s`（170f @ 30fps） · 中
- **画面怎么演**：底边上推换章——新场景连底色整屏从底边向上推入，把旧场景物理顶出画外，连推数章各配一种饱和底色，内容钉死在各自色底坐标系里随底色走
- **什么时候选它**：多章节产品片的换章骨架（每章一个卖点一种底色）；需要"翻页节奏感"贯穿全片的段落切换
- **实战提示词示例**（可直接复制改字）：
  > 用 `bottom-push-stack-wipe` 做一个 5.7 秒转场镜头：承接上一镜并在中段完成画面切换（底边上推换章——新场景连底色整屏从底边向上推入，把旧场景物理顶出画…），自然过渡到新章节。

<details>
<summary>展开 <code>bottom-push-stack-wipe</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"bottom-push-stack-wipe","style":"bottom-push-stack-wipe","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"多章节产品片的换章骨架（每章一个卖点一种底色）；需要翻页节奏感贯穿全片…","accentColor":"#285444"}}
```

- **时序参考**：demo 三连推 170f（~5.7s）；单次推入 26f + 章内 hold ~1.2s
- **导演意图**：wipe-transitions 是一条边界扫过、新旧页都不动；page-turn 是旧页对开门 裂开滑出。本卡是第三种物性：**新章把旧章顶出去**——两屏刚性接触、同速 同向位移，像自动售货机压栈。命门是"连底色整屏走"：底色+窗口卡+装饰 条焊成一块整料从底边推入，观众读到"换了个世界"而不是"换了张卡"。 重 ease-out（快进慢停）给推入一个"哐"的落位感；上缘 40px 接缝阴影 是两屏物理接触的证据。连推三章且底色饱和度拉满，换章本身就成了全片 的节拍器——slack 原片全片就靠这一招做骨架。

</details>

<a id="card-card-flip-reveal"></a>
<a id="style-card-flip-reveal"></a>
### `card-flip-reveal`

![card-flip-reveal 4格过程预览](../assets/card-previews/card-flip-reveal.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高
- **画面怎么演**：功能卡 3D 翻面揭示——卡片沿 Y 轴翻 180°，正面 UI 翻到侧棱最薄处掠过一道随角度移动的受光，背面揭出大号结论数字，逐张错峰扫过整排
- **什么时候选它**："功能→成果"的成对叙事：一排功能卡逐张翻出各自的指标/结论；元素级转场卡
- **实战提示词示例**（可直接复制改字）：
  > 用 `card-flip-reveal` 做一个 5.0 秒转场镜头：承接上一镜并在中段完成画面切换（功能卡 3D 翻面揭示——卡片沿 Y 轴翻 180°，正面 UI …），自然过渡到新章节。

<details>
<summary>展开 <code>card-flip-reveal</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"card-flip-reveal","style":"card-flip-reveal","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"功能→成果的成对叙事：一排功能卡逐张翻出各自的指标/结论；元素级转场卡","accentColor":"#285444"}}
```

- **时序参考**：全程 150f（~5s，含 hold）；单卡 4f 预备 + 16f 翻 + ~10f 弹簧落定，三卡错峰 12f
- **导演意图**：库内"翻"字辈已有 wipe-transitions 百叶窗（叶片逐条翻面，讲换页）。 本卡是**语义翻面**：一张卡的正反两面是一对因果——正面是功能界面， 背面是它带来的数字结论。翻面动作本身 就是"所以呢？"的回答，Apple bento 段落的标准语法。逐张错峰 10f 扫过 一排，三张卡三个数字节奏读作"成果连报"。

</details>

<a id="card-card-flock-tumble"></a>
<a id="style-card-flock-tumble"></a>
### `card-flock-tumble`

![card-flock-tumble 4格过程预览](../assets/card-previews/card-flock-tumble.jpg)

- **默认时长 / 能量**：`4.5s`（135f @ 30fps） · 极高（全片能量顶点用）
- **画面怎么演**：三张 UI 页卡从侧棱薄边 3D 翻飞成阶梯站定（全程清晰、样条连续丝滑），站定后保持慢转不停，快速收束吸入中心，炸出单个湍流烟雾环扩散，巨字横贯收场
- **什么时候选它**：能量高潮段（功能页群→品牌口号的爆点转场）；霓虹/极光暗场调性；"多页面能力"收束成一句话的段落
- **实战提示词示例**（可直接复制改字）：
  > 用 `card-flock-tumble` 做一个 4.5 秒转场镜头：承接上一镜并在中段完成画面切换（三张 UI 页卡从侧棱薄边 3D 翻飞成阶梯站定（全程清晰、样条连…），自然过渡到新章节。

<details>
<summary>展开 <code>card-flock-tumble</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"card-flock-tumble","style":"card-flock-tumble","durationSeconds":4.5,"props":{"title":"你的产品主标题","subtitle":"能量高潮段（功能页群→品牌口号的爆点转场）；霓虹/极光暗场调性；多页面…","accentColor":"#285444"}}
```

- **时序参考**：翻飞 ~1.5s + 慢转展示 ~0.3s + 收束 0.3s + 烟环+巨字 ~2s；全段 4.5s
- **导演意图**：三张页卡像被甩出的扑克在 3D 空间翻飞列队，站定亮相后被瞬间 吸入中心，炸出一圈烟雾环，品牌巨字穿环而出——"能力展示→能量 坍缩→口号爆发"一气呵成。命门有三：**丝滑**（侧棱→翻飞→站定 一条 Catmull-Rom 样条导数连续，分段插值的顿挫会被读出来）、 **不许停**（站定后保持低角速度慢转到收束，静止段被裁"不要停住， 保持旋转"——高潮段没有静帧）、**全程清晰**（motion blur/景深糊 全删，被裁"不要加模糊效果"）。

</details>

<a id="card-circle-match-iris"></a>
<a id="style-circle-match-iris"></a>
### `circle-match-iris`

![circle-match-iris 4格过程预览](../assets/card-previews/circle-match-iris.jpg)

- **默认时长 / 能量**：`5.5s`（165f @ 30fps） · 中高
- **画面怎么演**：圆心匹配光圈切——光圈从页面上圆形元素的圆心炸开，圈内新页的圆形图表接在同一个圆上；匹配剪辑给光圈一个语义锚点
- **什么时候选它**：前景有圆形元素（头像/图标/圆钮）、后景有圆形主体（donut 图/圆环进度）的接缝；转场技法卡
- **实战提示词示例**（可直接复制改字）：
  > 用 `circle-match-iris` 做一个 5.5 秒转场镜头：承接上一镜并在中段完成画面切换（圆心匹配光圈切——光圈从页面上圆形元素的圆心炸开，圈内新页的圆形图…），自然过渡到新章节。

<details>
<summary>展开 <code>circle-match-iris</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"circle-match-iris","style":"circle-match-iris","durationSeconds":5.5,"props":{"title":"你的产品主标题","subtitle":"前景有圆形元素（头像/图标/圆钮）、后景有圆形主体（donut 图/圆…","accentColor":"#285444"}}
```

- **时序参考**：5.5s / 165f（入场+定睛 40f + 蓄力 7f + 接圆开圈 37f + sweep 58f + 静止 47f）
- **导演意图**：普通 iris 光圈（词汇表原条目）从任意点开圈，观众只读到"换页了"。 本卡把它和 match-cut 焊死：光圈必须从前景一个**真实圆形元素**的圆心 炸开，圈内长出的新页里有个圆形图表恰好接在同一个圆上——观众看到的 是"头像的圆变成了图表的圆"，圆形本身完成叙事（这个人→这个人的数据）。 这是 match-cut 在 UI 语境里的落地形态：不靠构图巧合，靠语义圆对圆。 与穿越三式同属"后景在前景里预先在场"，但锚点是抽象形状而非容器。

</details>

<a id="card-gradient-transition"></a>
<a id="style-gradient-transition"></a>
### `gradient-transition`

![gradient-transition 4格过程预览](../assets/card-previews/gradient-transition.jpg)

- **默认时长 / 能量**：`6.7s`（200f @ 30fps） · 低（纯背景运动，为前景内容让路）
- **画面怎么演**：背景在 linear、radial、conic 三类 CSS 渐变间平滑过渡——角度、色标、中心、半径逐参数插值，段间交叉淡化换类型
- **什么时候选它**：氛围底/章节底色的连续变奏；给静态排版段落提供"活着"的背景层
- **实战提示词示例**（可直接复制改字）：
  > 用 `gradient-transition` 做一个 6.7 秒转场镜头：承接上一镜并在中段完成画面切换（背景在 linear、radial、conic 三类 CSS 渐变…），自然过渡到新章节。

<details>
<summary>展开 <code>gradient-transition</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"gradient-transition","style":"gradient-transition","durationSeconds":6.7,"props":{"title":"你的产品主标题","subtitle":"氛围底/章节底色的连续变奏；给静态排版段落提供活着的背景层","accentColor":"#285444"}}
```

- **时序参考**：约 6.7s（200f@30fps；linear 0–2.3s · radial 1.9–4.4s · conic 3.9–6.7s）
- **导演意图**：渐变不是静态贴图而是可动画的参数集：同类型渐变内部任何参数都能插值出丝滑变化，跨类型则用短交叉淡化衔接。作背景层用，给"没有主体运动"的段落一层持续的低速能量。

</details>

<a id="card-line-carry-transition"></a>
<a id="style-line-carry-transition"></a>
### `line-carry-transition`

![line-carry-transition 4格过程预览](../assets/card-previews/line-carry-transition.jpg)

- **默认时长 / 能量**：`6.3s`（190f @ 30fps） · 中
- **画面怎么演**：线条接力横移转场——场景 A 的进度条延伸出画，镜头跟线横移，线在移动中拐角围出场景 B 的卡框，全程无剪切
- **什么时候选它**：两个有图形亲缘的场景之间（进度条→卡框、下划线→图表轴）；一支片子的招牌转场位，Catch Me If You Can 片头的图形接力
- **实战提示词示例**（可直接复制改字）：
  > 用 `line-carry-transition` 做一个 6.3 秒转场镜头：承接上一镜并在中段完成画面切换（线条接力横移转场——场景 A 的进度条延伸出画，镜头跟线横移，线在…），自然过渡到新章节。

<details>
<summary>展开 <code>line-carry-transition</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"line-carry-transition","style":"line-carry-transition","durationSeconds":6.3,"props":{"title":"你的产品主标题","subtitle":"两个有图形亲缘的场景之间（进度条→卡框、下划线→图表轴）；一支片子的招…","accentColor":"#285444"}}
```

- **时序参考**：~6.3s / 190f（进度条走满 36f + 冲出 10f + 横移 56f + 收框 24f + 框内海报 30f + 静止 24f）
- **导演意图**：转场库三大族（穿越/藏切/体块）都在回答"场景怎么换"；本卡的回答是 **根本不换——一条线牵着你走过去**。进度条走满后末端延伸成长线冲出 卡缘，镜头跟着线横移 1920px 进入新世界，线在移动中拐直角围出 B 场景 的卡框，框闭合、内容淡入，从头到尾观众的眼睛没离开过这条线。图形 连续性本身就是转场。与 match-cut 的区别：那是切点两侧形状对位—— 终究还是切；这是连续绘制——**没有切**。线的身份要有叙事逻辑（进度条 "走完了"所以延伸出去），无来由的线只是装饰。

</details>

<a id="card-mosaic-reframe"></a>
<a id="style-mosaic-reframe"></a>
### `mosaic-reframe`

![mosaic-reframe 4格过程预览](../assets/card-previews/mosaic-reframe.jpg)

- **默认时长 / 能量**：`7.1s`（214f @ 30fps） · 中（连续流动的重排，无爆点，气质从容）
- **画面怎么演**：12 张瓦片在规则网格、feature mosaic、对角瀑布串三种排版间连续变形，位置宽高各自插值、逐片微错峰，段间留 hold
- **什么时候选它**："同一批内容多种看法"的陈列转场：作品集/模板库/相册产品的布局能力展示
- **实战提示词示例**（可直接复制改字）：
  > 用 `mosaic-reframe` 做一个 7.1 秒转场镜头：承接上一镜并在中段完成画面切换（12 张瓦片在规则网格、feature mosaic、对角瀑布串三…），自然过渡到新章节。

<details>
<summary>展开 <code>mosaic-reframe</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"mosaic-reframe","style":"mosaic-reframe","durationSeconds":7.1,"props":{"title":"你的产品主标题","subtitle":"同一批内容多种看法的陈列转场：作品集/模板库/相册产品的布局能力展示","accentColor":"#285444"}}
```

- **时序参考**：约 7.1s（214f@30fps；浮现 0–22f · hold A · A→B 56–92f · hold B · B→C 132–176f · hold C 至 214f）
- **导演意图**：让观众看见"布局本身在思考"：同样 12 张内容，从整齐档案态（网格）变成有主次的策展态（feature mosaic），再变成有态度的动态态（对角瀑布）。## 动效核心 - 三套布局按 1920×1080 原生像素硬编码为坐标表（内容区 x 96–1824、y 212–984）：A=4×3 规则网格（间距 24）； B=6×4 单元格 mosaic（首片占 3×2 大位，间距 16）；C=竖幅相纸 300×372 沿 (850,214)→(1724,930) 对角摊开， `rot = −15° + i·3°` 递增旋转 - 每片对中心 x/y、w/h、rot **独立插值**，不走 transform 整体缩放——宽高真实变化，圆角阴影不变形； 位置先到：w/h 晚 2f、旋转晚 4f 收敛，B→C 的旋转带一次轻过冲（bezier 0.45,0,0.3,1.22） - 换位曲线 bezier(0.75,0,0.15,1)（慢起 → 急走 → 长尾软落），A→B 每片 26f、B→C 每片 30f； 途中按段进度 sin 包络抬起（放大 3.5% + 阴影变大变虚），落位贴回 - 因果驱动：右上角分段控件 Grid / Mosaic / Cascade 的强调色胶囊先滑到下一档（snappy 12f，途中横向拉长）， 瓦片晚 4f 才开始重排（父先动、子跟随） - 错峰：A→B 按序号先密后疏扫过（10f 跨度）；B→C 像发牌一样等间隔依次摊开（14f 跨度）， B→C 起叠放次序切换为"后发的压上面"（B 态无重叠，切换不可见） - 三态三种语气：B 态主图压衬线大字图注（Featured shot / Golden Hour / Shot 01 · Crash zoom · 4.5 s 逐词升起）； C 态瓦片长出 14px 相纸白边，左下留白处升起衬线大标题 + 副行，尾帧是完整海报 （demo 是 video-shotcraft 的 12 镜分镜板：页眉标志 + 字标 + Storyboard，收尾「Every shot, in sequence.」+ 品牌 tagline） - 开场：12 张照片沿对角线错峰升起（16f snappy），全程相机极缓推近 1→1.025

</details>

<a id="card-page-turn-transitions"></a>
<a id="style-barn-door-split"></a>
### `page-turn-transitions`

![barn-door-split 4格过程预览](../assets/card-previews/barn-door-split.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高
- **画面怎么演**：整页体块转场——barn-door-split 对开门裂幕（旧页裂两半滑出、新页迎上）
- **什么时候选它**：新旧交替：改版前后、方案 A→方案 B
- **实战提示词示例**（可直接复制改字）：
  > 用 `barn-door-split` 做一个 5.0 秒转场镜头：承接上一镜并在中段完成画面切换（整页体块转场——barn-door-split 对开门裂幕（旧页裂…），自然过渡到新章节。

<details>
<summary>展开 <code>barn-door-split</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"page-turn-transitions","style":"barn-door-split","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"新旧交替：改版前后、方案 A→方案 B","accentColor":"#285444"}}
```

- **时序参考**：单式 150f（前态建立 30–40f + 转场 24–40f + 跟随与收尾 ≥70f），约 5.0s
- **导演意图**：shot-transitions 三式和 transition-travel/hidden-cut 都把页面当"场景" ——相机在场景间移动。本卡把页面当**实体**：它有厚度、有重量、会 裂开。体块隐喻的仪式感更强，适合章节级大换页（功能 A 讲完→功能 B） 而非镜头级小交棒。对开门是"旧的让位"——旧页从正中撕开滑走、新页 从底下迎上来，暗示取代关系，专管新旧交替。

</details>

<a id="card-print-texture-transitions"></a>
<a id="style-ink-bleed-reveal"></a>
### `print-texture-transitions`

![ink-bleed-reveal 4格过程预览](../assets/card-previews/ink-bleed-reveal.jpg)

- **默认时长 / 能量**：`4.3s`（130f @ 30fps） · 中（渐进显形，无冲击拍）
- **画面怎么演**：印刷质感转场——ink-bleed-reveal 墨渗揭示（须状渗边洇开吃掉旧景）
- **什么时候选它**：旧景→新景替换；书写感、叙事调性
- **实战提示词示例**（可直接复制改字）：
  > 用 `ink-bleed-reveal` 做一个 4.3 秒转场镜头：承接上一镜并在中段完成画面切换（印刷质感转场——ink-bleed-reveal 墨渗揭示（须状渗…），自然过渡到新章节。

<details>
<summary>展开 <code>ink-bleed-reveal</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"print-texture-transitions","style":"ink-bleed-reveal","durationSeconds":4.3,"props":{"title":"你的产品主标题","subtitle":"旧景→新景替换；书写感、叙事调性","accentColor":"#285444"}}
```

- **时序参考**：4–4.5s（洇开段 55–80f + 静止收尾 ≥30f）
- **导演意图**：转场语言已有交棒（shot-transitions 三式）和穿越（transition-travel） ，都是空间/光学隐喻。本式开第三族：**介质隐喻**——新画面不是"到来" 而是"印染"出来的，直接调用库内纸墨审美的物理想象：像一滴墨落在 宣纸上洇开吃掉旧景，有机、书写感。天然亲和 paper/ink 调性的片子， 是 light-leak-burn（强调色漏光）之外的另一个"介质系"接缝选择。

</details>

<a id="card-shot-transitions"></a>
### `shot-transitions`（含 3 个变体样式）

- **家族共性**：镜头交棒三式——推进流白、whip-pan 甩镜（急刹款）、mask-wipe 穿窗（纵深款），按能量落差与接缝语义选型
- **适用场景**：任何两镜衔接处（技法卡，分镜阶段排完镜头后逐个接缝选一式） · **能量**：n/a（技法卡，不占能量位）

<a id="style-flash-cut"></a>
#### 变体 `flash-cut`

![flash-cut 4格过程预览](../assets/card-previews/flash-cut.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：前镜相机推进，切点跨骑一层白闪盖住换页
- **优先场景**：交互穿透、能量相近的页面→页面（库内已有，收编）
- **实战提示词示例**：
  > 用 `flash-cut` 做一个 5.0 秒转场镜头：承接上一镜并在中段完成画面切换（前镜相机推进，切点跨骑一层白闪盖住换页），自然过渡到新章节。

<details>
<summary>展开 <code>flash-cut</code> JSON 片段</summary>

```json
{"card":"shot-transitions","style":"flash-cut","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"交互穿透、能量相近的页面→页面（库内已有，收编）","accentColor":"#285444"}}
```

</details>

<a id="style-whip-pan"></a>
#### 变体 `whip-pan`

![whip-pan 4格过程预览](../assets/card-previews/whip-pan.jpg)

- **默认时长**：`4.3s`（130f @ 30fps）
- **动作亮点**：机位一拍横甩到下一场景，中段运动模糊糊到不可辨，借糊帧换景
- **优先场景**：快节奏功能段连打（高能量→高能量的轻快款，比 B 式省帧提速）
- **实战提示词示例**：
  > 用 `whip-pan` 做一个 4.3 秒转场镜头：承接上一镜并在中段完成画面切换（机位一拍横甩到下一场景，中段运动模糊糊到不可辨，借糊帧换景），自然过渡到新章节。

<details>
<summary>展开 <code>whip-pan</code> JSON 片段</summary>

```json
{"card":"shot-transitions","style":"whip-pan","durationSeconds":4.3,"props":{"title":"你的产品主标题","subtitle":"快节奏功能段连打（高能量→高能量的轻快款，比 B 式省帧提速）","accentColor":"#285444"}}
```

</details>

<a id="style-mask-wipe"></a>
#### 变体 `mask-wipe`

![mask-wipe 4格过程预览](../assets/card-previews/mask-wipe.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：页面内真实元素（卡片）放大成全屏窗口，新场景从窗内长出接管
- **优先场景**：语义化接缝：功能总览→该功能详情（"点开这张卡进入它的世界"）
- **实战提示词示例**：
  > 用 `mask-wipe` 做一个 4.7 秒转场镜头：承接上一镜并在中段完成画面切换（页面内真实元素（卡片）放大成全屏窗口，新场景从窗内长出接管），自然过渡到新章节。

<details>
<summary>展开 <code>mask-wipe</code> JSON 片段</summary>

```json
{"card":"shot-transitions","style":"mask-wipe","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"语义化接缝：功能总览→该功能详情（点开这张卡进入它的世界）","accentColor":"#285444"}}
```

</details>

<a id="card-tear-streak-transitions"></a>
<a id="style-glitch-displace"></a>
### `tear-streak-transitions`

![glitch-displace 4格过程预览](../assets/card-previews/glitch-displace.jpg)

- **默认时长 / 能量**：`4.5s`（135f @ 30fps） · 高
- **画面怎么演**：撕裂转场——glitch-displace 噪声撕裂（16 横条错位抖动中硬切），数字故障语义的条带级撕裂
- **什么时候选它**：故障/断裂语义；高潮前的暴力换页
- **实战提示词示例**（可直接复制改字）：
  > 用 `glitch-displace` 做一个 4.5 秒转场镜头：承接上一镜并在中段完成画面切换（撕裂转场——glitch-displace 噪声撕裂（16 横条错…），自然过渡到新章节。

<details>
<summary>展开 <code>glitch-displace</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"tear-streak-transitions","style":"glitch-displace","durationSeconds":4.5,"props":{"title":"你的产品主标题","subtitle":"故障/断裂语义；高潮前的暴力换页","accentColor":"#285444"}}
```

- **时序参考**：前态 ≥40f + 撕裂 16–24f + 收尾 ≥40f，约 4.5s（135f）
- **导演意图**：本卡管**条带级撕裂**——页面被切成横条高速运动，但每条内容完整。 这是反复裁决划出的品味分界：碎块系转场三连否（doom-melt 竖条坠落、 pixel-dissolve 方块翻黑、facade-block 砖块翻飞全部淘汰），条带系过关。碎块读作"页面被破坏"，条带读作"页面在高速 运动"——完整性不破、能量却拉满。横向撕：条带左右错位抖动 + 双色剪影重影（RGB split 的克制版：同一页内容的两份单色剪影，只用画面强调色两色，±12px 错开）。 适用系统故障/瞬间跳变语义——demo 用它做"发布控制台从 Rolling out 99% 跳到 is live"的状态跳变。

</details>

<a id="card-transition-hidden-cut"></a>
### `transition-hidden-cut`（含 3 个变体样式）

- **家族共性**：藏切点转场三式——前景遮挡隐形切、对撞开屏、暖色漏光，硬切藏进遮挡/撞击/光峰的 1-3 帧里，观众看不见剪刀
- **适用场景**：两镜衔接处需要"无痕换景"或"仪式感开屏"时（技法卡，与 shot-transitions 三式同层选型） · **能量**：n/a（技法卡，不占能量位）

<a id="style-invisible-cut"></a>
#### 变体 `invisible-cut`

![invisible-cut 4格过程预览](../assets/card-previews/invisible-cut.jpg)

- **默认时长**：`3.7s`（110f @ 30fps）
- **动作亮点**：一张超画幅卡片带重运动模糊贴脸横扫，糊满全屏的遮挡帧内背景 A→B 硬切，卡片飞出观众以为还是同一镜
- **优先场景**：想让换景完全无痕的页面→页面；伪"一条 take"的主力款
- **实战提示词示例**：
  > 用 `invisible-cut` 做一个 3.7 秒转场镜头：承接上一镜并在中段完成画面切换（一张超画幅卡片带重运动模糊贴脸横扫，糊满全屏的遮挡帧内背景 A→B…），自然过渡到新章节。

<details>
<summary>展开 <code>invisible-cut</code> JSON 片段</summary>

```json
{"card":"transition-hidden-cut","style":"invisible-cut","durationSeconds":3.7,"props":{"title":"你的产品主标题","subtitle":"想让换景完全无痕的页面→页面；伪一条 take的主力款","accentColor":"#285444"}}
```

</details>

<a id="style-versus-slam"></a>
#### 变体 `versus-slam`

![versus-slam 4格过程预览](../assets/card-previews/versus-slam.jpg)

- **默认时长**：`3.5s`（105f @ 30fps）
- **动作亮点**：左右两半屏带斜切边从画外加速对冲撞合，撞击帧白闪+震屏+VS 盖章，切点就是撞击本身
- **优先场景**：对比/对阵语义的开屏或章节头（新旧方案、双产品、before/after）
- **实战提示词示例**：
  > 用 `versus-slam` 做一个 3.5 秒转场镜头：承接上一镜并在中段完成画面切换（左右两半屏带斜切边从画外加速对冲撞合，撞击帧白闪+震屏+VS 盖章…），自然过渡到新章节。

<details>
<summary>展开 <code>versus-slam</code> JSON 片段</summary>

```json
{"card":"transition-hidden-cut","style":"versus-slam","durationSeconds":3.5,"props":{"title":"你的产品主标题","subtitle":"对比/对阵语义的开屏或章节头（新旧方案、双产品、before/afte…","accentColor":"#285444"}}
```

</details>

<a id="style-light-leak-burn"></a>
#### 变体 `light-leak-burn`

![light-leak-burn 4格过程预览](../assets/card-previews/light-leak-burn.jpg)

- **默认时长**：`4.3s`（130f @ 30fps）
- **动作亮点**：三团琥珀柔光沿对角线斜扫，光峰帧吞掉旧页约七成时硬切新页，光退散时新页已就位
- **优先场景**：想要暖调/胶片味的章节过渡；比白闪柔、有方向、有温度
- **实战提示词示例**：
  > 用 `light-leak-burn` 做一个 4.3 秒转场镜头：承接上一镜并在中段完成画面切换（三团琥珀柔光沿对角线斜扫，光峰帧吞掉旧页约七成时硬切新页，光退散时…），自然过渡到新章节。

<details>
<summary>展开 <code>light-leak-burn</code> JSON 片段</summary>

```json
{"card":"transition-hidden-cut","style":"light-leak-burn","durationSeconds":4.3,"props":{"title":"你的产品主标题","subtitle":"想要暖调/胶片味的章节过渡；比白闪柔、有方向、有温度","accentColor":"#285444"}}
```

</details>

<a id="card-transition-travel"></a>
<a id="style-letterform-zoom"></a>
### `transition-travel`

![letterform-zoom 4格过程预览](../assets/card-previews/letterform-zoom.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · n/a（技法卡，不占能量位）
- **画面怎么演**：穿越式转场——字腔穿越：巨型章节标题的字形就是一扇窗，镜头钻进字形笔画完成换景
- **什么时候选它**：章节标题→正文；替代 D 式黑场字卡的高能量款
- **实战提示词示例**（可直接复制改字）：
  > 用 `letterform-zoom` 做一个 5.0 秒转场镜头：承接上一镜并在中段完成画面切换（穿越式转场——字腔穿越：巨型章节标题的字形就是一扇窗，镜头钻进字形…），自然过渡到新章节。

<details>
<summary>展开 <code>letterform-zoom</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"transition-travel","style":"letterform-zoom","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"章节标题→正文；替代 D 式黑场字卡的高能量款","accentColor":"#285444"}}
```

- **时序参考**：n/a（技法卡；demo 150f，主推动作段 52f，前后 hold 另计，帧数从相邻镜头预算里划）
- **导演意图**：shot-transitions 三式是"交棒"型——前镜收尾、后镜入场，接缝靠白闪/糊帧/ 窗口盖住换页瞬间。本卡是"穿越"型——后景在前景画面里 以真实元素存在（字形洞），镜头一条连续空间运动钻进去， 观众从头到尾跟着同一个物体，没有交棒瞬间。选型口径：后景能在前景里"预先 在场"→穿越；两景只是先后关系、无空间嵌套→交棒。字腔穿越的语义是 "标题即是门"（章节字卡与转场二合一）。

</details>

<a id="card-white-flash-logo-simplify-cut"></a>
<a id="style-white-flash-logo-simplify-cut"></a>
### `white-flash-logo-simplify-cut`

![white-flash-logo-simplify-cut 4格过程预览](../assets/card-previews/white-flash-logo-simplify-cut.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 中高（一次脉冲式重音，前后都是静场）
- **画面怎么演**：液态金属质感的彩色词标静置流光，蓄力后从字心炸出一记白闪过曝，曝光回落时同一位置已是扁平版字标——一次闪白完成质感降维
- **什么时候选它**：品牌段落收束（华丽演绎→干净定妆）；情绪从炫技切换到正式宣告的转场拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `white-flash-logo-simplify-cut` 做一个 4.0 秒转场镜头：承接上一镜并在中段完成画面切换（液态金属质感的彩色词标静置流光，蓄力后从字心炸出一记白闪过曝，曝光…），自然过渡到新章节。

<details>
<summary>展开 <code>white-flash-logo-simplify-cut</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"white-flash-logo-simplify-cut","style":"white-flash-logo-simplify-cut","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"品牌段落收束（华丽演绎→干净定妆）；情绪从炫技切换到正式宣告的转场拍","accentColor":"#285444"}}
```

- **时序参考**：约 4s（120f@30fps；演出 0–34f · 蓄力 34–46f · 冲白 44–54f · 曝光回落 54–76f · 锁定 72–96f · hold 至 120f）
- **导演意图**：先给足华丽（虹彩液态金属在字面上流动、一次斜向高光扫过），再用一次白闪把它"净化"成扁平单色字标——观众读到的是"演出结束，这就是它的正式形象"。降维是修辞：从感性质感切到理性识别。两版同字号同位置，读作"同一个字标被净化了"，不是换了张图。

</details>

<a id="card-wipe-transitions"></a>
<a id="style-blinds-slice"></a>
### `wipe-transitions`

![blinds-slice 4格过程预览](../assets/card-previews/blinds-slice.jpg)

- **默认时长 / 能量**：`4.4s`（132f @ 30fps） · 中
- **画面怎么演**：几何擦除转场——blinds-slice 百叶窗切条（12 根 3D 叶片错峰翻面成波，波扫过后整页由 A 换成 B）
- **什么时候选它**：翻页/推进语义；横向阅读动线页面
- **实战提示词示例**（可直接复制改字）：
  > 用 `blinds-slice` 做一个 4.4 秒转场镜头：承接上一镜并在中段完成画面切换（几何擦除转场——blinds-slice 百叶窗切条（12 根 3…），自然过渡到新章节。

<details>
<summary>展开 <code>blinds-slice</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"wipe-transitions","style":"blinds-slice","durationSeconds":4.4,"props":{"title":"你的产品主标题","subtitle":"翻页/推进语义；横向阅读动线页面","accentColor":"#285444"}}
```

- **时序参考**：前态 ≥20f + 擦除 ~56f + 收尾 ≥40f，约 4.4s（132f）
- **导演意图**：转场库已有三族：穿越系（钻进去）、藏切系（遮住切）、体块系（页面是 实体）。本卡是第四族**几何擦除系**——新旧页都不动，一条几何边界扫过 完成交接，擦除的形状即语义：条扫是"百叶窗逐叶翻面换页"。与 shot-transitions C 式穿窗（元素遮罩擦除）的区别：C 用页面内真实元素当遮罩 （依赖构图），本卡是纯几何形——通用性即定位。适合横向推进、翻页语义。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="rhythm"></a>
## Rhythm（节拍硬切）

> 卡准音乐鼓点的高密度连闪、色块拍点轮播与速度斜坡，制造全片情绪峰值。（共 **8 张卡 / 8 个样式**）

### rhythm 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`paparazzi-flash`](#style-paparazzi-flash) | <img src="../assets/card-previews/paparazzi-flash.jpg" width="440" alt="paparazzi-flash 4格过程预览"> | 高光时刻仪式感：颁奖连拍、关键数字的加冕 | `4.7s`<br>高 |
| [`beat-step-list-theme-cycle`](#style-beat-step-list-theme-cycle) | <img src="../assets/card-previews/beat-step-list-theme-cycle.jpg" width="440" alt="beat-step-list-theme-cycle 4格过程预览"> | 同一产品多种气质/多主题展示段落（modern/playful/expressive … | `4.7s`<br>高 |
| [`comic-panel-split`](#style-comic-panel-split) | <img src="../assets/card-previews/comic-panel-split.jpg" width="440" alt="comic-panel-split 4格过程预览"> | 同一主体多视角并列；漫画感段落 | `5.2s`<br>中高 |
| [`quad-split-parallel-scenes`](#style-quad-split-parallel-scenes) | <img src="../assets/card-previews/quad-split-parallel-scenes.jpg" width="440" alt="quad-split-parallel-scenes 4格过程预览"> | 节奏段功能很多、同时发生的蒙太奇拍；预告片中段的密度峰值 | `3.0s`<br>高 |
| [`jump-cut-punch-in`](#style-jump-cut-punch-in) | <img src="../assets/card-previews/jump-cut-punch-in.jpg" width="440" alt="jump-cut-punch-in 4格过程预览"> | 逐级逼近核心指标；纪录片式盯住 | `4.5s`<br>A 中 |
| [`sakuga-timing-shift`](#style-sakuga-timing-shift) | <img src="../assets/card-previews/sakuga-timing-shift.jpg" width="440" alt="sakuga-timing-shift 4格过程预览"> | 单元素的强调性位移（卡片入场、指标冲线）；需要手工感→高潮爆发反差的段落 | `5.0s`<br>中高 |
| [`freeze-annotate`](#style-freeze-annotate) | <img src="../assets/card-previews/freeze-annotate.jpg" width="440" alt="freeze-annotate 4格过程预览"> | 卡片流/长横移中把一个重点停下给人看；教学解说、评审语境 | `5.3s`<br>中高 |
| [`trailer-bumper`](#style-trailer-bumper) | <img src="../assets/card-previews/trailer-bumper.jpg" width="440" alt="trailer-bumper 4格过程预览"> | 正片开场前的钩子；cold open | `4.7s`<br>A 高 |

<a id="card-beat-cut-moves"></a>
<a id="style-paparazzi-flash"></a>
### `beat-cut-moves`

![paparazzi-flash 4格过程预览](../assets/card-previews/paparazzi-flash.jpg)

- **默认时长 / 能量**：`4.7s`（140f @ 30fps） · 高
- **画面怎么演**：硬切当节拍乐器——连闪定格：三次白闪各硬切同一画面的一个裁切（全景→卡片→特写），快门余韵沉降后停在特写收束
- **什么时候选它**：高光时刻仪式感：颁奖连拍、关键数字的加冕
- **实战提示词示例**（可直接复制改字）：
  > 用 `paparazzi-flash` 做一个 4.7 秒卡拍节奏段：用于「高光时刻仪式感：颁奖连拍、关键数字的加冕」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>paparazzi-flash</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"beat-cut-moves","style":"paparazzi-flash","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"高光时刻仪式感：颁奖连拍、关键数字的加冕","accentColor":"#285444"}}
```

- **时序参考**：全程 140f ≈4.7s（活素材 30f + 三闪 + hold 70f）
- **导演意图**：库内节奏词汇一直只管"一条运动内"的速率（speed-ramp-freeze 是同一条 take 里定格再解冻）和"落定后停多久"（R 系呼吸判例），没有词管**多镜之间切点 怎么排**。本卡补这一块：硬切不做任何过渡，切点间隔本身就是乐谱—— 三次白闪、间隔渐紧（22f→18f），读作快门连拍（A）。与 R 系不 冲突：R 管落定后的停，本卡管切点排布，切串结束必须接足量 hold 把 呼吸还回去。注意这是刻意的例外——节奏偏好判例是单向"放慢"，硬切 串切得越狠，切完的 hold 要比平常更长。

</details>

<a id="card-beat-step-list-theme-cycle"></a>
<a id="style-beat-step-list-theme-cycle"></a>
### `beat-step-list-theme-cycle`

![beat-step-list-theme-cycle 4格过程预览](../assets/card-previews/beat-step-list-theme-cycle.jpg)

- **默认时长 / 能量**：`4.7s`（140f @ 30fps） · 高（0.6s 一拍三通道齐跳，密度型高能）
- **画面怎么演**：三通道节拍器——深色场形容词列表逐拍上移一行，视口中央固定胶囊"接住"下一个词并换色，整场底色同拍跟换；行、色、场三通道锁死同一拍点
- **什么时候选它**："同一产品多种气质/多主题展示"段落（modern/playful/expressive 式形容词连打）；全片节奏最密的一段；音乐段对拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `beat-step-list-theme-cycle` 做一个 4.7 秒卡拍节奏段：用于「同一产品多种气质/多主题展示段落（modern/pla…」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>beat-step-list-theme-cycle</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"beat-step-list-theme-cycle","style":"beat-step-list-theme-cycle","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"同一产品多种气质/多主题展示段落（modern/playful/exp…","accentColor":"#285444"}}
```

- **时序参考**：铺垫 30f + 每拍 18f × 拍数 + 收尾 hold；4 拍约 4.7s（demo 140f）
- **导演意图**：换一次主题色是功能演示；0.6 秒换一次、连换三次、每次"选中行+胶囊色 +全场底色"三件事同帧齐跳——就成了节拍器。用最便宜的变量切换做出 全片最高的节奏密度。命门有二：一是**三通道必须锁同一拍点**，任何 一通道慢半拍，"齐跳"退化成三个各自为政的动画；二是**跳与滑的分界** ——跳变只占拍头 6f，其余 12f 完全静置，拍点要"跳"不要"滑"， 匀速滚动的列表就只是列表。

</details>

<a id="card-panel-grid-moves"></a>
<a id="style-comic-panel-split"></a>
### `panel-grid-moves`

![comic-panel-split 4格过程预览](../assets/card-previews/comic-panel-split.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 中高
- **画面怎么演**：分格节奏——comic-panel-split 漫画斜格劈出同一主体的三个机位，咔咔咔三格定格后末格斜边吃屏成海报
- **什么时候选它**：同一主体多视角并列；漫画感段落
- **实战提示词示例**（可直接复制改字）：
  > 用 `comic-panel-split` 做一个 5.2 秒卡拍节奏段：用于「同一主体多视角并列；漫画感段落」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>comic-panel-split</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"panel-grid-moves","style":"comic-panel-split","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"同一主体多视角并列；漫画感段落","accentColor":"#285444"}}
```

- **时序参考**：156f ≈5.2s（全屏侧拍 20f + 三刀分格定格 + 吃屏 + 海报 hold）
- **导演意图**：与 wall-reveal-moves 的区别是本卡的定位锚：那是"整墙怎么入场" （一次性揭示），这是"格子怎么当节奏器"——分格发生在节拍上，格变即鼓点。 A 是并：画面被三刀斜缝咔咔劈开，同一产品三种机位同时定格， 停一拍后末格斜边扫过吃掉全屏——Scott Pilgrim 的分屏语言。 适合单品多视角（demo：一支刻着 video-shotcraft 的定焦镜头，三格旁白框按 「Shot 01 / 02 / 03」编号，吃屏后落成「Craft the shot.」海报）。

</details>

<a id="card-quad-split-parallel-scenes"></a>
<a id="style-quad-split-parallel-scenes"></a>
### `quad-split-parallel-scenes`

![quad-split-parallel-scenes 4格过程预览](../assets/card-previews/quad-split-parallel-scenes.jpg)

- **默认时长 / 能量**：`3.0s`（90f @ 30fps） · 高（四线并行 + 错拍冲击，标准的 BGM 副歌位）
- **画面怎么演**：画面硬切 2×2 四宫格，四个象限并行跑各自的微场景（打字、急推、逐词、交互链），关键节拍错开 3–6 帧制造信息轰炸
- **什么时候选它**：节奏段"功能很多、同时发生"的蒙太奇拍；预告片中段的密度峰值
- **实战提示词示例**（可直接复制改字）：
  > 用 `quad-split-parallel-scenes` 做一个 3.0 秒卡拍节奏段：用于「节奏段功能很多、同时发生的蒙太奇拍；预告片中段的密度峰值」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>quad-split-parallel-scenes</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"quad-split-parallel-scenes","style":"quad-split-parallel-scenes","durationSeconds":3,"props":{"title":"你的产品主标题","subtitle":"节奏段功能很多、同时发生的蒙太奇拍；预告片中段的密度峰值","accentColor":"#285444"}}
```

- **时序参考**：90f（3s@30fps：0–62f 并行轰炸 + 28f 终态 hold，全程无转场）
- **导演意图**：用并行密度替代顺序展示：四件事同时在眼前发生，观众来不及逐一细读，但每 3–6 帧就有一个象限"动一下"——扫视节奏被牢牢钉住。这是手法卡：格内内容全部可替换，错拍编排才是配方。

</details>

<a id="card-rhythm-interrupt-moves"></a>
<a id="style-jump-cut-punch-in"></a>
### `rhythm-interrupt-moves`

![jump-cut-punch-in 4格过程预览](../assets/card-previews/jump-cut-punch-in.jpg)

- **默认时长 / 能量**：`4.5s`（135f @ 30fps） · A 中
- **画面怎么演**：打断节奏——jump-cut-punch-in 三级跳切推近：同构图三次无补间硬跳放大，逐级逼近目标
- **什么时候选它**：逐级逼近核心指标；纪录片式盯住
- **实战提示词示例**（可直接复制改字）：
  > 用 `jump-cut-punch-in` 做一个 4.5 秒卡拍节奏段：用于「逐级逼近核心指标；纪录片式盯住」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>jump-cut-punch-in</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"rhythm-interrupt-moves","style":"jump-cut-punch-in","durationSeconds":4.5,"props":{"title":"你的产品主标题","subtitle":"逐级逼近核心指标；纪录片式盯住","accentColor":"#285444"}}
```

- **时序参考**：A 135f ≈4.5s
- **导演意图**：库内节奏卡管的都是"怎么切、切多密"；本卡管**怎么断**——观众预期 连续，你偏打断，打断方式即表达：A 是空间断——同构图三次无补间跳大 （1x→1.6x→2.6x），戈达尔跳切的顿挫，比连续推近更有"看这里、再近点、 就是它"的指令感。适合强制聚焦指标。

</details>

<a id="card-sakuga-timing-shift"></a>
<a id="style-sakuga-timing-shift"></a>
### `sakuga-timing-shift`

![sakuga-timing-shift 4格过程预览](../assets/card-previews/sakuga-timing-shift.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高
- **画面怎么演**：一拍三转一拍一——元素先以每 3 帧一步的手翻书顿挫移动，高潮瞬间切成逐帧丝滑冲刺，帧率量化的突变本身就是看点
- **什么时候选它**：单元素的强调性位移（卡片入场、指标冲线）；需要"手工感→高潮爆发"反差的段落
- **实战提示词示例**（可直接复制改字）：
  > 用 `sakuga-timing-shift` 做一个 5.0 秒卡拍节奏段：用于「单元素的强调性位移（卡片入场、指标冲线）；需要手工感→…」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>sakuga-timing-shift</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"sakuga-timing-shift","style":"sakuga-timing-shift","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"单元素的强调性位移（卡片入场、指标冲线）；需要手工感→高潮爆发反差的段落","accentColor":"#285444"}}
```

- **时序参考**：150f（5s）
- **导演意图**：库内时间轴操纵已有 speed-ramp-freeze 的定格解冻与 hit-counter 的局部顿帧。 本卡是另一种——**改的不是速度是帧率本身**： 顿挫段驱动帧 q=floor(f/3)*3，元素每 3 帧才动一步（10fps 手翻书）， 切换帧起改用原始 f 逐帧驱动，丝滑冲刺。一拍三的钝与一拍一的滑 同屏对切，日式作画的拍数演出（shooting on 3s / on 1s）。顿挫段 不是低级感是手工感，切换点即高潮标记。

</details>

<a id="card-speed-ramp-freeze"></a>
<a id="style-freeze-annotate"></a>
### `speed-ramp-freeze`

![freeze-annotate 4格过程预览](../assets/card-previews/freeze-annotate.jpg)

- **默认时长 / 能量**：`5.3s`（158f @ 30fps） · 中高（速度反差本身即energy beat）
- **画面怎么演**：帧号非线性 remap 的节奏手法——定格标注（流动→定格圈注→解冻）
- **什么时候选它**：卡片流/长横移中把一个重点"停下给人看"；教学解说、评审语境
- **实战提示词示例**（可直接复制改字）：
  > 用 `freeze-annotate` 做一个 5.3 秒卡拍节奏段：用于「卡片流/长横移中把一个重点停下给人看；教学解说、评审语境」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>freeze-annotate</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"speed-ramp-freeze","style":"freeze-annotate","durationSeconds":5.3,"props":{"title":"你的产品主标题","subtitle":"卡片流/长横移中把一个重点停下给人看；教学解说、评审语境","accentColor":"#285444"}}
```

- **时序参考**：定格标注全程 158f（≈5.3s，定格段 67f ≥45f）
- **导演意图**：匀速流读作 PPT（R2），全程快流观众抓不住重点（R3）。定格标注在一条 运动里干脆停下来——马克笔圈出重点再走。技术根是帧号 remap（斜率即速率）， 语义是"停课划重点"。

</details>

<a id="card-trailer-grammar-moves"></a>
<a id="style-trailer-bumper"></a>
### `trailer-grammar-moves`

![trailer-bumper 4格过程预览](../assets/card-previews/trailer-bumper.jpg)

- **默认时长 / 能量**：`4.7s`（140f @ 30fps） · A 高
- **画面怎么演**：预告片语法一式——trailer-bumper 前置速剪钩子：三镜 9f 速剪 + 黑场静默一拍，再开场标题
- **什么时候选它**：正片开场前的钩子；cold open
- **实战提示词示例**（可直接复制改字）：
  > 用 `trailer-bumper` 做一个 4.7 秒卡拍节奏段：用于「正片开场前的钩子；cold open」，配合 BGM 节拍高频切换短句或画面焦点并稳态收住。

<details>
<summary>展开 <code>trailer-bumper</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"trailer-grammar-moves","style":"trailer-bumper","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"正片开场前的钩子；cold open","accentColor":"#285444"}}
```

- **时序参考**：A ~4.7s（140f）
- **导演意图**：库内节奏卡各管一段：beat-cut 管切点排布、rhythm-interrupt 管打断。 本卡管**预告片的结构性时刻**——不是某个 镜头怎么动，是整片的关节怎么接：A 是开场钩——正片前 0.9 秒塞 三个最抓眼镜头速剪 + 黑场静默一拍再开场，预告片的"预告"。

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="effects"></a>
## Light & Emphasis（光影与强调）

> 为画面加装品牌画框、扫光、聚光唤醒、暗场反转与 HUD 锁定等质感包装层。（共 **15 张卡 / 23 个样式**）

### effects 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`assemble-then-type-flyin`](#style-assemble-then-type-flyin) | <img src="../assets/card-previews/assemble-then-type-flyin.jpg" width="440" alt="assemble-then-type-flyin 4格过程预览"> | 页面/海报自己长出来的开场；排版类产品的能力展示；从骨架到成稿的两段式叙事 | `5.6s`<br>中高 |
| [`aurora-bloom-bg-flip`](#style-aurora-bloom-bg-flip) | <img src="../assets/card-previews/aurora-bloom-bg-flip.jpg" width="440" alt="aurora-bloom-bg-flip 4格过程预览"> | 叙事转折点（多年以来…→一切都变了）；品牌片从铺垫拉到重音的那一拍；深浅色系之间的段落… | `5.2s`<br>由低到高 |
| [`brand-frame-snap`](#style-brand-frame-snap) | <img src="../assets/card-previews/brand-frame-snap.jpg" width="440" alt="brand-frame-snap 4格过程预览"> | 双模式/双章节产品片的全片包装层（蓝=模式A、绿=模式B 颜色编码）；真实录屏素材的品… | `4.7s`<br>中 |
| [`reticle-lock-on`](#style-reticle-lock-on) | <img src="../assets/card-previews/reticle-lock-on.jpg" width="440" alt="reticle-lock-on 4格过程预览"> | 目标点名；踩音效重拍 | `3.0s`<br>中高 |
| [`glow-orb-ambient`](#style-glow-orb-ambient)<br><sub>所属卡：`glow-flyline-moves`</sub> | <img src="../assets/card-previews/glow-orb-ambient.jpg" width="440" alt="glow-orb-ambient 4格过程预览"> | 暗场段落铺底；卡呼吸感 | `5.7s`<br>A 低 |
| [`flyline-arc`](#style-flyline-arc)<br><sub>所属卡：`glow-flyline-moves`</sub> | <img src="../assets/card-previews/flyline-arc.jpg" width="440" alt="flyline-arc 4格过程预览"> | 数据流向/指标关联；dashboard 叙事 | `4.7s`<br>A 低 |
| [`orb-flyline-relay`](#style-orb-flyline-relay)<br><sub>所属卡：`glow-flyline-moves`</sub> | <img src="../assets/card-previews/orb-flyline-relay.jpg" width="440" alt="orb-flyline-relay 4格过程预览"> | 暗场高光段；三卡接力收束 | `5.5s`<br>A 低 |
| [`attention-bounce`](#style-attention-bounce) | <img src="../assets/card-previews/attention-bounce.jpg" width="440" alt="attention-bounce 4格过程预览"> | 新功能引出：看我→镜头看它→它开面板 | `5.2s`<br>蓄势引入 |
| [`hit-counter`](#style-hit-counter)<br><sub>所属卡：`impact-feedback`</sub> | <img src="../assets/card-previews/hit-counter.jpg" width="440" alt="hit-counter 4格过程预览"> | 功能点连打段--功能很多用连招讲；游戏化语言浓 | `5.9s`<br>高 |
| [`anime-impact`](#style-anime-impact)<br><sub>所属卡：`impact-feedback`</sub> | <img src="../assets/card-previews/anime-impact.jpg" width="440" alt="anime-impact 4格过程预览"> | 全片唯一高潮的那一拳；强调级封顶 | `4.0s`<br>高 |
| [`spotlight-sweep`](#style-spotlight-sweep)<br><sub>所属卡：`light-play-moves`</sub> | <img src="../assets/card-previews/spotlight-sweep.jpg" width="440" alt="spotlight-sweep 4格过程预览"> | 暗场大标题揭示开场 | `5.7s`<br>A 中 / B 低 |
| [`sheen-sweep`](#style-sheen-sweep)<br><sub>所属卡：`light-play-moves`</sub> | <img src="../assets/card-previews/sheen-sweep.jpg" width="440" alt="sheen-sweep 4格过程预览"> | 主角卡静止段的一次加冕 | `5.0s`<br>A 中 / B 低 |
| [`radial-ripple-phone-chips`](#style-radial-ripple-phone-chips) | <img src="../assets/card-previews/radial-ripple-phone-chips.jpg" width="440" alt="radial-ripple-phone-chips 4格过程预览"> | 移动端产品的这就是它定格镜头；功能点分列两侧的介绍段；片头/片尾的产品全景 | `5.6s`<br>低 |
| [`misregistration-hit`](#style-misregistration-hit) | <img src="../assets/card-previews/misregistration-hit.jpg" width="440" alt="misregistration-hit 4格过程预览"> | 全片 1-2 次的命中盖章；标题/大字的到位一瞬 | `4.0s`<br>高 |
| [`scan-bracket-sweep`](#style-scan-bracket-sweep) | <img src="../assets/card-previews/scan-bracket-sweep.jpg" width="440" alt="scan-bracket-sweep 4格过程预览"> | 正在解析/校验这份内容的过程镜头；文档类产品的能力演示；上传→分析链路的中段 | `5.0s`<br>中低 |
| [`scanline-annotate-focus`](#style-scanline-annotate-focus) | <img src="../assets/card-previews/scanline-annotate-focus.jpg" width="440" alt="scanline-annotate-focus 4格过程预览"> | AI 正在读你的页面/品牌的分析镜头；设计系统/品牌规范的拆解介绍；产品能力的自我说明段 | `5.0s`<br>中 |
| [`scanline-assemble-flyin`](#style-scanline-assemble-flyin) | <img src="../assets/card-previews/scanline-assemble-flyin.jpg" width="440" alt="scanline-assemble-flyin 4格过程预览"> | 页面自己生成的开场；AI 建站/自动排版类产品的核心演示；从空白到成品的能力叙事 | `5.2s`<br>中高 |
| [`kanada-perspective-snap`](#style-kanada-perspective-snap)<br><sub>所属卡：`slam-entrance-moves`</sub> | <img src="../assets/card-previews/kanada-perspective-snap.jpg" width="440" alt="kanada-perspective-snap 4格过程预览"> | 单卡潇洒亮相；调性偏动漫/轻快 | `4.0s`<br>高 |
| [`score-slam`](#style-score-slam)<br><sub>所属卡：`slam-entrance-moves`</sub> | <img src="../assets/card-previews/score-slam.jpg" width="440" alt="score-slam 4格过程预览"> | KPI/比分类重磅数字登场 | `4.5s`<br>高 |
| [`impact-burst-kit`](#style-impact-burst-kit)<br><sub>所属卡：`slam-entrance-moves`</sub> | <img src="../assets/card-previews/impact-burst-kit.jpg" width="440" alt="impact-burst-kit 4格过程预览"> | 页面上已有邻居时的全场震动 | `4.7s`<br>高 |
| [`glow-wake-sleep-panel`](#style-glow-wake-sleep-panel)<br><sub>所属卡：`spotlight-sweep-moves`</sub> | <img src="../assets/card-previews/glow-wake-sleep-panel.jpg" width="440" alt="glow-wake-sleep-panel 4格过程预览"> | 暗色调品牌片里介绍单个 UI 面板——有醒有睡的登场与谢幕 | `4.7s`<br>中低 |
| [`slide-spotlight-pan`](#style-slide-spotlight-pan)<br><sub>所属卡：`spotlight-sweep-moves`</sub> | <img src="../assets/card-previews/slide-spotlight-pan.jpg" width="440" alt="slide-spotlight-pan 4格过程预览"> | 横向巡礼宽面板/多列看板，逐段点亮功能区 | `4.4s`<br>中低 |
| [`corner-spotlight-reveal`](#style-corner-spotlight-reveal)<br><sub>所属卡：`spotlight-sweep-moves`</sub> | <img src="../assets/card-previews/corner-spotlight-reveal.jpg" width="440" alt="corner-spotlight-reveal 4格过程预览"> | 黑场开场点亮界面登场；段落间光转场 | `4.3s`<br>中低 |

<a id="card-assemble-then-type-flyin"></a>
<a id="style-assemble-then-type-flyin"></a>
### `assemble-then-type-flyin`

![assemble-then-type-flyin 4格过程预览](../assets/card-previews/assemble-then-type-flyin.jpg)

- **默认时长 / 能量**：`5.6s`（168f @ 30fps） · 中高（骨架段稀疏、文字段密集，能量单调上升到收尾）
- **画面怎么演**：空的暗底网格上，无文字的组件骨架先从四面八方飞入贴合；随后各处文字逐字从 3D 空间旋转着飞来落位，先大标题后小标注，全部落位后页面成形
- **什么时候选它**：页面/海报"自己长出来"的开场；排版类产品的能力展示；从骨架到成稿的两段式叙事
- **实战提示词示例**（可直接复制改字）：
  > 用 `assemble-then-type-flyin` 做一个 5.6 秒视觉包装：围绕「页面/海报自己长出来的开场；排版类产品的能力展示；从骨…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>assemble-then-type-flyin</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"assemble-then-type-flyin","style":"assemble-then-type-flyin","durationSeconds":5.6,"props":{"title":"你的产品主标题","subtitle":"页面/海报自己长出来的开场；排版类产品的能力展示；从骨架到成稿的两段式…","accentColor":"#285444"}}
```

- **时序参考**：约5.6s（168f@30fps）
- **导演意图**：把"页面生成"拆成两个语义清楚的阶段：先立骨架（框、卡片、分隔线、 色块，全部无字），再填文字。文字用逐字 3D 旋转落位，是因为骨架段 只有平面位移——两段的运动维度必须不同，否则观众读不出"这是第二步"。

</details>

<a id="card-aurora-bloom-bg-flip"></a>
<a id="style-aurora-bloom-bg-flip"></a>
### `aurora-bloom-bg-flip`

![aurora-bloom-bg-flip 4格过程预览](../assets/card-previews/aurora-bloom-bg-flip.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 由低到高（前 2/3 是酝酿，压暗那一瞬是全片重音）
- **画面怎么演**：浅灰底从底部升起紫橙柔焦 blob，随后整个底色在约 0.36s 内压暗到近黑、blob 压成余晖；文案同步 blur-out 换句 blur-in，换句间留空档不 cross-fade
- **什么时候选它**：叙事转折点（"多年以来…→一切都变了"）；品牌片从铺垫拉到重音的那一拍；深浅色系之间的段落切换
- **实战提示词示例**（可直接复制改字）：
  > 用 `aurora-bloom-bg-flip` 做一个 5.2 秒视觉包装：围绕「叙事转折点（多年以来…→一切都变了）；品牌片从铺垫拉到…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>aurora-bloom-bg-flip</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"aurora-bloom-bg-flip","style":"aurora-bloom-bg-flip","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"叙事转折点（多年以来…→一切都变了）；品牌片从铺垫拉到重音的那一拍；深…","accentColor":"#285444"}}
```

- **时序参考**：约5.2s（156f@30fps）
- **导演意图**：把"底色反转"当成重音符号用：前 56% 让极光慢慢升起、观众适应浅底， 然后用不到 0.4s 把整个画面压到近黑——这一下比任何缩放/闪白都更像 "翻页"。文案的换句必须卡在反转之后，且中间留空档，让观众先接住画面 变化再读新句。

</details>

<a id="card-brand-frame-snap"></a>
<a id="style-brand-frame-snap"></a>
### `brand-frame-snap`

![brand-frame-snap 4格过程预览](../assets/card-previews/brand-frame-snap.jpg)

- **默认时长 / 能量**：`4.7s`（140f @ 30fps） · 中（翻色瞬间高，其余时间是安静的包装层）
- **画面怎么演**：品牌色画框语法——一圈粗纯色画框先于内容长出包住全屏，录屏窗口落进框内；模式切换时整圈画框同帧硬翻色+窗内布局同帧换，一个 borderColor 干完章节导航/状态提示/品牌露出三件事
- **什么时候选它**：双模式/双章节产品片的全片包装层（蓝=模式A、绿=模式B 颜色编码）；真实录屏素材的品牌化包裹
- **实战提示词示例**（可直接复制改字）：
  > 用 `brand-frame-snap` 做一个 4.7 秒视觉包装：围绕「双模式/双章节产品片的全片包装层（蓝=模式A、绿=模式…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>brand-frame-snap</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"brand-frame-snap","style":"brand-frame-snap","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"双模式/双章节产品片的全片包装层（蓝=模式A、绿=模式B 颜色编码）；…","accentColor":"#285444"}}
```

- **时序参考**：单次翻色 ~4.7s（140f）；画框本身可全片驻场
- **导演意图**：真实录屏直接铺满屏没有品牌存在感，加 logo 水印又廉价。本卡用一圈 粗品牌色画框把录屏"装裱"起来：画框**先于内容出现**（先立画框再放 画，仪式感），之后画框颜色成为全片的语义编码——demo 里钴蓝=Design、 橘红=Dev Mode（原片是蓝/绿；关键是色相对冲 + 明度差）。章节切换时整圈画框一帧内硬翻色，无渐变，颜色硬切就是"换挡" 声效的视觉等价物；窗内布局同帧 A→B、角标与徽标同步换字，三处同帧 共振把"模式切换"砸实。与 theme-switch-moves 分工：那换的是 UI 本体 肤色（有扫过边界），本卡换的是"画框"这个包装层（同帧无边界）， 语义是模式/章节切换不是主题切换。

</details>

<a id="card-fui-hud-moves"></a>
<a id="style-reticle-lock-on"></a>
### `fui-hud-moves`

![reticle-lock-on 4格过程预览](../assets/card-previews/reticle-lock-on.jpg)

- **默认时长 / 能量**：`3.0s`（90f @ 30fps） · 中高（咬合帧是打击点）
- **画面怎么演**：FUI/HUD 准星咬合——reticle-lock-on 四个 L 形角标组成的取景框从画外飞入、超调回弹后咬合锁定目标
- **什么时候选它**：目标点名；踩音效重拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `reticle-lock-on` 做一个 3.0 秒视觉包装：围绕「目标点名；踩音效重拍」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>reticle-lock-on</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"fui-hud-moves","style":"reticle-lock-on","durationSeconds":3,"props":{"title":"你的产品主标题","subtitle":"目标点名；踩音效重拍","accentColor":"#285444"}}
```

- **时序参考**：2–3s（demo 90f）
- **导演意图**：科幻虚构界面（Jarvis/Territory）里可中性化的母题：运动中的捕获。 四个 L 形角标从画外冲入、超调回弹、"咔"地咬合到目标元素四角+弹标签 ——与 freeze-annotate 分工：那卡冻结画面标注，本卡在流动中点名。

</details>

<a id="card-glow-flyline-moves"></a>
### `glow-flyline-moves`（含 3 个变体样式）

- **家族共性**：暗场光斑与飞线三式——glow-orb-ambient 光斑底噪、flyline-arc 飞线连接、orb-flyline-relay 同帧共振组合
- **适用场景**：全片唯一暗场段落的氛围与数据叙事：铺底噪用 A、讲数据流向用 B、要背景给前景搭腔用 C；Linear 官网味 · **能量**：A 低（底噪级）/ B 中 / C 中高

<a id="style-glow-orb-ambient"></a>
#### 变体 `glow-orb-ambient`

![glow-orb-ambient 4格过程预览](../assets/card-previews/glow-orb-ambient.jpg)

- **默认时长**：`5.7s`（170f @ 30fps）
- **动作亮点**：三团 500-700px radial 光斑 + blur(100px)，双正弦漂移；卡缘辉光按光斑距离 [180,720]px→[1,0] 加权取 max 驱动
- **优先场景**：暗场段落铺底；卡呼吸感
- **实战提示词示例**：
  > 用 `glow-orb-ambient` 做一个 5.7 秒视觉包装：围绕「暗场段落铺底；卡呼吸感」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>glow-orb-ambient</code> JSON 片段</summary>

```json
{"card":"glow-flyline-moves","style":"glow-orb-ambient","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"暗场段落铺底；卡呼吸感","accentColor":"#285444"}}
```

</details>

<a id="style-flyline-arc"></a>
#### 变体 `flyline-arc`

![flyline-arc 4格过程预览](../assets/card-previews/flyline-arc.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：手写 bezier 100 段采样，22f out-cubic 生长；光头条件挂载领跑，段 opacity 按离头距离渐隐；落点描边脉冲，可接力
- **优先场景**：数据流向/指标关联；dashboard 叙事
- **实战提示词示例**：
  > 用 `flyline-arc` 做一个 4.7 秒视觉包装：围绕「数据流向/指标关联；dashboard 叙事」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>flyline-arc</code> JSON 片段</summary>

```json
{"card":"glow-flyline-moves","style":"flyline-arc","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"数据流向/指标关联；dashboard 叙事","accentColor":"#285444"}}
```

</details>

<a id="style-orb-flyline-relay"></a>
#### 变体 `orb-flyline-relay`

![orb-flyline-relay 4格过程预览](../assets/card-previews/orb-flyline-relay.jpg)

- **默认时长**：`5.5s`（165f @ 30fps）
- **动作亮点**：A+B 焊接：光斑 surge 与卡脉冲共用落点帧，涨亮 1+1.6×surge、5f 起升 15f 消散
- **优先场景**：暗场高光段；三卡接力收束
- **实战提示词示例**：
  > 用 `orb-flyline-relay` 做一个 5.5 秒视觉包装：围绕「暗场高光段；三卡接力收束」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>orb-flyline-relay</code> JSON 片段</summary>

```json
{"card":"glow-flyline-moves","style":"orb-flyline-relay","durationSeconds":5.5,"props":{"title":"你的产品主标题","subtitle":"暗场高光段；三卡接力收束","accentColor":"#285444"}}
```

</details>

<a id="card-icon-performance-moves"></a>
<a id="style-attention-bounce"></a>
### `icon-performance-moves`

![attention-bounce 4格过程预览](../assets/card-previews/attention-bounce.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 蓄势引入
- **画面怎么演**：图标表演——attention-bounce 求关注弹跳（图标连跳递增+落地压扁+镜头被吸引）
- **什么时候选它**：新功能引出："看我"→镜头看它→它开面板
- **实战提示词示例**（可直接复制改字）：
  > 用 `attention-bounce` 做一个 5.2 秒视觉包装：围绕「新功能引出：看我→镜头看它→它开面板」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>attention-bounce</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"icon-performance-moves","style":"attention-bounce","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"新功能引出：看我→镜头看它→它开面板","accentColor":"#285444"}}
```

- **时序参考**：156f（5.2s）
- **导演意图**：库内图标动画品类首批入库：icon 是镜头怼着拍的表演者，不是 UI 角落的 微交互。attention-bounce 是 macOS Dock 语汇——Dock 里的 video-shotcraft app 图标原地连跳 4 次一次比一次高（0.35→1.2 倍 icon 高），每次落地压扁 （末跳宽 1.2x 高 0.8x）+涟漪溅点，邻居图标逐渐失焦、跳最高那下镜头向它 轻推 8%（被吸引），落定后弹开「New in Shotcraft」功能面板——把"用户注意力" 剪进叙事。

</details>

<a id="card-impact-feedback"></a>
### `impact-feedback`（含 2 个变体样式）

- **家族共性**：命中反馈两式——hit-counter 连招计数（顿帧+伤害数字+combo 跳字）、anime-impact 动漫打击帧（负片+集中线+色散）
- **适用场景**：元素落位/撞击的"命中一瞬"——给砸入、撞停加游戏级手感；按强度阶梯选式 · **能量**：高（瞬时冲击）

<a id="style-hit-counter"></a>
#### 变体 `hit-counter`

![hit-counter 4格过程预览](../assets/card-previews/hit-counter.jpg)

- **默认时长**：`5.9s`（176f @ 30fps）
- **动作亮点**：三卡接连砸入，每命中 = 顿帧 2f + 伤害数字上浮 + ×N 计数跳字逐次加码
- **优先场景**：功能点连打段--"功能很多"用连招讲；游戏化语言浓
- **实战提示词示例**：
  > 用 `hit-counter` 做一个 5.9 秒视觉包装：围绕「功能点连打段--功能很多用连招讲；游戏化语言浓」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>hit-counter</code> JSON 片段</summary>

```json
{"card":"impact-feedback","style":"hit-counter","durationSeconds":5.9,"props":{"title":"你的产品主标题","subtitle":"功能点连打段--功能很多用连招讲；游戏化语言浓","accentColor":"#285444"}}
```

</details>

<a id="style-anime-impact"></a>
#### 变体 `anime-impact`

![anime-impact 4格过程预览](../assets/card-previews/anime-impact.jpg)

- **默认时长**：`4.0s`（120f @ 30fps）
- **动作亮点**：crash-zoom 撞停的 3f 整幅负片反色 + 放射集中线 + 红青色散，第 4f 全撤
- **优先场景**：全片唯一高潮的那一拳；强调级封顶
- **实战提示词示例**：
  > 用 `anime-impact` 做一个 4.0 秒视觉包装：围绕「全片唯一高潮的那一拳；强调级封顶」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>anime-impact</code> JSON 片段</summary>

```json
{"card":"impact-feedback","style":"anime-impact","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"全片唯一高潮的那一拳；强调级封顶","accentColor":"#285444"}}
```

</details>

<a id="card-light-play-moves"></a>
### `light-play-moves`（含 2 个变体样式）

- **家族共性**：光效两式——spotlight-sweep 聚光扫字、sheen 单点扫光
- **适用场景**：把光当另一种笔触（扫/擦）：暗场标题揭示（A）、主角卡加冕（B） · **能量**：A 中 / B 低

<a id="style-spotlight-sweep"></a>
#### 变体 `spotlight-sweep`

![spotlight-sweep 4格过程预览](../assets/card-previews/spotlight-sweep.jpg)

- **默认时长**：`5.7s`（170f @ 30fps）
- **动作亮点**：双层同文本：暗版 0.07 常驻，亮版 radial mask 随光斑走，锥形光摆两个来回后全亮定格
- **优先场景**：暗场大标题揭示开场
- **实战提示词示例**：
  > 用 `spotlight-sweep` 做一个 5.7 秒视觉包装：围绕「暗场大标题揭示开场」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>spotlight-sweep</code> JSON 片段</summary>

```json
{"card":"light-play-moves","style":"spotlight-sweep","durationSeconds":5.7,"props":{"title":"你的产品主标题","subtitle":"暗场大标题揭示开场","accentColor":"#285444"}}
```

</details>

<a id="style-sheen-sweep"></a>
#### 变体 `sheen-sweep`

![sheen-sweep 4格过程预览](../assets/card-previews/sheen-sweep.jpg)

- **默认时长**：`5.0s`（150f @ 30fps）
- **动作亮点**：深墨卡上 45° 高光带 translateX 扫一次，overflow hidden 圆角裁剪
- **优先场景**：主角卡静止段的一次加冕
- **实战提示词示例**：
  > 用 `sheen-sweep` 做一个 5.0 秒视觉包装：围绕「主角卡静止段的一次加冕」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>sheen-sweep</code> JSON 片段</summary>

```json
{"card":"light-play-moves","style":"sheen-sweep","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"主角卡静止段的一次加冕","accentColor":"#285444"}}
```

</details>

<a id="card-radial-ripple-phone-chips"></a>
<a id="style-radial-ripple-phone-chips"></a>
### `radial-ripple-phone-chips`

![radial-ripple-phone-chips 4格过程预览](../assets/card-previews/radial-ripple-phone-chips.jpg)

- **默认时长 / 能量**：`5.6s`（168f @ 30fps） · 低（安静、有呼吸感，靠同心圆的持续起伏撑住不冷场）
- **画面怎么演**：暖沙底四层同心圆错相呼吸如水波，中央手机 mockup 屏内 feed 自动缓滚，两侧白色 chip 先后 spring pop 入场并悬浮
- **什么时候选它**：移动端产品的"这就是它"定格镜头；功能点分列两侧的介绍段；片头/片尾的产品全景
- **实战提示词示例**（可直接复制改字）：
  > 用 `radial-ripple-phone-chips` 做一个 5.6 秒视觉包装：围绕「移动端产品的这就是它定格镜头；功能点分列两侧的介绍段；…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>radial-ripple-phone-chips</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"radial-ripple-phone-chips","style":"radial-ripple-phone-chips","durationSeconds":5.6,"props":{"title":"你的产品主标题","subtitle":"移动端产品的这就是它定格镜头；功能点分列两侧的介绍段；片头/片尾的产品…","accentColor":"#285444"}}
```

- **时序参考**：约5.6s（168f@30fps）
- **导演意图**：用最少的动作把手机放在画面正中并让它"活着"：同心圆负责氛围呼吸， 屏内自动滚屏负责证明"里面有内容在跑"，两侧 chip 负责点出功能名。 三层动作各自极慢，叠起来才不会显得静止——这是产品定格镜头的标准配法。

</details>

<a id="card-riso-print-hits"></a>
<a id="style-misregistration-hit"></a>
### `riso-print-hits`

![misregistration-hit 4格过程预览](../assets/card-previews/misregistration-hit.jpg)

- **默认时长 / 能量**：`4.0s`（120f @ 30fps） · 高
- **画面怎么演**：套印错位冲击帧——riso-misregistration-hit 单发：标题撞停瞬间裂成双色 riso 印版，抖两下"啪"地套准
- **什么时候选它**：全片 1-2 次的命中盖章；标题/大字的到位一瞬
- **实战提示词示例**（可直接复制改字）：
  > 用 `misregistration-hit` 做一个 4.0 秒视觉包装：围绕「全片 1-2 次的命中盖章；标题/大字的到位一瞬」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>misregistration-hit</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"riso-print-hits","style":"misregistration-hit","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"全片 1-2 次的命中盖章；标题/大字的到位一瞬","accentColor":"#285444"}}
```

- **时序参考**：4s（120f，单发）
- **导演意图**：RGB 色散故障闪（impact-feedback C 式的一部分）是荧光屏语言，与纸墨 调性相克。这张卡给出印刷版平替：元素裂成两份单色 riso 印版（demo：荧光粉 × 蓝； multiply 油墨感而非 screen 荧光感，两版套准时叠成深色墨）， 像 risograph 没对准版，抖几下 "啪"地套准——同样的冲击力，介质想象完全换成纸上油墨。单发： 撞停瞬间裂版、震荡衰减、硬切套准，给一次命中盖章。demo 是一张 video-shotcraft 的 双色 riso 宣传海报（「CRAFT IT / LOUD.」+ 三栏卖点，圆章中心是单色版镜刻标志）。

</details>

<a id="card-scan-bracket-sweep"></a>
<a id="style-scan-bracket-sweep"></a>
### `scan-bracket-sweep`

![scan-bracket-sweep 4格过程预览](../assets/card-previews/scan-bracket-sweep.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中低（机械、克制，节奏全在往复扫掠的呼吸上）
- **画面怎么演**：文档弹到中央，四角落下 L 形取景括号，一条扫描光带拖着渐变尾迹在文档上往复扫 5 趟——文档全程静止，只有光在读它
- **什么时候选它**："正在解析/校验这份内容"的过程镜头；文档类产品的能力演示；上传→分析链路的中段
- **实战提示词示例**（可直接复制改字）：
  > 用 `scan-bracket-sweep` 做一个 5.0 秒视觉包装：围绕「正在解析/校验这份内容的过程镜头；文档类产品的能力演示…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>scan-bracket-sweep</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"scan-bracket-sweep","style":"scan-bracket-sweep","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"正在解析/校验这份内容的过程镜头；文档类产品的能力演示；上传→分析链路…","accentColor":"#285444"}}
```

- **时序参考**：约5.0s（150f@30fps）
- **导演意图**：让观众看懂"这份东西正在被机器逐行读过"。取景括号先把目标框住（宣布检查 对象），扫描光带再往复走完全篇（宣布检查过程）。命门是**文档本身完全静止**： 一旦文档也在动，观众就分不清是"被检查"还是"在加载"。

</details>

<a id="card-scanline-annotate-focus"></a>
<a id="style-scanline-annotate-focus"></a>
### `scanline-annotate-focus`

![scanline-annotate-focus 4格过程预览](../assets/card-previews/scanline-annotate-focus.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中（机械冷静，节奏由扫描线匀速推动，标注是节拍点）
- **画面怎么演**：一条扫描线自上而下匀速掠过已存在的页面，越过哪块区块的下缘，哪块就被四角取景框从外扩处弹簧收拢对准（一次过冲），随后贴出一枚逐字打出的机器标签，顶部状态行同步计数 00/06→06/06
- **什么时候选它**："AI 正在读你的页面/品牌"的分析镜头；设计系统/品牌规范的拆解介绍；产品能力的自我说明段
- **实战提示词示例**（可直接复制改字）：
  > 用 `scanline-annotate-focus` 做一个 5.0 秒视觉包装：围绕「AI 正在读你的页面/品牌的分析镜头；设计系统/品牌规…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>scanline-annotate-focus</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"scanline-annotate-focus","style":"scanline-annotate-focus","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"AI 正在读你的页面/品牌的分析镜头；设计系统/品牌规范的拆解介绍；产…","accentColor":"#285444"}}
```

- **时序参考**：约5s（150f@30fps）
- **导演意图**：把"分析"这件抽象事做成可见的因果链：扫描线走到哪，那块就被框住、被 命名。观众读的是"机器的视线"，所以扫描线必须匀速、标注必须严格滞后于 扫描线过境——**先扫到再弹框**，顺序一旦错乱就变成了预先编排的动画。

</details>

<a id="card-scanline-assemble-flyin"></a>
<a id="style-scanline-assemble-flyin"></a>
### `scanline-assemble-flyin`

![scanline-assemble-flyin 4格过程预览](../assets/card-previews/scanline-assemble-flyin.jpg)

- **默认时长 / 能量**：`5.2s`（156f @ 30fps） · 中高（扫描线是稳的，但每次组件飞入都是一个爆点，密度递进）
- **画面怎么演**：页面开场是一张只有网格与虚线槽位的蓝图画板，一条亮扫描线自上而下掠过；扫到每个槽位，该处组件就从画外飞入过冲贴合，带方向性残影模糊与落位咬合角标——扫完整页恰好装配完成
- **什么时候选它**："页面自己生成"的开场；AI 建站/自动排版类产品的核心演示；从空白到成品的能力叙事
- **实战提示词示例**（可直接复制改字）：
  > 用 `scanline-assemble-flyin` 做一个 5.2 秒视觉包装：围绕「页面自己生成的开场；AI 建站/自动排版类产品的核心演…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>scanline-assemble-flyin</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"scanline-assemble-flyin","style":"scanline-assemble-flyin","durationSeconds":5.2,"props":{"title":"你的产品主标题","subtitle":"页面自己生成的开场；AI 建站/自动排版类产品的核心演示；从空白到成品…","accentColor":"#285444"}}
```

- **时序参考**：约5.2s（156f@30fps）
- **导演意图**：让"页面被生成"这件事有一个可信的施工顺序：扫描线是施工进度条， 组件从画外飞进来贴合是施工动作。关键是**扫完那一刻恰好装完最后一块** ——扫描线提前收工或组件拖尾都会让"扫描驱动装配"的因果关系散掉。

</details>

<a id="card-slam-entrance-moves"></a>
### `slam-entrance-moves`（含 3 个变体样式）

- **家族共性**：高能砸入三式——kanada-perspective-snap 金田透视急停、score-slam 比分砸落、impact-burst-kit 落点冲击套件（波及邻卡）
- **适用场景**：主角卡/KPI 卡的重拳入场；impact-feedback 管落位后的反馈，本卡管入场本身就是冲击 · **能量**：高

<a id="style-kanada-perspective-snap"></a>
#### 变体 `kanada-perspective-snap`

![kanada-perspective-snap 4格过程预览](../assets/card-previews/kanada-perspective-snap.jpg)

- **默认时长**：`4.0s`（120f @ 30fps）
- **动作亮点**：perspective 300→1500px + rotate3d 58°→0 + scale 1.7→1 甩入 18f，末 4f 过冲 +5° 弹平，长斜影收正
- **优先场景**：单卡潇洒亮相；调性偏动漫/轻快
- **实战提示词示例**：
  > 用 `kanada-perspective-snap` 做一个 4.0 秒视觉包装：围绕「单卡潇洒亮相；调性偏动漫/轻快」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>kanada-perspective-snap</code> JSON 片段</summary>

```json
{"card":"slam-entrance-moves","style":"kanada-perspective-snap","durationSeconds":4,"props":{"title":"你的产品主标题","subtitle":"单卡潇洒亮相；调性偏动漫/轻快","accentColor":"#285444"}}
```

</details>

<a id="style-score-slam"></a>
#### 变体 `score-slam`

![score-slam 4格过程预览](../assets/card-previews/score-slam.jpg)

- **默认时长**：`4.5s`（135f @ 30fps）
- **动作亮点**：卡从 scale 2.5/rotate 5° 六帧 Easing.in(quad) 砸落，落点帧圆环扩散+尘点飞散+震屏同帧
- **优先场景**：KPI/比分类重磅数字登场
- **实战提示词示例**：
  > 用 `score-slam` 做一个 4.5 秒视觉包装：围绕「KPI/比分类重磅数字登场」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>score-slam</code> JSON 片段</summary>

```json
{"card":"slam-entrance-moves","style":"score-slam","durationSeconds":4.5,"props":{"title":"你的产品主标题","subtitle":"KPI/比分类重磅数字登场","accentColor":"#285444"}}
```

</details>

<a id="style-impact-burst-kit"></a>
#### 变体 `impact-burst-kit`

![impact-burst-kit 4格过程预览](../assets/card-previews/impact-burst-kit.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：B 三件套 + 冲击波前沿按半径-距离精算扫过邻卡帧，邻卡外推 30px + rotate ±3° 阻尼弹回
- **优先场景**：页面上已有邻居时的"全场震动"
- **实战提示词示例**：
  > 用 `impact-burst-kit` 做一个 4.7 秒视觉包装：围绕「页面上已有邻居时的全场震动」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>impact-burst-kit</code> JSON 片段</summary>

```json
{"card":"slam-entrance-moves","style":"impact-burst-kit","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"页面上已有邻居时的全场震动","accentColor":"#285444"}}
```

</details>

<a id="card-spotlight-sweep-moves"></a>
### `spotlight-sweep-moves`（含 3 个变体样式）

- **家族共性**：暗场聚光显影三式——A 醒睡扫过（光到即亮光走即暗）、B 贴边泛光横摇（紫光贴 UI 边缘渗入+聚光匀速右移）、C 角落匀速显影（径向聚光从角落匀速扩张点亮全屏）；黑场里"光即叙事"的 UI 展示
- **适用场景**：暗色调品牌片里逐个介绍 UI 面板/功能区；黑场开场把界面"点亮"登场；段落间光转场 · **能量**：中低（克制、神秘感，爆点在"亮起"瞬间）

<a id="style-glow-wake-sleep-panel"></a>
#### 变体 `glow-wake-sleep-panel`

![glow-wake-sleep-panel 4格过程预览](../assets/card-previews/glow-wake-sleep-panel.jpg)

- **默认时长**：`4.7s`（140f @ 30fps）
- **动作亮点**：醒睡扫过：radial 显影罩跟随光头从左向右匀速移动，贴顶边紫色光线三层辉光同行，经过 logo 描光、到右缘点亮竖直残光，尾段面板沉回黑暗
- **优先场景**：暗色调品牌片里介绍单个 UI 面板——有醒有睡的登场与谢幕
- **实战提示词示例**：
  > 用 `glow-wake-sleep-panel` 做一个 4.7 秒视觉包装：围绕「暗色调品牌片里介绍单个 UI 面板——有醒有睡的登场与…」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>glow-wake-sleep-panel</code> JSON 片段</summary>

```json
{"card":"spotlight-sweep-moves","style":"glow-wake-sleep-panel","durationSeconds":4.7,"props":{"title":"你的产品主标题","subtitle":"暗色调品牌片里介绍单个 UI 面板——有醒有睡的登场与谢幕","accentColor":"#285444"}}
```

</details>

<a id="style-slide-spotlight-pan"></a>
#### 变体 `slide-spotlight-pan`

![slide-spotlight-pan 4格过程预览](../assets/card-previews/slide-spotlight-pan.jpg)

- **默认时长**：`4.4s`（132f @ 30fps）
- **动作亮点**：贴边泛光横摇：光线先绕左上角竖缘、转角后沿顶边横走，紫光晕染渗入 UI 顶部内侧；聚光头匀速右移显影 + 面板匀速左滑＝相机右摇感
- **优先场景**：横向巡礼宽面板/多列看板，逐段点亮功能区
- **实战提示词示例**：
  > 用 `slide-spotlight-pan` 做一个 4.4 秒视觉包装：围绕「横向巡礼宽面板/多列看板，逐段点亮功能区」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>slide-spotlight-pan</code> JSON 片段</summary>

```json
{"card":"spotlight-sweep-moves","style":"slide-spotlight-pan","durationSeconds":4.4,"props":{"title":"你的产品主标题","subtitle":"横向巡礼宽面板/多列看板，逐段点亮功能区","accentColor":"#285444"}}
```

</details>

<a id="style-corner-spotlight-reveal"></a>
#### 变体 `corner-spotlight-reveal`

![corner-spotlight-reveal 4格过程预览](../assets/card-previews/corner-spotlight-reveal.jpg)

- **默认时长**：`4.3s`（130f @ 30fps）
- **动作亮点**：角落匀速显影：左上角径向聚光半径严格 linear 扩张，照到显影照不到沉黑，最终全屏亮起——光即转场
- **优先场景**：黑场开场点亮界面登场；段落间光转场
- **实战提示词示例**：
  > 用 `corner-spotlight-reveal` 做一个 4.3 秒视觉包装：围绕「黑场开场点亮界面登场；段落间光转场」，给核心页面/卡片加上光影或品牌画框强化层次。

<details>
<summary>展开 <code>corner-spotlight-reveal</code> JSON 片段</summary>

```json
{"card":"spotlight-sweep-moves","style":"corner-spotlight-reveal","durationSeconds":4.3,"props":{"title":"你的产品主标题","subtitle":"黑场开场点亮界面登场；段落间光转场","accentColor":"#285444"}}
```

</details>

[↑ 返回目录](#10-大功能分类直达)

---

<a id="outro"></a>
## Outro（发布会收场）

> 收束全片，把界面要素、颗粒或对话框坍缩成简洁有力的品牌 Logo 与 CTA 落版。（共 **6 张卡 / 7 个样式**）

### outro 一眼视觉选型表

| 动效样式（点击看提示词） | 四格过程预览（起势 → 展开 → 高潮 → 落定） | 画面定位与适用场景 | 时长 · 能量 |
|---|---|---|:---:|
| [`grain-dissolve`](#style-grain-dissolve) | <img src="../assets/card-previews/grain-dissolve.jpg" width="440" alt="grain-dissolve 4格过程预览"> | 收尾XX. Now Live式上线宣告；长句信息压缩成品牌短标的能量聚合拍 | `2.0s`<br>中高 |
| [`logo-shrink-wordmark-lockup`](#style-logo-shrink-wordmark-lockup) | <img src="../assets/card-previews/logo-shrink-wordmark-lockup.jpg" width="440" alt="logo-shrink-wordmark-lockup 4格过程预览"> | 片尾品牌定妆：从满屏图形能量收束到图标+字标+标语的标准 lockup | `4.4s`<br>中 |
| [`neon-triple-marquee`](#style-neon-triple-marquee) | <img src="../assets/card-previews/neon-triple-marquee.jpg" width="440" alt="neon-triple-marquee 4格过程预览"> | 片尾主题词复读机段落；三连词口号的余韵拍法；音乐段无旁白铺陈 | `5.0s`<br>中高 |
| [`outro-group-photo-launch`](#style-outro-group-photo-launch) | <img src="../assets/card-previews/outro-group-photo-launch.jpg" width="440" alt="outro-group-photo-launch 4格过程预览"> | **暖纸底 · 全员碎片合影收场**<br>全片出现过的页面/卡片轻盈飘浮绕边，正中定格主 Logo 与 Slogan | `4.8s`<br>峰值 |
| [`ui-strip-away-outro`](#style-ui-strip-away-outro) | <img src="../assets/card-previews/ui-strip-away-outro.jpg" width="440" alt="ui-strip-away-outro 4格过程预览"> | 发布/完成语义的 outro；想讲一键之后一切复杂性消失的产品收尾 | `4.8s`<br>中 |
| [`icon-flip-bloom`](#style-icon-flip-bloom)<br><sub>所属卡：`ui-to-brand-morph`</sub> | <img src="../assets/card-previews/icon-flip-bloom.jpg" width="440" alt="icon-flip-bloom 4格过程预览"> | 单图标产品；图标与 logo 形态差异大、需要翻过去变身的魔术感 | `4.3s`<br>中高 |
| [`input-morph-assemble`](#style-input-morph-assemble)<br><sub>所属卡：`ui-to-brand-morph`</sub> | <img src="../assets/card-previews/input-morph-assemble.jpg" width="440" alt="input-morph-assemble 4格过程预览"> | 输入框/卡片等矩形 UI 是全片主角的片子；logo 可拆解为几何图元组合 | `5.6s`<br>中高 |

<a id="card-grain-dissolve"></a>
<a id="style-grain-dissolve"></a>
### `grain-dissolve`

![grain-dissolve 4格过程预览](../assets/card-previews/grain-dissolve.jpg)

- **默认时长 / 能量**：`2.0s`（60f @ 30fps） · 中高（短促、一次性的能量脉冲，天然的 outro 卡点）
- **画面怎么演**：整行字爆裂成沸腾颗粒噪点并浮现斜纹选区框，噪点云急速凝聚成更大号发光短字标，位移衰减归零定格
- **什么时候选它**：收尾"XX. Now Live"式上线宣告；长句信息压缩成品牌短标的能量聚合拍
- **实战提示词示例**（可直接复制改字）：
  > 用 `grain-dissolve` 做一个 2.0 秒收场落版：用于「收尾XX. Now Live式上线宣告；长句信息压缩成…」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。

<details>
<summary>展开 <code>grain-dissolve</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"grain-dissolve","style":"grain-dissolve","durationSeconds":2,"props":{"title":"你的产品主标题","subtitle":"收尾XX. Now Live式上线宣告；长句信息压缩成品牌短标的能量聚…","accentColor":"#285444"}}
```

- **时序参考**：约 2.0s（60f@30fps；砂化 0.26–0.56s · 凝聚 1.2–1.42s · 凝固回落收尾）
- **导演意图**：把"一句话浓缩成一个词"拍成物理事件：句子先失稳沸腾成颗粒（信息解体），选区框暗示"正在选中提取"，然后所有颗粒能量向中心坍缩成更大更亮的短字标——观众读到的是"这一切归结为它"。

</details>

<a id="card-logo-shrink-wordmark-lockup"></a>
<a id="style-logo-shrink-wordmark-lockup"></a>
### `logo-shrink-wordmark-lockup`

![logo-shrink-wordmark-lockup 4格过程预览](../assets/card-previews/logo-shrink-wordmark-lockup.jpg)

- **默认时长 / 能量**：`4.4s`（132f @ 30fps） · 中（收束段有冲击力，整体是沉稳的落定节奏）
- **画面怎么演**：霓虹切口大环快速收束成中央实心小白 O、过冲刹车时换成 video-shotcraft 标志，图标左移让位，字标字母逐个滑入完成 lockup，强调色标语收尾
- **什么时候选它**：片尾品牌定妆：从满屏图形能量收束到"图标+字标+标语"的标准 lockup
- **实战提示词示例**（可直接复制改字）：
  > 用 `logo-shrink-wordmark-lockup` 做一个 4.4 秒收场落版：用于「片尾品牌定妆：从满屏图形能量收束到图标+字标+标语的标…」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。

<details>
<summary>展开 <code>logo-shrink-wordmark-lockup</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"logo-shrink-wordmark-lockup","style":"logo-shrink-wordmark-lockup","durationSeconds":4.4,"props":{"title":"你的产品主标题","subtitle":"片尾品牌定妆：从满屏图形能量收束到图标+字标+标语的标准 lockup","accentColor":"#285444"}}
```

- **时序参考**：约 4.4s（132f@30fps；收束 0.1–1.2s · 让位 1.5–2.1s · 字母 2–2.7s · 标语 3.2–3.7s）
- **导演意图**：片尾的"盖章"动作：满屏的霓虹大环携能量坍缩成一枚小图标，愈合缺口、转为纯白（从演出态到标准态），然后按品牌 lockup 的规范一步步落位——图标让位、字标进场、标语押尾。观众看到的是品牌从动态里"站定"。

</details>

<a id="card-neon-triple-marquee"></a>
<a id="style-neon-triple-marquee"></a>
### `neon-triple-marquee`

![neon-triple-marquee 4格过程预览](../assets/card-previews/neon-triple-marquee.jpg)

- **默认时长 / 能量**：`5.0s`（150f @ 30fps） · 中高（持续流动 + 逐行脉冲，无瞬时冲击）
- **画面怎么演**：三行对向霓虹跑马灯 recap——三连词空心霓虹灯管巨字上中下排满一面斜拍的砖墙，奇偶行反向匀速无限横滚，三行按 1/3 相位轮流点亮，结尾逐行断电
- **什么时候选它**：片尾主题词复读机段落；三连词口号的"余韵"拍法；音乐段无旁白铺陈
- **实战提示词示例**（可直接复制改字）：
  > 用 `neon-triple-marquee` 做一个 5.0 秒收场落版：用于「片尾主题词复读机段落；三连词口号的余韵拍法；音乐段无旁…」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。

<details>
<summary>展开 <code>neon-triple-marquee</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"neon-triple-marquee","style":"neon-triple-marquee","durationSeconds":5,"props":{"title":"你的产品主标题","subtitle":"片尾主题词复读机段落；三连词口号的余韵拍法；音乐段无旁白铺陈","accentColor":"#285444"}}
```

- **时序参考**：4–5s（demo 150f：18f 逐行点火上电 + 循环体 + 18f 逐行断电 + 8f 熄灯 hold）
- **导演意图**：一行 marquee 只是网页装饰；三行叠起来、奇偶反向、再让亮度按相位轮流 走，就成了"主题词在观众眼前列队巡游"。命门是**明暗轮唱**：任一时刻 只有一行是霓虹主角，其余压暗成细描边背景——三行全亮是灯牌事故， 轮流亮才是 recap。反向对滚制造"包围感"：上下行向右、中行向左， 视线被夹在中间，词从两侧源源不断流过，读作"这三个词说不完"。

</details>

<a id="card-outro-group-photo-launch"></a>
<a id="style-outro-group-photo-launch"></a>
### `outro-group-photo-launch`

![outro-group-photo-launch 4格过程预览](../assets/card-previews/outro-group-photo-launch.jpg)

- **默认时长 / 能量**：`4.8s`（145f @ 30fps） · 峰值（全片最高点）
- **画面怎么演**：全片元素从四面八方飞来围住字标合影，crane 落机位+舞台光+金尘做成发布会收场
- **什么时候选它**：outro/品牌收尾；多功能产品的"全家福"式终镜
- **推荐接棒下一镜**：`片尾定格收束`
- **实战提示词示例**（可直接复制改字）：
  > 用 outro-group-photo-launch 做一个 4.8 秒发布会式收场：过往镜头里的产品卡片环绕四周作为纪念底框，正中压印 Logo 与网站域名并静止 hold 住收尾。

<details>
<summary>展开 <code>outro-group-photo-launch</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"outro-group-photo-launch","style":"outro-group-photo-launch","durationSeconds":4.8,"props":{"title":"Video Shotcraft","subtitle":"PROMPT → SCRIPT → FILM","accentColor":"#285444"}}
```

- **时序参考**：约 4.8s（145f）
- **导演意图**：把看过的每个功能各抽一个代表元素叫回来合影，字标压轴登场——观众离场前最后记住的是"这些东西属于同一个产品"。规格必须是发布会级：能量推到全片最高。

</details>

<a id="card-ui-strip-away-outro"></a>
<a id="style-ui-strip-away-outro"></a>
### `ui-strip-away-outro`

![ui-strip-away-outro 4格过程预览](../assets/card-previews/ui-strip-away-outro.jpg)

- **默认时长 / 能量**：`4.8s`（144f @ 30fps） · 中（前段安静操作，中段持续退场，无瞬时冲击）
- **画面怎么演**：减法式收尾——点击 Publish 后整个编辑器 UI 从外围到中心层层错峰蒸发，黑场上只剩那颗按钮滑到屏心放大，按钮再淡出交棒字标定版
- **什么时候选它**："发布/完成"语义的 outro；想讲"一键之后一切复杂性消失"的产品收尾
- **实战提示词示例**（可直接复制改字）：
  > 用 `ui-strip-away-outro` 做一个 4.8 秒收场落版：用于「发布/完成语义的 outro；想讲一键之后一切复杂性消…」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。

<details>
<summary>展开 <code>ui-strip-away-outro</code> JSON 片段与底层节奏参数</summary>

```json
{"card":"ui-strip-away-outro","style":"ui-strip-away-outro","durationSeconds":4.8,"props":{"title":"你的产品主标题","subtitle":"发布/完成语义的 outro；想讲一键之后一切复杂性消失的产品收尾","accentColor":"#285444"}}
```

- **时序参考**：~4.8s（144f：光标就位 34f → 蒸发 ~40f → 按钮独占 → 字标接棒 → 字标 hold ≥1s）
- **导演意图**：库内收尾全是"加法"：outro-group-photo-launch 元素飞来合影，logo sting 是定住再彩蛋。本卡是唯一的"减法"路线——点击引爆全 UI 退场， 黑场只留语义焦点（那颗被点的按钮），把"发布 = 复杂性归零"翻译成 动效叙事。命门有二：**蒸发要有秩序**——从外围到中心每 4f 一层、 每层带方向性位移（各自往画外散），乱序或同帧齐灭读作断电故障； **按钮是唯一幸存者且必须迁移**——蒸发期间从工具条角落滑到屏心 放大 1.5 倍、白晕随黑场增强，完成从"UI 控件"到"仪式主角"的升格， 最后淡出把黑场交给字标。

</details>

<a id="card-ui-to-brand-morph"></a>
### `ui-to-brand-morph`（含 2 个变体样式）

- **家族共性**：UI 变品牌两式——icon-flip-bloom 图标 Y 轴翻扁成竖线、从竖线撑开成品牌标志（琥珀斜切随后划入）+ wordmark 逐字落定，与 input-morph-assemble 输入框收缩成取景框竖笔、三块图元落进构造槽位拼成完整标志
- **适用场景**：品牌收尾/outro 前最后一拍；"你每天用的那个 UI 就是这个品牌"的视觉论证 · **能量**：中高（收尾点睛，一次完整变形讲完）

<a id="style-icon-flip-bloom"></a>
#### 变体 `icon-flip-bloom`

![icon-flip-bloom 4格过程预览](../assets/card-previews/icon-flip-bloom.jpg)

- **默认时长**：`4.3s`（130f @ 30fps）
- **动作亮点**：图标 anticipation 晃两下→Y 轴 scaleX 压扁成竖线（双层拖影+blur）→最薄处实体交换、spring 展开成 video-shotcraft「镜刻」标志、琥珀斜切第二拍划入→标志左移让位、字标逐字落定
- **优先场景**：单图标产品；图标与 logo 形态差异大、需要"翻过去变身"的魔术感
- **实战提示词示例**：
  > 用 `icon-flip-bloom` 做一个 4.3 秒收场落版：用于「单图标产品；图标与 logo 形态差异大、需要翻过去变…」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。

<details>
<summary>展开 <code>icon-flip-bloom</code> JSON 片段</summary>

```json
{"card":"ui-to-brand-morph","style":"icon-flip-bloom","durationSeconds":4.3,"props":{"title":"你的产品主标题","subtitle":"单图标产品；图标与 logo 形态差异大、需要翻过去变身的魔术感","accentColor":"#285444"}}
```

</details>

<a id="style-input-morph-assemble"></a>
#### 变体 `input-morph-assemble`

![input-morph-assemble 4格过程预览](../assets/card-previews/input-morph-assemble.jpg)

- **默认时长**：`5.6s`（168f @ 30fps）
- **动作亮点**：光标点发送→文字飞走→输入框 x/y/w/h/r 五量 spring 插值成标志的竖框→上下横条与琥珀斜切从虚线构造框里依次落位拼成「镜刻」标志→左移让位、字标逐字落定
- **优先场景**：输入框/卡片等矩形 UI 是全片主角的片子；logo 可拆解为几何图元组合
- **实战提示词示例**：
  > 用 `input-morph-assemble` 做一个 5.6 秒收场落版：用于「输入框/卡片等矩形 UI 是全片主角的片子；logo …」，收束前序界面元素并在中央定格品牌 Logo 与行动口号。

<details>
<summary>展开 <code>input-morph-assemble</code> JSON 片段</summary>

```json
{"card":"ui-to-brand-morph","style":"input-morph-assemble","durationSeconds":5.6,"props":{"title":"你的产品主标题","subtitle":"输入框/卡片等矩形 UI 是全片主角的片子；logo 可拆解为几何图元…","accentColor":"#285444"}}
```

</details>

[↑ 返回目录](#10-大功能分类直达)

---

