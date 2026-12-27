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
TRIGGERS = table("chinese-triggers.tsv", "skill")
WORKED = table("worked-examples.tsv", "skill")
SCOPES = table("script-boundaries.tsv", "skill")
ARCHIVE = "operation.original.md"
DOC = "references/examples.md"
if (not (NOTES.keys() | TRIGGERS.keys() | SCOPES.keys()) <= EXAMPLES.keys()
        or WORKED.keys() != EXAMPLES.keys() or NOTES.keys() & TRIGGERS.keys()
        or PROFILES.keys() != LIMITS.keys()):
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
    w = WORKED[name]
    books = ""
    if name == "dreamina-prompt-text2image":
        books = """
## 选择即梦图片 3.0 资料

先读[提示词手册](jimeng-3.0-prompt-guide.md)组织主体、场景和构图。已经有初稿时，用[响应词典](jimeng-3.0-vocabulary.md)逐词比较画面影响。需要字体、风格和完整模板时，再看[专属词库](jimeng-3.0-word-library.md)。后两份部分词汇重合，比较时每次只替换一个词，保留原句和模型版本。
"""
    return f"""# {guide['question']}

下方是教学示例。用户只询问判断方法时，直接说明依据和局限，无须访问账号或运行任务。

**判断依据**　实际处理前先核对{guide['needs']}。下面按题中给定条件回答。

**示例答复**　{guide['reply']}

## 完整示范

**用户请求**　{w['brief']}

**检查过程**　{w['check']}

**交付答复**　{w['answer']}

**需求变化**　{w['switch']}
{books}
## 可以直接判断

1. **问做法**　“{guide['question']}”按上例给结论和理由。涉及假设时，先说假设再给建议。
2. **问另一个具体问题**　“{case['prompt']}”先排除“{case['avoid']}”的做法。可这样回答：“{case['answer']}”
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


CONTEXT = {
    "content-strategy": "按认知、考虑、决策、实施逐阶段核对关键词。补上实施后的使用问题，例如首次导入、团队培训与常见失败，并列出每类问题的依据。",
    "copy-editing": "快改时先给可用文案和删改依据，再指出原句缺少的具体收益、证据和按钮落点。",
    "copywriting": "完整首页要交代如何使用，并单列客户证据。缺少可核实的评价时只列取证需求，不编写客户引语。",
    "product-marketing": "询问是先按现有资料起草，还是逐节访谈。确认合并内容和写入范围后再保存，复查未改章节与原件一致。",
    "social": "同时说明如何批量备稿，例如周五选三个真实事件，集中整理获准素材和草稿，再按发布时间分别核实事实。",
}


def local_entry(name, raw, nav):
    _, header, body = raw.split("---", 2)
    meta = yaml.safe_load(header)
    user_request = body.split("> [中文示例 · ", 1)[1].split("](examples/decision.md)", 1)[0]
    marker = f"具体核对场景为“{user_request}”"
    prefix, found, _ = meta["description"].partition(marker)
    if not found:
        raise ValueError(f"需核实原触发条件 {name}")
    meta["description"] = prefix + marker + TRIGGERS[name]["when"] + "。"
    data = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False, width=3000)
    first, after = body.lstrip("\n").split("\n", 1)
    if name == "volcengine-tts-narration":
        after = after.replace("# Doubao TTS — Narration", "# 豆包语音合成旁白").replace(
            "Client: `scripts/volcengine_tts.py` (v3 unidirectional, resource 10029).",
            "调用 `scripts/volcengine_tts.py`，使用第三版单向接口和资源 10029。"
        ).replace("## Workflow", "## 旁白合成", 1).replace(
            "Preflight credentials (same family as ASR).",
            "先核实语音服务所需凭据是否已配置。它和语音识别使用同一类凭据，不要在对话中提交密钥。"
        ).replace(
            "Long text: chunk by sentence (~300 chars per call) and concatenate, or let the\n"
            "   caller split by `volcengine-asr-transcribe` utterance boundaries for 翻配.",
            "长文分句，每次约 300 字符，按顺序拼接。做翻配时也可按 `volcengine-asr-transcribe` 的话语边界切分。"
        ).replace("Verify: file exists, bytes > 0; report speaker/format/sample_rate.",
                  "确认文件存在、大小大于零，报告音色、格式和采样率（`speaker`、`format`、`sample_rate`）。"
        ).replace("## Speaker discipline", "## 音色选择")
    if name == "volcengine-image-generation":
        after = after.replace("# Seedream — Image Generation", "# 使用 Seedream 生成图片").replace(
            "Client: `scripts/volcengine_ark.py image` (OpenAI images shape, model\n"
            "`doubao-seedream-4-0-250828`).",
            "使用 `scripts/volcengine_ark.py image`。接口兼容 OpenAI 图像请求结构，模型为 `doubao-seedream-4-0-250828`。"
        ).replace("## Workflow", "## 图像生成", 1).replace(
            "Preflight: `ARK_API_KEY` present.", "先核实 `ARK_API_KEY` 是否已配置，不输出实际值。"
        ).replace("Reference-guided editing/组图:", "按参考图编辑或生成组图可用").replace(
            "Report saved paths + model + size.", "核实并报告保存位置、模型和图像尺寸。"
        ).replace("## Notes", "## 使用提示").replace(
            "`--seq` enables sequential 组图 (auto); text-key consistency across the set.",
            "`--seq` 启用自动连续组图。检查各图关键文字的一致性。"
        )
    titles = {
        "video-factory-judge": "评审视频工厂成片",
        "video-factory-plan": "制定视频剪辑方案",
        "video-factory-run": "执行已批准的剪辑计划",
        "video-factory-recover": "恢复中断的视频任务",
        "video-factory-use": "选择视频工厂功能",
    }
    if name in titles:
        after = re.sub(r"^# [^\n]+", "# " + titles[name], after, count=1, flags=re.M)
    link = f"> [对照原始触发条件、命令与完整工作流]({ARCHIVE})。下方保留操作步骤，参数有疑问时查阅原文。\n"
    return f"---\n{data}---\n{first}\n{nav}{link}{after}"


def navigation(skill):
    name = skill.parent.name
    profile = PROFILES[skill.parents[2].name]
    context = ""
    if name in CONTEXT:
        context = (
            "> 处理实际项目时，先在授权范围内检查 `.agents/product-marketing.md`，再查 `.claude/product-marketing.md` "
            "和这两个目录的旧名 `product-marketing-context.md`。有文件时先读现有版本。"
            "查过却未找到时，按已给事实起草并标明缺项。项目不可读时明确说明未查证，不虚构产品能力或声称已写入。"
            + CONTEXT[name] + "\n"
        )
    w = WORKED[name]
    scope = ""
    if name in SCOPES:
        row = SCOPES[name]
        scope = f"> **运行前核对**　{row['file']}　{row['scope']}\n"
    if name not in NOTES and name not in TRIGGERS:
        scope += f"> [查阅原始操作说明与示例]({ARCHIVE})\n"
    return (
        f"> [更多场景与判断依据 · {EXAMPLES[name]['question']}]({DOC})\n"
        + context + scope
        + f"> **团队示例**　{profile['context']}时，先核对{profile['input']}。在飞书表格中只填脱敏后的复核结论。\n"
        + f"> **问**　{w['brief']}　**示例答复**　{w['answer']}\n"
        + f"> [查看检查过程]({DOC}#完整示范)　{w['switch']}\n"
    )


LABELS = {
    "Gotchas": "操作误区", "Rules": "执行规则", "Workflow": "操作流程",
    "Validation checklist": "验收清单", "When to use": "适用情况",
    "Progressive disclosure": "按需查阅", "When to Use / Boundary": "适用条件和限制",
    "Security": "安全要求", "References": "参考资料", "Validation": "结果核验",
    "When to use and boundary": "适用范围", "Factory branch": "工厂流程分支",
    "Delivery": "交付内容", "Never do": "禁止操作", "Credentials (speech family)": "语音服务凭据",
    "Audio formats": "音频格式", "Debug": "排查故障", "video-sync": "视频与分镜同步",
    "video-shots": "视频分镜拆解",
}
REVIEW = {"Gotchas": "复核误区", "Rules": "复核规则", "Workflow": "复核步骤"}


def assemble(skill, raw):
    header, meta, body = _entry(skill, raw).split("---", 2)
    seen = set()

    def translate(match):
        if match[1] is None:
            return match[0]  # 保留代码围栏
        prefix, title = match[1], match[2]
        label = (REVIEW if title in seen else LABELS).get(title)
        if len(prefix) == 1 and title.startswith(("easyeda-", "JianYing ", "JianyingCraft ")):
            label = topic(skill, raw)[0]
        seen.add(title)
        return f"{prefix} {title} · {label}" if label else match[0]

    body = re.sub(r"^```.*?^```[^\n]*|^(#{1,4}) ([^\n]+)$", translate, body, flags=re.M | re.S)
    if skill.parent.name.startswith("xuanji-"):
        body = body.replace("hand off to the **", "转交 **").replace("** skill.", "** 技能。")
        body = body.replace("Install: ", "原技能安装命令（市场用户按名称调用即可）　")
    return "---".join((header, meta, body))


def _entry(skill, raw):
    name = skill.parent.name
    if hashlib.sha256(raw.encode()).hexdigest() != EXAMPLES[name]["sha256"]:
        raise ValueError(f"原始操作说明有变，需重新审校 {name}")
    nav = navigation(skill)
    start = raw.index("> [中文示例 · ")
    end = raw.index("\n", start) + 1
    if name in TRIGGERS:
        return local_entry(name, raw, nav)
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
    if set(cases) != set(EXAMPLES) or navigation(skill) in raw:
        raise ValueError(f"分流范围不符或重复构建 {name}")
    body = assemble(skill, raw)
    if len(body.splitlines()) >= 500 or len(body.split("---", 2)[2].encode()) >= 24000:
        raise ValueError(f"安装入口超出宿主范围 {name}")
    with (skill.parent / ARCHIVE).open("xb") as f:
        f.write(raw.encode())
    with (skill.parent / DOC).open("xb") as f:
        f.write(example(skill, raw, cases).encode())
    skill.write_bytes(body.encode())


def original_entry(skill, cases):
    text = skill.read_text(encoding="utf-8")
    raw = (skill.parent / ARCHIVE).read_text(encoding="utf-8")
    if (text != assemble(skill, raw)
            or (skill.parent / DOC).read_text(encoding="utf-8") != example(skill, raw, cases)):
        raise ValueError(f"分流入口与原稿不一致 {skill.parent.name}")
    return raw
