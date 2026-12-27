# Blender 导出

需要把已确认的场景快照导出并验证产物时使用。只允许从已批准的 `sceneRevision + snapshotId` 写入获准的输出根目录。覆盖已有文件需获得绑定本次操作的授权。

- 在 `auto_with_budget` 下，`export.file` 使用当前已提交快照、允许的格式和会话获准根目录创建新文件时，无需再次询问。`review_only` 即使有授权声明也拒绝导出。
- 用户接管后重新检查并建立新的事务与快照，不复用旧授权。
- 调用 `export.file` 后检查文件存在、大小非零、SHA-256、格式和回执结构。模型要隔离重导入验证，图片和 MP4 要做媒体探测。分别说明本地导出与下游渲染状态。
- EXR、USD/USDC 与 Alembic 走 `export.extended`，保留 `receiptVersion 2.0.0`，不改写成旧版回执。耗时的 `EXPORT` 或 `RENDER_STILL` 用 `blender-background-jobs`。`export.file` 自身同步运行，暂停不能保证中断已经开始的同步导出。
