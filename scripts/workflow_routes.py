"""给长流程增加中文操作入口。完整流程按原字节保留在技能根目录。"""

import csv
import hashlib
from pathlib import Path

import yaml

from local_routes import content_route

with Path(__file__).with_name("workflow-routes.tsv").open(encoding="utf-8") as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
    ROUTES = {row["skill"]: row for row in rows}
    if len(rows) != len(ROUTES) or any(not all(r.values()) for r in rows):
        raise ValueError("流程入口重复或不完整")


def route_entry(raw, review, name):
    item = ROUTES[name]
    if "workflow.full.md" in raw:
        raise ValueError("不能重复封装操作流程")
    _, header, body = raw.split("---", 2)
    meta = yaml.safe_load(header)
    title = item["title"]
    prompt = next(
        line for line in body.splitlines() if line.startswith("> [中文示例 · ")
    )
    prefix = meta["description"]
    if "具体核对场景为“" in prefix:
        case = prompt.split("示例 · ", 1)[1].partition("](examples/decision.md)")[0]
        marker = f"具体核对场景为“{case}”"
        if marker not in prefix:
            raise ValueError(f"触发场景缺失 {name}")
        prefix = prefix[:prefix.index(marker)] + marker
    meta["description"] = prefix + " " + item["when"] + "。"
    data = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=3000)
    if review:
        review = (
            review.replace("](../examples/", "](examples/")
            .replace("](anti-patterns.md)", "](references/anti-patterns.md)")
            .replace("](faq-deep.md)", "](references/faq-deep.md)")
        )
    else:
        review = body[body.index("## 快速开始与能力边界说明") :]
    return f"""---
{data}---
{prompt}

# {title}

{item['when']}。执行前必须阅读[完整操作流程与原始参数](workflow.full.md)，按原顺序检查前置条件、审批点和异常处理。本文用于选择路径和核对交付。完整流程中的相对路径均以本技能目录为准。

## 操作顺序

1. **准备**　{item['prepare']}。
2. **执行**　{item['process']}。
3. **验收**　{item['verify']}。

如实际工具与文档不一致，列出缺失的能力和受影响步骤。不可绕过授权或把示例参数当作本次输入。
{content_route(name)}
{review.strip()}
"""


def render(skill, raw):
    item = ROUTES[skill.parent.name]
    if hashlib.sha256(raw.encode()).hexdigest() != item["sha256"]:
        raise ValueError(f"完整工作流来源变化 {skill}")
    review = skill.parent / "references/review-guide.md"
    text = review.read_text(encoding="utf-8") if review.is_file() else ""
    return route_entry(raw, text, skill.parent.name)


def attach_workflow(skill):
    if skill.parent.name not in ROUTES:
        return
    raw = skill.read_text(encoding="utf-8")
    new = render(skill, raw)
    with skill.with_name("workflow.full.md").open("xb") as stream:
        stream.write(raw.encode())
    skill.write_text(new, encoding="utf-8", newline="\n")


def original_workflow(skill, text):
    if skill.parent.name not in ROUTES:
        return text
    raw = skill.with_name("workflow.full.md").read_text(encoding="utf-8")
    if render(skill, raw) != text:
        raise ValueError(f"操作入口不匹配 {skill}")
    return raw
