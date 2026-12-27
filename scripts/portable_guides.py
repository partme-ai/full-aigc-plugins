"""保留官方原始快照，生成带相对链接的离线阅读入口。"""

import os
import re

CMS = {
    "../../../tools/integrations/sanity.md": "https://www.sanity.io/docs/content-lake/how-queries-work",
    "../../../tools/integrations/contentful.md": "https://www.contentful.com/developers/docs/references/api-basics/",
    "../../../tools/integrations/strapi.md": "https://docs.strapi.io/cms/api/rest",
}


def documents(folder):
    source = folder / "upstream/format"
    dest = folder / "references/format"
    needed = {"project/index.md", "schematic/index.md", "pcb/index.md"}
    outputs = {}
    pending = ["index.md"]
    while pending:
        name = pending.pop()
        if dest / name in outputs:
            continue
        text = (source / name).read_text(encoding="utf-8")

        def relocate(match):
            relative = match[1]
            if relative.endswith("/index/"):
                relative = relative[:-1] + ".md"
            target = source / relative
            if (
                not target.resolve().is_relative_to(source.resolve())
                or not target.is_file()
            ):
                raise ValueError(f"缺少随包参考 {target}")
            if "/en/format/" in target.read_text(
                encoding="utf-8"
            ) or "/storage/images/" in target.read_text(encoding="utf-8"):
                pending.append(relative)
                target = dest / relative
            link = os.path.relpath(target, (dest / name).parent).replace(os.sep, "/")
            return f"]({link})"

        text = re.sub(r"\]\(/en/format/([a-z0-9_./-]+)\)", relocate, text)
        text = re.sub(
            r"!\[([^\]]*)\]\((/storage/images/[^)]+)\)",
            r"原站插图「\1」未随包提供。原路径 "
            + chr(96)
            + r"\2"
            + chr(96)
            + "。可从[格式总览](../index.md)查阅官方 V3 文档。",
            text,
        )
        if "](/" in text:
            raise ValueError(f"存在未处理的原站路径 {name}")
        outputs[dest / name] = text
    if not all(dest / key in outputs for key in needed):
        raise ValueError("缺少格式分类")
    return outputs


def process(folder, update):
    if folder.name == "easyeda-api":
        outputs = documents(folder)
        doc = folder / "references/bundled-official.md"
        links = {"../upstream/format/index.md": "format/index.md"}
    elif folder.name == "content-strategy":
        outputs = {}
        doc = folder / "references/headless-cms.md"
        links = CMS
    else:
        return
    text = doc.read_text(encoding="utf-8")
    for old, new in links.items():
        before = f"]({old})"
        after = f"]({new})"
        if update:
            if text.count(before) != 1:
                raise ValueError(f"原链接已变化 {doc} {old}")
            text = text.replace(before, after)
        if before in text or text.count(after) != 1:
            raise ValueError(f"不可移植的链接 {doc} {new}")
    if update:
        if any(path.exists() for path in outputs):
            raise ValueError("不能覆盖已有格式文档")
        for path, body in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8", newline="\n")
        doc.write_text(text, encoding="utf-8", newline="\n")
    elif any(
        not p.is_file() or p.read_text(encoding="utf-8") != body
        for p, body in outputs.items()
    ):
        raise ValueError("离线阅读文档与上游原文不匹配")


def adapt_links(folder):
    process(folder, True)


def verify_links(folder):
    process(folder, False)
