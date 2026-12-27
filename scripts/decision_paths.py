"""在原文之前提供按需打开的故障判断与交付对照，校验时逐字还原。"""

import csv
import re
from pathlib import Path

from first_response import insert, restore
from local_routes import PROFILES, REVIEWS

with Path(__file__).with_name("comparison-cases.tsv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
    TRIALS = {r["plugin"]: r for r in rows}
    if len(rows) != len(TRIALS) or TRIALS.keys() != PROFILES.keys():
        raise ValueError("插件对照样例重复或缺失")


def documents(skill, cases):
    plugin = skill.parents[2].name
    name = skill.parent.name
    profile = PROFILES[plugin]
    trial = TRIALS[plugin]
    case = cases[name]
    if plugin == "easyeda":
        source = skill.read_text(encoding="utf-8")
        evidence = re.search(r"^需要明确：(.+)", source, re.M)[1].rstrip("。")
        risks = source.split("## 容易出错的地方", 1)[1].split("\n## ", 1)[0]
        risk = risks.strip()
        recovery = source.split("## 验证结果", 1)[1].split("\n## ", 1)[0].strip()
    else:
        review = REVIEWS[name]
        evidence = review["evidence"]
        risk = "- " + review["failure"] + "。"
        recovery = review["recovery"] + "。"
    diagnosis = "references/diagnosis/decision.md"
    compare = "references/acceptance/compare.md"
    intro = (
        f"\n> [排查具体问题]({diagnosis}) · [比较两版结果]({compare})。"
        f"对外答复不记录凭据，不披露{profile['redact']}。"
        "每个判断附依据，无法证实的内容标为待核，禁止编造。\n"
    )
    if name == "papercraft-stop-motion-explainer":
        intro = intro.strip()
    return intro, {
        diagnosis: f"""# {case['prompt']}

先区分用户看到的现象和工具实际返回的结果。只读核对时不改动原件。

## 先给可用答复

{case['answer']}

## 根据证据决定如何继续

- **没有可读取的记录**　可直接答复“目前缺少能核实这次情况的记录。请从{profile['where']}提供与问题相关的脱敏片段，重点保留{evidence}。”已给出的部分不再索取。缺少工具或访问权限时说明哪一步未能读取，不把读取失败解释成空结果。
- **记录不一致**　检查{trial['condition']}。只取与当前问题有关的项，标出无法比较的两处来源。参照[对照练习](../acceptance/compare.md)区分输入变化与结果变化。
- **记录一致**　先按上面的答复核实，再排除下列误判，列出能让结论发生变化的证据。

{risk}
- 应避免的另一种做法是{case['avoid']}。

## 复查依据

{recovery}

按“已知事实、仍缺的证据、下一步”答复。涉及写入时先确认具体对象和授权。{trial['excluded']}。
""",
        compare: f"""# {profile['label']} 的版本对照与交付判断

## 当前任务先查什么

围绕“{case['prompt']}”核对{evidence}。只问操作方法时直接说明步骤。要判断两个实际版本时，按以下顺序记录。

| 状态 | 可交付内容 | 判定依据 |
|---|---|---|
| 只有一版 | 单版观察和待核项 | 缺少另一版时不能声称改进或退步 |
| 两版基准不同 | 差异来源与复查条件 | 对照{trial['condition']}，保留有差异的字段 |
| 两版可以比较 | 每版证据、取舍及仍未确认的部分 | 重点排除“{case['avoid']}”带来的误判 |

## 同一插件的对照练习

以下为独立的教学样例，仅在对应业务场景适用，不能作为本次操作结果。

**给定条件**　{trial['trial']}。

**判断与理由**　{trial['result']}。

**如果用途变化**　{trial['excluded']}。

## 对外答复前

{profile['choice']}。对外只保留复查所需的对象代号和观察值。{profile['limits']}。回到[具体问题的排查步骤](../diagnosis/decision.md)。
""",
    }


def attach(skill, cases):
    intro, files = documents(skill, cases)
    raw = skill.read_text(encoding="utf-8")
    start = raw.index("\n> [中文示例 · ")
    end = raw.index("\n", start + 1) + 1
    if not intro.startswith("\n") and raw[end : end + 1] != "\n":
        raise ValueError("入口缺少可用空行")
    new = insert(raw[:end] + intro + raw[end:], skill.parent.name)
    if (
        intro in raw
        or len(new.splitlines()) >= 500
        or any((skill.parent / key).exists() for key in files)
    ):
        raise ValueError(f"对照说明已存在或入口超长 {skill}")
    for key, data in files.items():
        path = skill.parent / key
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8", newline="\n")
    skill.write_text(new, encoding="utf-8", newline="\n")


def verify(skill, cases, raw=None):
    intro, files = documents(skill, cases)
    if raw is None:
        raw = skill.read_text(encoding="utf-8")
    if raw.count(intro) != 1 or any(
        (skill.parent / key).read_text(encoding="utf-8") != value
        for key, value in files.items()
    ):
        raise ValueError(f"任务分流、风险或复核说明不符 {skill}")
    return restore(raw, skill.parent.name).replace(intro, "", 1)
