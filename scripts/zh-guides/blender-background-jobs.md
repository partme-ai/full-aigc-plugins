# Blender 后台任务

需要在已批准的输出根目录下排队、查询、取消或恢复 `job.*` 任务时使用。提交前先保存带版本的源快照。子进程只能写入本次任务目录。前台可以继续编辑，但这些修改不会进入已提交的快照。

## 按 kind 分流

- `EXPORT` 和 `RENDER_STILL` 同时参照 `blender-render-compositing`。需要烘焙点缓存的 `BAKE_POINT_CACHES` 结合 `blender-simulation` 处理。
- 要保留 PNG 或多层 EXR 帧序列，选择 `RENDER_ANIMATION_FRAMES`。
- 已有源帧回执 `FrameSequenceReceipt` 且每帧哈希齐全时，才能使用 `COMPOSE_VIDEO`。它直接用现有帧合成，另交 H.264 回执，无需让 Blender 重渲染。

## 核实结果并恢复

持续查询至终态回执，关联保存任务 ID、快照哈希、清单哈希和产物回执。取消只终止子任务。`job.recover` 可以把丢失的任务标为 `interrupted`，不会重启。明确调用 `job.resume` 后才恢复，只替换缺失或哈希错误的帧，保留已验证帧。后台回执不授予上传、发布、支付或联动视频工厂的权限。
