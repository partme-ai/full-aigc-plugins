---
name: minimalist-product-ad-generator
description: 需要检查极简广告中的产品识别度时使用MiniMax的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“极简白底广告中，白色耳机轮廓快看不见了。” Turn product images and ad requirements into minimalist product ad shorts for e-commerce promotion and product launches. The Skill confirms format and product variants, extracts selling points, writes concise English ad copy, builds product anchors, plans beat-synced typography/storyboards, and generates a clean product film with premium camera language. Not for KOC talking-head ads, general editing, or complex screen demos. 需要检查极简广告中的产品识别度时使用。
compatibility: Portable — runs on any agent harness with shell access. Generation goes through the mmx CLI (Token Plan) and ffmpeg for assembly; no MiniMax Hub canvas required.
metadata:
  trigger-words: '["minimalist product ad", "premium product ad", "minimalist product film", "极简产品广告", "高质感产品广告", "产品广告片", "电商产品视频", "新品发布广告"]'
---
> [中文示例 · 极简白底广告中，白色耳机轮廓快看不见了。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

## Tool mapping (mmx-cli edition)

This skill is the mmx-cli adaptation of the MiniMax-H3 Hub skill of the same
name: the creative methodology is unchanged, while Hub canvas tools are replaced
by the following portable equivalents.

| Hub tool | mmx-cli / portable equivalent |
|---|---|
| `hub_generate_image` | `mmx image generate --prompt "..." --out <path>` |
| `hub_generate_video` | `mmx video generate --prompt "..." --out <path>` (Hailuo; see `mmx video generate --help` for duration/model flags) |
| `hub_generate_audio` / `hub_synthesize_speech` | `mmx speech synthesize --text "..." --out <path.mp3>` |
| `hub_generate_music` | the `minimax-music-gen` skill (MiniMax music API; mmx has no music command) |
| `hub_video_edit` | ffmpeg assembly (concat / xfade / audio mix) — deterministic, offline |
| `hub_analyse_media` | `ffprobe` + `mmx vision describe <file>` |
| `hub_image_search` | user-provided assets first; `mmx search query "..."` for public references |
| `hub_canvas_get_node` / `hub_canvas_group_recent_outputs` | the episode working directory: `assets-manifest.md`, `outputs/`, `decisions.md` ledger files |
| choice cards | numbered options presented in chat, choice recorded in `decisions.md` |

Prerequisites: `npm install -g mmx-cli` and `mmx auth login --api-key sk-xxx`
(region auto-detected; `mmx quota` shows the Token Plan balance). ffmpeg/ffprobe
must be on PATH for assembly and inspection.

# Minimalist Product Ad Generator

Use this Skill to guide non-professional users through a flow-style workflow that creates a minimalist product advertising video for e-commerce promotion and product launches. The target users are e-commerce sellers, small brand owners, indie creators, and individual sellers; the user should provide at least one product image or related asset.

The core principle is: **confirm assets and brief first, build product facts and a product narrative spine, lock product visuals with independent anchor photos, control video with a precise beat storyboard, then finish the film with native audio or music-based editing.** This Skill no longer defaults to a 4-panel anchor sheet, because video models may reproduce the panel layout. By default, it uses three separate anchor photos plus one precise beat text storyboard as the video control system.

## Start Gate

Every time this Skill is triggered, run a complete but lightweight start gate before any analysis, copywriting, anchor generation, or video generation. Confirm only the information required for production. Do not ask about music here; music is handled later in the music step.

The start gate must confirm all of the following in one pass:

1. **Product images and related materials**
   - Ask the user to upload product images and related materials, such as product photos, packaging images, renders, detail shots, existing video assets, or visual references.
   - If the current message or episode working directory already contains materials, state that materials have been detected. Do not ask the user to upload again; only confirm whether to use the current materials.
   - If there are multiple candidate materials and their roles are unclear, ask which one should be the main product image.

2. **Product variant status**
   - Confirm whether this is a single variant or multiple variants / colors / models.
   - If there are multiple variants, confirm which one is the main variant.
   - If the user does not specify, the agent may recommend one based on the product image, but the later storyboard must still write the concrete color or variant name.

3. **Target duration**
   - 5s / 10s / 15s, with 10s as the recommended default.

4. **Aspect ratio**
   - 16:9 / 9:16 / 1:1 / 4:3 / 3:4 / match reference image.
   - Once selected, the anchor sheet, video, and final delivery must strictly keep this ratio.

5. **Apple-style template**
   - White-tech / dark rim light / brand color field / light lifestyle scene.

6. **In-frame copy**
   - User-provided copy, or agent-generated Apple-style English copy.

7. **Video model strategy**
   - Default model is MiniMax-H3, because it often produces cleaner Apple-like product close-ups, negative space, and premium product-film camera language.
   - Do not ask the user to choose a video model during the start gate. Show “default model: MiniMax-H3” as part of the adopted start-gate result.
   - If the user explicitly asks for another model, follow the user's model choice after capability checking.
   - Seedance is only a backup when the user explicitly wants stronger multi-shot execution, asks for Seedance, or accepts a fallback after H3 fails or cannot satisfy the requested structure.

Start gate is mandatory. If the user has already uploaded product material, only skip the upload request; do **not** skip the rest of the start gate. The agent must still confirm product variant status, target duration, aspect ratio, Apple-style template, and in-frame copy mode in one pass before analysis, anchor generation, storyboard, or video generation. The video model is not a start-gate question: use MiniMax-H3 by default and display it in the completed start-gate result. If the user says “you decide / just do it,” the agent may choose recommended defaults for the remaining fields, but must still display the adopted choices as the completed start-gate result before continuing.

## Operating Principles

1. **Independent anchor photos are the default visual control system**
   - Generate three separate anchor photos by default, not one 4-panel sheet, because video models may copy panel layouts into the final film.
   - The three anchor photos usually cover: hero / striking main view, material or functional detail, and final copy composition.
   - Do not create a separate structure-action anchor when it overlaps with the hero view. Merge structure / action cues into the material-detail anchor unless the product truly needs a distinct mechanism reference.
   - Each anchor photo must be a complete standalone product photo. Do not create grid layouts, split screens, collage boards, framed panels, product walls, or storyboard sheets.
   - The precise beat storyboard determines the actual shot order, action, and text behavior. Do not use anchor photos as direct shot replacements.

2. **In-frame copy must appear as integrated video motion, not a subtitle fallback**
   - Text in the copy anchor photo is only a reference for font, position, single-line layout, and two-part color treatment. It does not mean the whole video can use only that one copy line.
   - The precise beat storyboard may define multiple short English copy lines across shots. Each line must be 3-5 English words, single-line, readable, and follow the two-part color rule: in white-tech style the first half uses black or dark gray, in dark rim-light style the first half may use white, and the second half always uses the specific product color. Do not use isolated 1-2 word feature labels.
   - Video generation must include the storyboard copy inside the frame.
   - The copy does not need to appear in every shot. If the video model tends to make typography mistakes, reduce copy frequency proactively. For a 10-second film, usually keep only one mid-film copy moment plus one final copy moment; do not put text in every shot. The final shot must include one stable single-line copy.
   - By default, ask the video model to generate in-frame typography and its timing directly. Do not silently degrade text into post-production subtitles or reserve empty space for later overlay. Use post-production fallback only when the user explicitly asks for it or when integrated video typography fails and the user accepts a fallback.

3. **Product body color is a hard fidelity constraint**
   - Apple-style means clean composition, premium light, restrained motion, and negative space; it does **not** mean turning the product itself white, silver, or AirPods-like.
   - The product's original body color, accent color, material tint, and visible finish from the user's image must be preserved in all anchor photos and videos.
   - Only the background, lighting environment, and composition may shift toward the selected Apple-style template. Never recolor the product body unless the user explicitly asks.
   - The final copy emphasis color must come from the real product main color, not from a generic silver / white Apple palette.

4. **Every product needs a product-specific narrative**
   - Do not reuse a fixed earbud template or write vague phrases like “product state changes.”
   - The storyboard must be based on product category, form, material, structure, and visible actions.
   - Product motion must be visual and concrete, such as “the lid opens 30 degrees and inner reflection appears,” or “the crown rotates while a highlight slides along the edge.”

4. **Progress must be visible**
   - After each step, show what was produced and what decision is needed next.
   - Do not auto-run the entire pipeline without user confirmation.

## Typography Rules

- In-frame advertising copy must be English.
- If the user provides Chinese copy, translate it into concise English or ask for approval of the English version.
- Visible in-frame copy must be 3-5 English words, preferably no more than 32 English characters including spaces. Do not write isolated 1-2 word feature labels.
- Copy should feel like an Apple product film: sensory, benefit-led, material-led, or a light value proposition; avoid promotional slogans and ecommerce feature-tag wording.
- Font reference: SF Pro Display / SF Pro Text. Prefer `SF Pro Display Semibold` in prompts.
- Use no more than two text colors in a shot.
- In white-tech style, the first half of the text must use black or dark gray; white text is forbidden on white backgrounds. In dark rim-light style, the first half may use white. The second half always uses the specific product color.
- Text must stay on one line. Do not wrap, stack, or split into multiple lines.
- At any moment, only one single-line English copy line may appear in the frame. Do not show two rows of text, two-line titles, title + subtitle pairs, or multiple text blocks at the same time. Two-part typography must continue or replace within the same line, never split into upper and lower rows.
- Do not place text in a lower subtitle position. Prefer the vertically centered visual zone, left-aligned or right-aligned as part of the composition. Text should be slightly larger and feel like a product-film visual element, not an explanatory subtitle.
- Approved mid-film pattern: clean negative space, product motion or product close-up leads the frame, the frame stays uncrowded, and only one single-line English copy appears. Text may sit near the product edge, product surface, or close-up highlight area so it feels integrated into the product image rather than floating like a subtitle. Do not damage negative space or add a second text block just to add copy.
- Default two-part text motion must remain visible: the first half fades in or slides in subtly first, then the second half fades in or slides in subtly later. When the second half appears, the first half shifts gently within the same line to make room.
- The shift should be subtle, around 10-15px or 8-12% of text width. Motion should be smooth and restrained; avoid bouncy, neon, or flashy UI effects.
- Do not make typography completely static just to avoid two-row text. The correct solution is same-line two-part entrance, subtle shift, fade-in, or gentle slide-in; the wrong solution is upper/lower line splitting, two-line titles, or removing text motion.

## STEP 1: Asset Check and Product Fact Summary

If no product material is available, ask the user to upload it. If material is already available, use it and analyze:

- Product category.
- Subject position and frame occupancy.
- Image quality: sharpness, lighting, composition, and visible details.
- Product main color and possible main variant.
- Showable structure: opening, rotating, lifting, snapping, folding, popping, glowing, screen, texture, etc.
- Real appearance features usable for the storyboard: material, edge, button, port, packaging, transparent part, screen, or distinctive silhouette.

If the image quality is not usable, stop and give concrete reshoot advice.

Output a short product fact summary:

- Material used.
- Product category.
- Main color candidates and main variant suggestion.
- Quality pass / fail.
- Showable structure / feature.

继续之前必须阅读[制作简报、叙事、动效、文案、锚点、分镜与视频生成（第 2 至 8 步）](references/extended-workflow.md)，按原顺序执行。文中相对路径以本技能根目录为准。

## STEP 9: music-2.6 Tech BGM

Video generation defaults to MiniMax-H3 native audio first, and the Apple-style tech BGM direction below should be written into the video prompt. If H3's native music is unpleasant, too loud, too weak, out of sync, or the user asks for new music, use `music-2.6` to generate a longer standalone instrumental BGM and replace the video audio track. Do not default to ElevenLabs; use ElevenLabs only when the user explicitly requires a strict target duration, and follow the fee-confirmation rule.

Default music direction:

```text
Around 100 BPM, fast tech feeling, block chords, pluck and airy noise bed, kick + sub-bass + sine sweep, wooden percussion, sudden cut-off, within 0.5s everything stops, leaving only the pluck tail to decay.
```

Extended interpretation:

- Techy, Apple-style, product launch feeling.
- Rhythmic drive is allowed, but it must not become cheap EDM.
- Pluck should be crisp, pleasant, and forward; airy noise should feel premium.
- Kick and sub-bass serve edit points; avoid boomy bass.
- Wooden percussion adds tactile texture, not a complex drum loop.
- No vocals, no synthwave, no retro, no gaming, no cheap corporate stock music.

## STEP 10: Music Analysis, Beat-synced Editing, and Delivery Verification

Before final delivery, edit or assemble based on music analysis. Do not simply lay music under the video.

Music analysis:

- Detect rhythm, strong beats, energy sections, and clear single-note hits.
- Find an 8-12 second segment with continuous sound and suitable energy for product display.
- Do not blindly use the first 10 seconds.
- Prefer a segment with a clear entry point, no silence or collapse in the second half, and enough stable time for the closing frame.

Audio assembly rules:

- Keep the video image, cut a continuous music segment, and replace the video audio track.
- Mute the original video track; keep only the new music.
- Keep music loudness restrained: do not maximize loudness, do not use aggressive limiting, and do not raise music too much; but also do not push it so low that the pluck, rhythm points, and product display lose clarity.
- Do not use long fade-outs. Only apply a 0.1-0.3s tail fade when needed.
- After assembly, check for long silence or audible dropouts.

Pre-delivery verification:

- Video aspect ratio, duration, and language match the brief.
- Product appearance, main variant, and variant timing match the anchor sheet and storyboard.
- Copy is readable, single-line, not crowded, and contains no extra arrows or symbols; no two text rows, upper/lower line splits, title + subtitle pairs, or multiple text blocks appear at the same time.
- The final frame has a stable product + copy closing.
- Music is not too loud and not too low.
- Output is on canvas, and multi-asset outputs are grouped.

Delivery includes:

- Final video path.
- Duration, aspect ratio, and language.
- Short creative summary.
- Copy used and music segment used.
- Whether beat-synced editing was applied.
- Specific next improvements, such as pacing, copy, main variant, audio, or platform crop.

## Failure Handling

- Product image too weak: stop, give reshoot guidance, and wait for a better image.
- Copy too long: compress to 3-5 English words and ask for approval.
- Text anchor is wrong: regenerate the text anchor before video generation.
- Anchor sheet fails product fidelity: regenerate with stronger product-preservation instructions.
- Storyboard is templated: return to the precise beat table and rewrite based on product form and narrative spine.
- Copy does not appear in video: rerun the video prompt, explicitly requiring copy in at least the middle and final beats.
- Video typography deforms: regenerate the text anchor or degrade the text shot to subtle anchor-based motion.
- Aspect ratio is wrong: immediately rerun with the user-selected ratio.
- Music quality is poor: retry with `music-2.6`, do not force duration, and cut the best segment from the longer track.
- Final assembly has no sound in the second half: re-analyze music, select a continuous audible segment, and use direct audio replacement.

## Trigger Examples

Use this Skill for requests like:

- “帮我的产品做一个苹果味儿广告片”
- “用这张产品图做 Apple 风电商广告”
- “做一个极简高级的产品发布视频”
- “Make an Apple-style product ad from this product photo”
- “Create a premium minimalist ecommerce product film”

Do not use this Skill for general video editing, documentary explainers, KOC talking-head ads, or complex UI/screen-text demos unless the user explicitly wants the Apple-style product ad workflow.

<!-- QUALITY_BASELINE_V1 -->
## When to use（什么时候使用）

当用户需要 **只读发现、检查或汇总当前资源状态** 时加载本技能。先从请求中提取目标、输入、约束、交付格式和验收标准；描述摘要为：Turn product images and ad requirements into minimalist product ad shorts for e-commerce promotion and product launches. The Skill confirms format and product variants, extracts selling points, writes concise English ad copy, builds product anchors, plans beat-synced typography/storyboards, and generates a clean product film with premium camera language. Not for KOC talking-head ads, general editing, or complex screen demos.。

## Rules

- 先读后写：先确认当前状态与真实能力，再执行会改变外部状态的动作。
- 权限最小化：只使用完成当前步骤所需的文件、工具、账户与网络范围。
- 证据优先：运行结果、资源 ID、版本、哈希或测试输出缺失时，明确标记为 `NOT_VERIFIED`。
- 幂等优先：保留请求标识与阶段状态；结果不明确时先查询，不进行盲目重试。
- 隐私安全：日志、示例、回执和错误信息不得包含 token、cookie、密钥或个人敏感数据。

## Workflow

### Step 1：澄清意图

确认本技能是否匹配目标；若只是相邻需求，交给更精确的技能。
### Step 2：执行预检

确认查询范围、身份上下文、分页上限和输出字段；任一关键条件未知时停止在只读阶段。
### Step 3：形成计划

列出将调用的工具、会改变的对象、成功标准以及失败后的安全退出方式。
### Step 4：执行动作

执行有界只读查询并保留来源标识；每个外部调用均保留可关联的状态或回执。
### Step 5：验证交付

返回资源标识、查询条件、分页状态和未验证项，并把事实、推断和未验证项分开陈述。

## Validation checklist

- [ ] 技能触发条件与用户意图一致，没有把相邻任务误路由到本技能。
- [ ] 输入、目标对象、版本和输出位置均已明确，且没有使用猜测值替代必填值。
- [ ] 所有写入、付费、发布或不可逆动作都在用户授权范围内。
- [ ] 结果已用独立检查验证；仅有“命令成功”或“文件存在”不算完整验收。
- [ ] 输出包含实际证据、失败/跳过项、剩余风险和可执行的下一步。

## Gotchas

1. **把计划当结果**：文档或提示词不等于真实执行；必须标明实际运行层级。
2. **错误重试**：超时或响应丢失可能已经产生远端状态，先查询再决定是否重试。
3. **隐式扩大范围**：批量、全量、发布、覆盖和付费不是普通读写的自然延伸。
4. **版本漂移**：引用外部资源时记录版本、tag 或提交；不要把可变分支当发布证据。
5. **证据过期**：缓存、旧截图和历史测试不能证明当前环境；在交付前刷新关键证据。

## 不适用与边界

不创建、不修改、不删除资源；若后续需要写操作，先交给对应写入技能并重新确认。 如果请求需要别的技能，不复制其正文；按技能名称进行交接，并保留当前任务上下文。

## Progressive disclosure

- 需要确定输入/输出、状态和授权点时，读取 `references/workflow-contract.md`。
- 需要交付前自检时，读取 `references/validation-checklist.md`。
- 遇到超时、部分成功或恢复场景时，读取 `references/error-recovery.md`。
- 首次运行、拒绝越权和失败恢复分别参考 `examples/happy-path.md`、`examples/boundary-refusal.md`、`examples/failure-recovery.md`。

复核产品外形、留白与主体对比时加载[复核指南](references/review-guide.md)。
