"""面向实际请求的中文判断示例。分发时保留原文，在入口处补充独立阅读路径。"""

import csv
import hashlib
import re
import shutil
from pathlib import Path

from build_preview import read, write
from preview_integrity import verify_lock

RELATIVE = "examples/decision.md"


def load_cases():
    cases = {}
    used = set()
    with (
        Path(__file__)
        .with_name("field-cases.tsv")
        .open(encoding="utf-8", newline="") as f
    ):
        for row in csv.DictReader(f, delimiter="\t"):
            name = row.pop("skill")
            if (
                not re.fullmatch("[a-z0-9-]+", name)
                or name in cases
                or set(row) != {"prompt", "answer", "avoid"}
            ):
                raise ValueError(f"技能名重复或格式错误 {name}")
            for value in row.values():
                if not value or value in used or not re.search("[一-龥]", value):
                    raise ValueError(f"缺少中文案例或案例重复 {name}")
                used.add(value)
            cases[name] = row
    return cases


def render(skill, cases):
    case = cases.get(skill.parent.name)
    if not case:
        raise ValueError(f"未找到技能对应的决策示例 {skill}")
    title = case["prompt"]
    link = f"> [中文示例 · {title}]({RELATIVE}) 默认用中文解释判断与缺项，保留原命令和字段名。示例仅作说明，不代表已执行或已获授权。\n"
    example = f"""# {title}

## 可以怎样答复

{case["answer"]}

## 应避免的做法

不要{case["avoid"]}。

## 在自己的项目中使用

只问方法时，说明判断依据和可选方案，不改文件或提交任务。若用户希望实际操作，先对照[技能说明](../SKILL.md)中的前置条件、工具和授权范围。请求与示例只有表面相似时，以实际目标和输入为准。

个人使用可指定要保留的内容和输出格式。团队复核时，先给结论和影响范围，再按“已确认、待核实、下一步”列出证据。缺材料时说明具体缺什么、可从哪里取得，先给不依赖该材料的部分。不要在答复中暴露凭据或原始个人信息。
"""
    return link, example


def insert(text, link):
    header, sep, body = text.partition("\n---\n")
    if not sep or not header.startswith("---\n") or RELATIVE in body:
        raise ValueError("缺少标准元数据边界或重复插入决策示例")
    addition = link if body.startswith("\n") else link + "\n"
    result = header + sep + addition + body
    if len(result.splitlines()) >= 500:
        raise ValueError("添加示例后技能入口过长")
    return result


def extend(skill, cases):
    link, example = render(skill, cases)
    target = skill.parent / RELATIVE
    updated = insert(skill.read_text(encoding="utf-8"), link)
    if target.exists():
        raise ValueError(f"保留现有示例 {target}")
    target.parent.mkdir(exist_ok=True)
    target.write_text(example, encoding="utf-8", newline="\n")
    skill.write_text(updated, encoding="utf-8", newline="\n")


def validate(skill, cases):
    link, example = render(skill, cases)
    text = skill.read_text(encoding="utf-8")
    if (
        text.count(link) != 1
        or (skill.parent / RELATIVE).read_text(encoding="utf-8") != example
    ):
        raise ValueError(f"案例缺失或对应错误 {skill}")


def package_cases(root, cases):
    from local_routes import enrich_route, verify_route, materials
    from chinese_guides import localize
    from business_examples import attach_business
    from decision_paths import attach
    from workflow_routes import attach_workflow
    from portable_guides import adapt_links

    verify_lock(root)
    path = root / "ai.partme/review-changes.json"
    changes = read(path) if path.is_file() else {}
    for file in sorted(root.glob("skills/*/SKILL.md")):
        before = hashlib.sha256(file.read_bytes()).hexdigest()
        item = changes.setdefault(file.parent.name, {"source": before})
        adapt_links(file.parent)
        extend(file, cases)
        enrich_route(file, cases)
        localize(file, materials(file, cases)[0])
        attach_workflow(file)
        attach(file, cases)
        attach_business(file, cases)
        verify_route(file, cases, packaged=True)
        item["packaged"] = hashlib.sha256(file.read_bytes()).hexdigest()
    write(path, changes)
    original = root / "ai.partme/upstream-skills.lock.json"
    if original.exists():
        shutil.copyfile(original, root / "skills.lock.json")
    verify_lock(root, package=True)
