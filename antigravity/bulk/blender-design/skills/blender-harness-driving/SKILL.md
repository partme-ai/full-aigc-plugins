---
name: blender-harness-driving
description: '需要检查分步驱动场景时卡在哪一步时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“我已打开两个工程，只能改桌上的蓝杯。” Drive the Blender Design Harness from a shell client: launch a session, dispatch the closed request contract, keep the sceneRevision chain coherent, sign action-bound authorizations for gated commands, and verify exported artifacts independently. 需要检查分步驱动场景时卡在哪一步时使用。'
---
> [中文示例 · 我已打开两个工程，只能改桌上的蓝杯。](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Driving the Harness

This is the mechanical layer beneath the domain Skills. It owns the request contract, the
revision chain, transaction snapshots, authorization, and verification. Delegate the actual
modeling, lookdev, jobs, and validation decisions to the precise domain Skill advertised by
`capability.describe`.

## Session and dispatch

Start one session per production task with `scripts/launch_harness.py`, then dispatch through
`scripts/harness_cli.py --descriptor <descriptor> --request <file>`; see
managed sessions（技能 blender-managed，安装命令 `npx skills add full-aigc-skills/blender-skills --skill blender-managed`）. An installed copy may live under a
different root than this repository, so hold the plugin root in one constant rather than
rebuilding paths, and do not restart a session simply because the root moved — the process and
its descriptor stay valid.

Every request is a closed contract: `protocolVersion` `codex-blender/v1`, `sessionId`,
`requestId`, `transactionId`, `command`, `arguments`, and `expectedSceneRevision` for mutations.
Read the receipt from stdout for `status`, `sceneRevision`, `changedObjects`, `warnings`, and
`result` or `error{code,message,retryable}`. Batch a milestone as
`transaction.begin`, mutations, `transaction.commit`; on any failure issue
`transaction.rollback` and stop.

## Revision chain

Take `expectedSceneRevision` from the live response of the previous command; never guess it.
A missing revision is rejected as `STALE_SCENE_REVISION`.

`object.describe`, `mesh.inspect`, and `scene.inspect` look read-only but are dispatched as
mutations: send them inside a transaction with a revision. A revision without an open
transaction fails with `TRANSACTION_NOT_FOUND`.

A transaction is a lease, not a label. `begin` snapshots; each mutation bumps the revision;
`commit` approves the snapshot at the resulting revision. `export.file` requires a snapshot
committed at the current revision or it fails with `MILESTONE_NOT_APPROVED`. After takeover or
re-inspection, begin a new transaction and never reuse a pre-takeover approval.

## Gated commands

`object.delete`, `export.file` with `overwrite`, and other `risk: gated` commands are refused
with `AUTHORIZATION_REQUIRED` until the request carries a claim minted by
`session.authorize {"action": <command>, "requestId": <the exact requestId being sent>,
"userConfirmed": true, "ttlSeconds": N}`. The claim is action- and request-bound, so one
authorization cannot cover a loop; mint a fresh requestId per gated step. Confirm with the user
first, and on refusal report the error code verbatim instead of retrying around it.

## Export parameters

`export.file` accepts `path`, `snapshotId` (required), `sessionId`, `overwrite`, `parameters`.
Keys are whitelisted per format and an unknown key is `INVALID_ARGUMENT`:

- glb / gltf: `use_selection`, `use_visible`, `use_renderable`, `export_apply`, `export_animations`, `export_materials`
- fbx: `use_selection`, `use_visible`, `use_active_collection`, `bake_anim`, `apply_scale_options`
- obj: `export_selected_objects`, `apply_modifiers`, `export_materials`, `export_uv`
- blend: none

There is no `export_cameras` or `export_lights` and no object-type filter, so a mesh-only model
requires temporarily setting studio lights and cameras invisible, exporting with
`use_visible`, then restoring them. Keep the `.blend` exported separately: a project file carries
the studio rig, a GLB or FBX should not. See export（技能 blender-export，安装命令 `npx skills add full-aigc-skills/blender-skills --skill blender-export`）.

## Verify what you ship

Never trust a receipt alone. Re-hash the file on disk. Parse the container: for GLB, read the
12-byte header plus the JSON and BIN chunks and list `nodes`, `meshes`, `materials`, `cameras`;
for FBX, walk the binary node tree (version at offset 23, 8-byte fields at version >= 7500,
and null records still occupy 25 bytes) and count `Model`, `Geometry`, `Material`, `Camera`.
Then re-import into an empty scene and measure vertices, polygons, triangles, non-manifold and
boundary edges, loose vertices, and world-space bounds. Use `bmesh`: `MeshEdge.is_manifold` no
longer exists in Blender 5.x.

Triangles must agree per object across GLB and FBX; GLB vertex counts are higher because glTF
splits vertices per normal and UV. Assert that construction helpers and QA copies never appear
in an exported node list. Report unverified qualities explicitly rather than implying coverage.

Confirm maturity with `capability.list` and `capability.describe` before relying on a command:
L1 results are query-only and must not be delivered as production output.

Normalise scene scale to real units before lighting; a part built as 90 Blender units reads as
90 m to the renderer and a studio rig sized for a 9 cm part renders it black. When a mesh
operation produces a defect, preserve the broken object as a hidden `*_DEFECTIVE` record in a
`QA_Verify` collection, rebuild the part, and let the export omit it.

For long or high-quality renders, use background jobs（技能 blender-background-jobs，安装命令 `npx skills add full-aigc-skills/blender-skills --skill blender-background-jobs`）;
the synchronous `preview.capture` path is EEVEE-bound and client-timeout-bound.

## 快速开始与能力边界说明

什么时候使用？需要检查分步驱动场景时卡在哪一步时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “检查分步驱动场景时卡在哪一步，先只读检查。”
- “请对照两个版本，列出执行序号、动作和最后一次场景回读的差异。”
- “出现了‘命令回执早于画面更新’，先给修复建议，保留原件。”

- **擅长**　核对执行序号、动作和最后一次场景回读，比较版本差异，复查“命令回执早于画面更新”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对执行序号、动作和最后一次场景回读，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“命令回执早于画面更新”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先等待场景稳定并复查目标对象。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从执行序号、动作和最后一次场景回读开始。
3. **容易误判什么？**　命令回执早于画面更新。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　等待场景稳定并复查目标对象。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
