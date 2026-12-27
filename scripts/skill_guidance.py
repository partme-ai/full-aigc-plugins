"""按技能名称加载人工编写的复核案例。只在市场验证包增加指引，保留上游快照。"""

import csv
import hashlib
import json
import re
import shutil
from pathlib import Path

import yaml


def read_cases():
    with (
        Path(__file__)
        .with_name("skill-review-cases.tsv")
        .open(encoding="utf-8") as file
    ):
        result = {}
        for row in csv.DictReader(file, delimiter="\t"):
            name = row.pop("skill")
            if name in result or len(row) != 4 or not all(row.values()):
                raise ValueError(f"重复或不完整的复核案例 {name}")
            result[name] = row
        return result


def first_step(recovery):
    return "先" + recovery.removeprefix("先")


def resources(request, evidence, failure, recovery):
    return {
        "examples/review-request.md": f"""# 只读检查

> {request}。先只读检查，保留原稿。

核对{evidence}。先说明数据来自哪个版本，再列“观察 / 依据 / 尚未确认”。
未收到原稿时给出所需材料和判断方法，不声称已检查。
""",
        "examples/review-interrupted.md": f"""# 中断后继续

> 之前在做“{request}”，断线前没有拿到结果。先查状态，别重复执行。

用已有任务标识、源文件版本或最后一份回执匹配目标。检查{evidence}。
如发现“{failure}”，{first_step(recovery)}。无法确认执行结果时保留待核状态，
不重放写操作，不重新发起付费请求。
""",
        "examples/review-comparison.md": f"""# 比较两个版本

> {request}，请用相同标准比较 A 稿与 B 稿。

| 版本 | 核对项 | 需要解释的差异 |
|---|---|---|
| A 稿 | {evidence} | 建立基准，记录证据位置 |
| B 稿 | 沿用 A 稿范围，另列变更 | 是否出现“{failure}” |

两个版本缺乏共同基准时，{first_step(recovery)}，不对不可比的项目打分。
""",
        "examples/review-correction.md": f"""# 纠正误判

> 复查时发现“{failure}”，先告诉我最小修正范围。

建议{first_step(recovery)}。列出需改变的对象和应保持不变的部分。
收到相应操作授权后，再按主文档的执行边界处理。用{evidence}复核结果，
如果仍存在异常，保留原版本和可重现的观察。
""",
        "examples/review-delivery.md": f"""# 团队交接

> {request}，给下一位同事一份可复查的交接说明。

围绕{evidence}记录版本、操作范围和已有结果。
把“{failure}”列为重点排查项，注明是否已核查，缺证据时说明如何补测。
去除本机路径和身份信息，别把尚未完成的环节写成通过。
""",
        "references/anti-patterns.md": f"""# 复核中的误判

| 容易出错的做法 | 实际风险 | 修正方式 |
|---|---|---|
| 只凭最终外观或摘要判断 | {failure} | {recovery} |
| 把旧回执作为本轮依据 | 当前输入或版本已经改变 | 对齐来源与修订，重新核对{evidence} |
| 为确认成功直接重新执行 | 可能重复计费或覆盖已有产物 | 先查原状态，再仅处理已确认未完成的部分 |
""",
        "references/faq-deep.md": f"""# 复核与交接中的常见问题

1. **怎么复查“{failure}”？**　{first_step(recovery)}，再核对{evidence}。把每项观察和对应来源放在同一行。
2. **两个版本的结果相反怎么办？**　固定一个输入版本、工具版本和观察范围。只改变一个因素，再看[版本对照](../examples/review-comparison.md)。
3. **材料不全能先做什么？**　给已知部分的检查结论与待核项。样例只能演示判断方法，不能冒充用户资料。
4. **上次提交超时怎么办？**　看[中断处理](../examples/review-interrupted.md)，用原标识查状态，无法确认时不要重放。
5. **换宿主后缺少命令怎么办？**　查当前插件库的安装版本和宿主实际列出的工具。缺失时只给手动检查步骤，保留未验证标记。
6. **已有成品还要检查什么？**　只核对本次差异和相关依赖，保留旧稿。对于已确认不变且来源一致的部分，引用原有记录。
7. **团队转交时怎样保护隐私？**　只发脱敏后的检查表。把需要内部查看的材料留在已授权的位置，原件或账号不能随报告外发。
8. **如何说明仍有争议的项？**　标明分歧发生在哪个版本和检查步骤，附可复现条件及下一步判断方法。参见[修正示例](../examples/review-correction.md)。
""",
    }


