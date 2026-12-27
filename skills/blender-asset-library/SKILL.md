---
name: blender-asset-library
description: 需要定位场景中丢失的木纹材质时使用Blender的此项技能。只要求检查时给出观察和依据，不执行修改。具体核对场景为“素材库里有两把同名椅子，哪一把能给客户改？” 从 PolyHaven 等 CC0 资产库为 Blender 场景取材：搜索资产、按体积纪律经 asset.fetch_url 下载、应用 HDRI 环境与 PBR 材质；用户要 HDRI、环境贴图、贴图材质、低模道具或提到 PolyHaven 时使用。
license: Apache-2.0
---
> [中文示例 · 素材库里有两把同名椅子，哪一把能给客户改？](examples/decision.md) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。
> [更多场景与判断依据 · 把材质库移到移动盘后，为什么只有法线贴图丢了？](references/examples.md)
> [查阅原始操作说明与示例](operation.original.md)
> **团队示例**　复核京东商品页的旋转展示图时，先核对工程修订号与目标机位。在飞书表格中只填脱敏后的复核结论。
> **问**　有两个同名橡木贴图，一个是彩色，一个偏蓝，如何接？　**示例答复**　把已确认的底色接基础色，已确认的法线图按非颜色数据经法线节点接入。先做一块斜光试片。
> [查看检查过程](references/examples.md#完整示范)　若偏蓝图其实是打包通道，先取通道说明。

> [排查具体问题](references/diagnosis/decision.md) · [比较两版结果](references/acceptance/compare.md)。对外答复不记录凭据，不披露工程绝对路径与未公开的模型编号。每个判断附依据，无法证实的内容标为待核，禁止编造。

# Blender 资产库（PolyHaven 优先）

## 快速开始

1. “给场景配一个日落 HDRI。”→ 搜索 `hdri` + `sunset`，选 2K，`asset.fetch_url` 下载后应用到世界环境。
2. “这个模型缺木纹贴图。”→ 搜 `textures` + `wood`，下载 1K 贴图集，按 PBR 接线表接到 Principled BSDF。
3. “找个低模椅子摆进场景。”→ 搜 `models` + `chair`，下载 glb 后用 `asset.import_file` 导入并落地。

面向使用 Blender 插件连接真实 Blender 会话的用户。资产来自 PolyHaven（CC0：免费、可商用、无需署名）。

## 体积纪律（硬规则，先于一切下载）

1. HDRI 默认 2K；纹理默认 1K；模型优先 glTF 低模。4K/8K 仅在用户明确要求时使用。
2. 下载前必须从 `asset.fetch_url` 的结果或 API 元数据报出预计大小；超过 50MB 需用户确认。
3. 禁止批量囤积：一次任务只下载当前场景需要的资产；提醒用户缓存位于
   `polyhaven/` 资产根目录，可整目录删除释放空间。
4. 每次只下载一个变体；不要为对比下载多份分辨率。

## 执行路径（按环境分流）

1. **标准路径**：用闭合命令 `asset.fetch_url`（url 必填，filename 可选）。域名白名单：
   `https://api.polyhaven.com`（搜索元数据）与 `https://dl.polyhaven.org`（资产文件）。
   下载落入已授权资产根的 `polyhaven/` 子目录，随后即可被
   `asset.import_file`（模型）与材质/世界环境命令直接使用。
2. **搜索用法**：`GET https://api.polyhaven.com/assets?t=hdri`（type 可为
   hdri/textures/models）按关键词过滤返回的 JSON；`GET
   https://api.polyhaven.com/files/<id>` 返回各分辨率下载地址，**优先选 1K/2K**
   条目交给 `asset.fetch_url`。
3. 若宿主另有 BlenderMCP 类 MCP 工具提供 polyhaven 工具，优先用那些工具；本技能
   的体积纪律仍然适用。

## 应用配方

- **HDRI → 世界环境**：世界节点树放入 Environment Texture 节点，坐标用
  Generated，强度默认 1.0；影棚产品图选 `studio_small_*` 系，户外场景按时间氛围选。
- **PBR 贴图集 → Principled BSDF**：`*_diffuse`（或 albedo）接 Base Color，
  `*_nor_*` 经 Normal Map 节点接 Normal，`*_rough_*` 接 Roughness，
  `*_disp` 经 Displacement 接输出；非色彩数据贴图记得把颜色空间设为 Non-Color。
- **模型 → 导入落地**：`asset.import_file` 之后统一缩放、贴地、检查包围盒，
  与 `blender-asset-workflow` 的接管流程一致。

## 版权与边界

- PolyHaven 全库 CC0：免费、可商用、无需署名；不要为 PolyHaven 资产添加署名节点。
- Poly Pizza（CC-BY 为主）已接入：`asset.polypizza_search`（query/licence/limit）
  与 `asset.polypizza_download`（modelId）。密钥走环境变量 `POLYPIZZA_API_KEY`
  （poly.pizza/settings/api 免费获取）；下载同时生成 license.json 署名边车，
  交付说明中必须包含其中的 attribution 文本。CDN 偶尔拦截数据中心 IP：
  403 时建议用户用普通网络重试或到 poly.pizza 手动下载后走 `asset.import_file`。
- `asset.fetch_url` 只允许白名单域名与白名单后缀（.hdr/.exr/.glb/.gltf/.png/.jpg），
  单文件 200MB 硬上限；不要尝试绕过，也不要建议用户手动下载超大体积。

## 故障与边界

- `ASSET_NOT_AUTHORIZED`：资产根未获用户批准或域名不在白名单；向用户说明后停止。
- `DOWNLOAD_FAILED`：网络不可达或 CDN 异常；建议用户稍后重试或手动下载后走
  `asset.import_file`。
- 下载成功但导入失败：文件可能损坏，删除缓存副本后重新 `asset.fetch_url`。

## 按需参考

- 既有场景接管与落地细节见 `blender-asset-workflow` 的接管合同。
- 导出交付（GLB/FBX/USD）见 `blender-delivery-workflow`。

## 快速开始与能力边界说明

什么时候使用？需要定位场景中丢失的木纹材质时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “定位场景中丢失的木纹材质，先只读检查。”
- “请对照两个版本，列出库路径、资源名称和外部贴图的差异。”
- “出现了‘同名材质被错误替换’，先给修复建议，保留原件。”

- **擅长**　核对库路径、资源名称和外部贴图，比较版本差异，复查“同名材质被错误替换”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对库路径、资源名称和外部贴图，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“同名材质被错误替换”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议先比较来源和贴图后再决定重连。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从库路径、资源名称和外部贴图开始。
3. **容易误判什么？**　同名材质被错误替换。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　比较来源和贴图后再决定重连。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
