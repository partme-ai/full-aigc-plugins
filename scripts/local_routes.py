"""结合技能案例和插件使用环境，保留完整原入口，补足中文路由及交付约束。"""

import csv
import re
from pathlib import Path

import yaml
from skill_guidance import read_cases

with Path(__file__).with_name("route-contexts.tsv").open(encoding="utf-8") as f:
    PROFILES = {r["plugin"]: r for r in csv.DictReader(f, delimiter="\t")}

REVIEWS = read_cases()


def route(name, plugin):
    if name.startswith("dreamina-prompt-"):
        return "只编写或修改提示词，不发起生成"
    if name.startswith("dreamina-opencli-"):
        return "用户明确选择网页 OpenCLI 路径时使用，不跨入口重复提交"
    if name.startswith("dreamina-cli-"):
        return "针对已有旧版命令行工作流，不自动切换到网页或画布"
    if plugin == "dreamina-canvas":
        return "适用于画布对象或画布命令，不接管旧版任务"
    if plugin == "jianyingcraft":
        return "面向独立剪辑工作台，原生草稿应走剪映草稿流程"
    if plugin == "jianying-draft":
        return "针对剪映草稿，工作台时间线与草稿文件须分开核对"
    if plugin == "xuanji":
        return "仅供民俗娱乐，不提供专业判断或决策依据"
    return "只要求检查时给出观察和依据，不执行修改"


def materials(skill, cases):
    plugin = skill.parents[2].name
    name = skill.parent.name
    context = PROFILES[plugin]
    case = cases[name]
    if plugin == "easyeda":
        body = skill.read_text(encoding="utf-8")
        request = re.search(r"^- “([^”]+)”", body, re.MULTILINE)[1].rstrip("。")
        evidence = re.search(r"^需要明确：(.+)", body, re.MULTILINE)[1].rstrip("。")
    else:
        request = REVIEWS[name]["request"]
        evidence = REVIEWS[name]["evidence"]
    dispatch = route(name, plugin)
    prefix = (
        f"需要{request}时使用{context['label']}的此项技能。{dispatch}。"
        f"具体核对场景为“{case['prompt']}”"
    )
    faq = f"""
9. **同一问题换一种交付格式怎么办？**　{context['choice']}。可先给一行结论，再按[个人或团队偏好](../examples/brief-card.md)展开。
10. **能直接用于商用吗？**　{context['limits']}。缺佐证时标记待核，按[交付前检查](../examples/clearance.md)区分预览和对外使用。
11. **只问“能不能用”怎么办？**　先给不涉及写入的假设方案，再列出需要补充的项和来源。参见[缺项答复](../examples/missing-input.md)。
12. **同时要求排错和修改怎么办？**　先判定是否适用当前入口，再核对原件，最后单列改动。参见[分流与验收](../examples/triage.md)。
"""
    files = {
        "examples/brief-card.md": f"""# 把交付偏好说清楚

> 我要{request}。请先用一句话说最重要的风险，之后分别给出可保留项、待确认项和修正建议。

个人使用时，先看“{case['prompt']}”能否由现有证据回答。只列影响判断的差异。
团队可把以下三列粘贴到飞书表格，不要自动上传原始资料。

| 复核对象 | 复核方式 | 交付偏好 |
|---|---|---|
| {evidence} | {context['check']} | 标注版本、证据位置和影响范围 |

若要换成另一种格式，先确认用途。{context['choice']}。
""",
        "examples/missing-input.md": f"""# 只收到一句话时如何答复

用户问“{case['prompt']}”，但还没有提供可核对的记录。假设只需排查，暂不改动任何内容。

> {case['answer']}
>
> 假设需要核对具体项目，且下面两项都还没有提供，需要补充以下两项才能完成核对。
> 1. {context['input']}。可从{context['where']}摘取，避免查错对象。
> 2. 与这次问题有关的证据，重点是{evidence}。给出脱敏片段即可，用于区分现象与推断。

已有的项目不得重复索取。两项重叠时合并，按实际缺口重新计数。禁止只说“请提供更多信息”或原样贴出堆栈。
若暂时无法补充，给出上述排查顺序，不宣称已执行。
""",
        "examples/triage.md": f"""# 检查、比较与执行的分流

以“{request}”为例。{dispatch}。

| 用户怎么问 | 先做什么 | 给用户什么 |
|---|---|---|
| “为什么会这样？” | {case['answer']} | 原因候选及排除方法 |
| “两个版本选哪个？” | 先固定{evidence}的比较口径 | 每版证据和取舍，证据不足时保留待核项 |
| “一起修一下” | 先排查，核对范围与实际工具能力，再按原操作说明执行获准部分 | 已改范围、保留项和复查结果 |

遇到“{case['avoid']}”这类误操作风险，先保全原件。
工具不可用时，可在本地表格列出“对象代号、版本、证据、未确认项”，交给有相应权限的人用原工具复核。
""",
        "examples/clearance.md": f"""# 从内部预览到可交付版本

假设团队要{context['context']}。当前分工仅是“{request}”，不包含对外发布或替人签核。

1. **内部复查**　{context['check']}。把“{case['avoid']}”列为反例。
2. **共享副本**　先排除{context['redact']}。必要时以“样例甲”替代原标识，映射表留在授权环境。不要更改原件。
3. **使用范围**　{context['limits']}。查验已有许可的适用渠道、期限和允许交付的内容。

建议答复为“当前可提供脱敏核对意见。对外使用依据仍待确认，不把内部预览当作授权凭证”。
""",
    }
    return prefix, faq, files