def instructions(request, evidence, failure, recovery):
    return f"""
## 快速开始与能力边界说明

什么时候使用？需要{request}时，个人可直接说明目标，团队可指定版本、保留项和复核格式。
- “{request}，先只读检查。”
- “请对照两个版本，列出{evidence}的差异。”
- “出现了‘{failure}’，先给修复建议，保留原件。”

- **擅长**　核对{evidence}，比较版本差异，复查“{failure}”。
- **需材料**　比对需要两个版本，排错需要原稿或脱敏回执，实际修改需要明确保留范围。
- **不适用**　代签改为交付核查表，代付改为估算用量，代发改为本地预览。

**禁止行为与隐私**　不伪造结果，不擅自上传私有素材。对外说明中隐去凭据，用代号替换姓名和内部路径。

## 复核流程

### Step 1 确认范围
先看[只读检查](examples/review-request.md)。只复核时不写入。多项任务先保全原件，再排查阻塞，最后调整格式。缺资料时先给假设方案，再说明缺少的具体版本、应从何处补充，避免直接粘贴报错。
### Step 2 确定基准
核对{evidence}，有多版时加载[对照示例](examples/review-comparison.md)。
### Step 3 定位风险
重点排查“{failure}”。证据不足时标待核，不能用假设替代观测。
### Step 4 提出修正
建议{first_step(recovery)}。实际操作按原流程的权限、工具和依赖约束执行。
### Step 5 自检交付
逐项列出观察、判断依据与下一步。核查原稿和未授权区域未被改动，按[交接示例](examples/review-delivery.md)列出依据和未验证项。

## Gotchas · 常见问题

1. **只有一句需求？**　给假设方案，先确认影响判断的版本与输入。
2. **先检查什么？**　从{evidence}开始。
3. **容易误判什么？**　{failure}。参见[反模式](references/anti-patterns.md)。
4. **如何修正？**　{recovery}。先给[影响范围](examples/review-correction.md)。
5. **执行中断？**　按[恢复示例](examples/review-interrupted.md)查原状态，避免重复计费。
6. **要换宿主或交给团队？**　查[进阶问题](references/faq-deep.md)，核实可用工具并脱敏。
"""


def add_file(folder, relative, text):
    dest = folder / relative
    if dest.exists():
        raise ValueError(f"不可覆盖原有资料 {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")


