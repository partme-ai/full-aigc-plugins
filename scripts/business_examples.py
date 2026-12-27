"""按领域保留整体操作说明，添加可独立阅读的分流与交付案例。"""

import csv
import hashlib
import re
from pathlib import Path

import yaml

from local_routes import PROFILES, REVIEWS, content_route


def table(filename, key):
    with Path(__file__).with_name(filename).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    index = {r[key]: r for r in rows}
    if len(index) != len(rows) or any(not all(row.values()) or None in row for row in rows):
        raise ValueError(f"案例表重复或缺列 {filename}")
    return index


EXAMPLES = table("business-examples.tsv", "skill")
LIMITS = table("nearby-tasks.tsv", "plugin")
NOTES = table("operating-notes.tsv", "skill")
ARCHIVE = "operation.original.md"
DOC = "references/examples.md"
if not NOTES.keys() <= EXAMPLES.keys() or PROFILES.keys() != LIMITS.keys():
    raise ValueError("业务场景范围与市场不一致")


def topic(skill, raw):
    name = skill.parent.name
    if skill.parents[2].name == "easyeda":
        task = re.search(r"^- “(.+?)”", raw, re.M)[1].rstrip("。")
        evidence = re.search(r"^需要明确：(.+)", raw, re.M)[1].rstrip("。")
        return task, evidence
    return REVIEWS[name]["request"], REVIEWS[name]["evidence"]


def example(skill, raw, cases):
    plugin, name = skill.parents[2].name, skill.parent.name
    case, guide, other = cases[name], EXAMPLES[name], LIMITS[plugin]
    task, evidence = topic(skill, raw)
    profile = PROFILES[plugin]
    return f"""# {guide['question']}

下方是教学示例。用户只询问判断方法时，直接说明依据和局限，无须访问账号或运行任务。

**示例答复**　{guide['reply']}

## 可以直接判断

1. **问做法**　“{guide['question']}”按上例给结论和理由。涉及假设时，先说假设再给建议。
2. **问另一个具体问题**　“{case['prompt']}”可这样回答：“{case['answer']}”
3. **问如何验收**　“{task}，如何让同事也能核对？”交付时把“{evidence}”与对应的来源、判断和待核项放在同一行。

## 需要补充的材料

1. 要把上面的示例用于实际项目，需要{guide['needs']}。缺少它时只给判断方法，不编造观察结果。
2. 若要{task}，要看{evidence}。缺少可比版本时只报告已提供部分，不能把“{case['avoid']}”作为解决办法。
3. 若还需要{profile['context']}，先核对{profile['input']}，可从{profile['where']}提取。只收集当前步骤所需字段，排除{profile['redact']}。

## 超出此项范围

1. {guide['elsewhere']}。
2. {other['boundary']}。
3. {other['decision']}。

## 如何交付

只需结论时，优先给上方短答。需要差异表时，逐项填写“对象、版本、可验证事实、差异、影响”。需要执行时再读技能正文的实际操作条件，并核实可用工具和授权。条件不满足时保留可行部分，不声称已执行。

对外使用前请另行确认范围。{profile['limits']}。
"""


def navigation(name):
    return f"> [更多场景与判断依据 · {EXAMPLES[name]['question']}]({DOC})\n"


def assemble(skill, raw):
    name = skill.parent.name
    if hashlib.sha256(raw.encode()).hexdigest() != EXAMPLES[name]["sha256"]:
        raise ValueError(f"原始操作说明有变，需重新审校 {name}")
    nav = navigation(name)
    start = raw.index("> [中文示例 · ")
    end = raw.index("\n", start) + 1
    if name not in NOTES:
        return raw[:end] + nav + raw[end:]
    note = NOTES[name]
    _, header, body = raw.split("---", 2)
    meta = yaml.safe_load(header)
    opening, extra = body[body.index("> [中文示例 · "):].split("> [排查具体问题]", 1)
    decision = "> [排查具体问题]" + extra.split("\n", 1)[0]
    question = opening.split(" · ", 1)[1].split("](examples/decision.md)", 1)[0]
    marker = f"具体核对场景为“{question}”"
    prefix, match, old = meta["description"].partition(marker)
    if not match:
        raise ValueError(f"无法定位原始示例 {name}")
    meta["description"] = prefix + marker + "适用于" + note["title"] + "。" + note["before"] + "。"
    data = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=3000)
    if name == "minimax-music-gen":
        opening = opening.replace("## 常见问题", "## Gotchas · 常见问题").replace(
            "进入下方生成流程", "按完整操作说明进入生成流程"
        )
        opening += """
**提交失败或等待超时怎么办？** 先查原任务记录和用量回执。有任务编号时复用原任务查询结果，状态不明时不要重复提交。若缺少编号，记录时间、所选模式和脱敏后的提示，再由账号持有人核实。
"""
        review = (skill.parent / "references/review-guide.md").read_text(encoding="utf-8")
        review = review.split("## Gotchas", 1)[0].replace("](../examples/", "](examples/")
        review += "另见[复核问答](references/review-guide.md)、[常见误区](references/anti-patterns.md)和[进阶问题](references/faq-deep.md)。"
    else:
        review = body[body.index("## 快速开始与能力边界说明"):]
    routes = content_route(name)
    if routes and routes in review:
        routes = ""
    return f"""---
{data}---
{opening.splitlines()[0]}
{nav}
{decision}

# {note['title']}

操作前必须阅读[完整操作说明、参数与原始示例]({ARCHIVE})。其中的路径均相对本技能，按原流程核对模式、授权和停止条件。仅咨询时可直接给判断依据。
{chr(10).join(opening.splitlines()[1:])}
## 操作顺序

1. **准备**　{note['before']}。
2. **处理**　{note['action']}。
3. **交付**　{note['after']}。
{routes}
{review.strip()}
"""


def attach_business(skill, cases):
    raw = skill.read_text(encoding="utf-8")
    name = skill.parent.name
    if set(cases) != set(EXAMPLES) or navigation(name) in raw:
        raise ValueError(f"分流范围不符或重复构建 {name}")
    body = assemble(skill, raw)
    if len(body.splitlines()) >= 500 or len(body.split("---", 2)[2].encode()) >= 24000:
        raise ValueError(f"安装入口超出宿主范围 {name}")
    if name in NOTES:
        with (skill.parent / ARCHIVE).open("xb") as f:
            f.write(raw.encode())
    with (skill.parent / DOC).open("xb") as f:
        f.write(example(skill, raw, cases).encode())
    skill.write_bytes(body.encode())


def original_entry(skill, cases):
    text = skill.read_text(encoding="utf-8")
    name = skill.parent.name
    if name in NOTES:
        raw = (skill.parent / ARCHIVE).read_text(encoding="utf-8")
    else:
        raw = text.replace(navigation(name), "", 1)
    if (text != assemble(skill, raw)
            or (skill.parent / DOC).read_text(encoding="utf-8") != example(skill, raw, cases)):
        raise ValueError(f"分流入口与原稿不一致 {name}")
    return raw
