# Blender 阶段预览

需要对当前版本与快照留图复核时调用 `preview.capture`。取得相机、正面、侧面、顶面四个视角的 PNG。动画另取首帧、中间帧和末帧。展示前验证文件存在并核对 SHA-256。

不复用旧版本图片。描述画面中能看见的优点与缺陷，将用户确认绑定到准确的 `sceneRevision + snapshotId`。