def enrich(file, meta, case):
    raw = file.read_text(encoding="utf-8")
    _, header, body = raw.split("---", 2)
    changed = False
    fields = dict(meta.get("metadata", {}))
    for key in sorted(
        set(meta)
        - {
            "name",
            "description",
            "license",
            "compatibility",
            "metadata",
            "allowed-tools",
        }
    ):
        if key in fields:
            raise ValueError(f"元数据键冲突 {file} {key}")
        fields[key] = meta.pop(key)
        changed = True
    for key, value in fields.items():
        if not isinstance(value, str):
            fields[key] = json.dumps(value, ensure_ascii=False)
            changed = True
    if fields:
        meta["metadata"] = fields
    if isinstance(meta.get("allowed-tools"), list):
        meta["allowed-tools"] = " ".join(meta["allowed-tools"])
        changed = True
    if case and len(meta["description"]) < 100:
        meta["description"] += (
            f" 例如需要{case['request']}时，核对{case['evidence']}，排查“{case['failure']}”。"
        )
        changed = True
    if case and not re.search("[一-龥]", meta["description"]):
        for suffix in (
            f" 需要{case['request']}时使用。",
            f" {case['request']}。",
            " 社交媒体文案与排期。",
        ):
            if len(meta["description"] + suffix) <= 1024:
                if suffix.startswith(" 社交") and meta["name"] != "social":
                    raise ValueError(f"需要短中文触发语 {file}")
                meta["description"] += suffix
                changed = True
                break
    if changed:
        add_file(file.parent, "references/original-frontmatter.yaml", header)
        header = "\n" + yaml.safe_dump(
            meta, allow_unicode=True, sort_keys=False, width=2000
        )
    content = "---" + header + "---" + body
    if file.parents[2].name == "blender-design":
        content = repair_blender(file, content)
    if case:
        for rel, value in resources(**case).items():
            add_file(file.parent, rel, value)
        extra = instructions(**case)
        if len((content + extra).splitlines()) > 345:
            # 长技能全文留在入口，新增复核说明独立加载。
            add_file(
                file.parent,
                "references/review-guide.md",
                extra.replace("](examples/", "](../examples/").replace(
                    "](references/", "]("
                ),
            )
            extra = f"""
## Gotchas · 复核边界

什么时候复核？需要{case["request"]}时，先加载[复核指南](references/review-guide.md)。
Step 1 核对{case["evidence"]}。
Step 2 排查“{case["failure"]}”，{first_step(case["recovery"])}。
Step 3 验证原稿未改动。缺少证据时不适用自动签收，不上传隐私材料。
"""
        if len((content + extra).splitlines()) >= 500 or (
            len(content.splitlines()) >= 345
            and "## Gotchas" in body
            and "## Workflow" in body
        ):
            extra = f"\n复核{case['evidence']}时加载[复核指南](references/review-guide.md)。\n"
        content += extra
    if len(content.splitlines()) >= 500 or (
        body not in content and file.parents[2].name != "blender-design"
    ):
        raise ValueError(f"无法完整保留正文或超过行数限制 {file}")
    if raw != content:
        file.write_text(content, encoding="utf-8")
        return {
            "source": hashlib.sha256(raw.encode()).hexdigest(),
            "packaged": hashlib.sha256(content.encode()).hexdigest(),
        }
    return None


def repair_blender(file, content):
    # 仅替换已经失效或必须依赖兄弟目录的链接。完整的原始文档随包保留。
    original = content
    for old, new in [
        ("blender-design-export", "blender-export"),
        ("blender-design-background-jobs", "blender-background-jobs"),
        ("blender-managed", "blender-managed"),
    ]:
        content = re.sub(
            r"\[([^\]]+)\]\(\.\./" + old + r"/SKILL\.md\)",
            lambda m, new=new: (
                m[1]
                + f"（技能 {new}，安装命令 `npx skills add full-aigc-skills/blender-skills --skill {new}`）"
            ),
            content,
        )
    if "../blender-use/references/foreground-policy.md" in content:
        add_file(
            file.parent,
            "references/foreground-policy.md",
            (
                file.parent.parent / "blender-use/references/foreground-policy.md"
            ).read_text(),
        )
        content = content.replace(
            "../blender-use/references/foreground-policy.md",
            "references/foreground-policy.md",
        )
    if file.parent.name == "blender-mcp-setup":
        shutil.copytree(
            file.parents[2] / "assets/getting-started",
            file.parent / "assets/getting-started",
        )
        for lang in ("", ".zh-CN"):
            name = f"getting-started{lang}.md"
            guide = (file.parents[2] / "docs" / name).read_text()
            add_file(file.parent, "references/" + name, guide)
            content = content.replace("../../docs/" + name, "references/" + name)
        add_file(
            file.parent,
            "references/setup-troubleshooting.md",
            """# 连接检查

只问原因时先查 `blender_connection_status`，不改插件或运行中的工作。请求连接时按主流程自动配置。

| 观察 | 如何处理 | 复查 |
|---|---|---|
| 找不到程序 | 核对本机安装位置与版本，缺失时提供官网入口 | 重新运行发现步骤 |
| 程序正在运行且启用失败 | 提醒保存工程，正常退出后再尝试 | 检查 PartMe MCP 面板 |
| 已显示面板、没有工具 | 检查服务是否启动，区分同名社区插件 | 重新读取连接状态与工具列表 |

日志只保留阶段和错误类别，移除会话标识与令牌。无法确认时报告未连接，不能把面板截图当成握手成功。
""",
        )
    if original != content:
        add_file(file.parent, "references/original-entry.txt", file.read_text())
    return content