def enrich_route(skill, cases):
    prefix, faq, files = materials(skill, cases)
    base = skill.parent
    original = base / "references/route-source.yaml"
    if original.exists() or any((base / key).exists() for key in files):
        raise ValueError(f"已存在路由资料 {skill}")
    _, header, body = skill.read_text(encoding="utf-8").split("---", 2)
    data = yaml.safe_load(header)
    description = data["description"]
    candidate = prefix + " " + description
    if len(candidate) > 1024:
        # 描述字段超限时，原文完整保留在入口首行和元数据副本中。
        candidate = prefix
        body = (
            "\n> 原始触发说明（完整保留）　" + " ".join(description.splitlines()) + body
        )
    data["description"] = candidate
    revised = "\n" + yaml.safe_dump(
        data, allow_unicode=True, sort_keys=False, width=3000
    )
    text = "---" + revised + "---" + body
    if len(text.splitlines()) >= 500:
        raise ValueError(f"入口超长 {skill}")
    original.write_text(header, encoding="utf-8", newline="\n")
    for key, value in files.items():
        path = base / key
        path.parent.mkdir(exist_ok=True)
        path.write_text(value, encoding="utf-8", newline="\n")
    with (base / "references/faq-deep.md").open(
        "a", encoding="utf-8", newline="\n"
    ) as f:
        f.write(faq)
    skill.write_text(text, encoding="utf-8", newline="\n")


def verify_route(skill, cases):
    prefix, faq, files = materials(skill, cases)
    folder = skill.parent
    _, header, body = skill.read_text(encoding="utf-8").split("---", 2)
    original = yaml.safe_load(
        (folder / "references/route-source.yaml").read_text(encoding="utf-8")
    )
    old = original.pop("description")
    current = yaml.safe_load(header)
    description = current.pop("description")
    if (
        current != original
        or not description.startswith(prefix)
        or (old not in description and " ".join(old.splitlines()) not in body)
    ):
        raise ValueError(f"原有信息或中文使用条件丢失 {skill}")
    if (
        not (folder / "references/faq-deep.md")
        .read_text(encoding="utf-8")
        .endswith(faq)
    ):
        raise ValueError(f"缺少交付问答 {skill}")
    for key, value in files.items():
        if (folder / key).read_text(encoding="utf-8") != value:
            raise ValueError(f"案例内容不一致 {skill} {key}")
