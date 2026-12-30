"""市场预览的版本、包边界与技能保留测试。"""

import json
import tempfile
import unittest
from pathlib import Path

import build_preview as preview


class PreviewTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.pkg = self.out / "plugins/example"
        self.info = {"name": "example", "version": "1.2.3", "description": "示例插件"}
        preview.write(self.pkg / ".codex-plugin/plugin.json", self.info)
        preview.write(
            self.pkg / "plugin.json",
            dict(self.info, **{"$schema": preview.schema("plugin", "1.0.0")}),
        )
        self.skill = self.pkg / "skills/example-use/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text(
            "---\nname: example-use\ndescription: 需要示例时使用\n---\n# 说明\n完整保留\n"
        )

    def test_blender_codex_uses_native_manifest_without_touching_standard_package(self):
        from host_preview import codex_copy

        source = preview.ROOT / "plugins/preview/blender-design"
        dest = self.out / "codex/blender-design"
        original = (source / "plugin.json").read_bytes()
        codex_copy(source, dest)
        self.assertFalse((dest / "plugin.json").exists())
        self.assertEqual((source / "plugin.json").read_bytes(), original)
        native = preview.read(dest / ".codex-plugin/plugin.json")
        self.assertEqual(native["name"], "blender-design")
        self.assertEqual(native["version"], json.loads(original)["version"])
        server = preview.read(dest / native["mcpServers"])["mcpServers"]["partme_blender"]
        self.assertEqual(server["command"], "node")
        for path in (".codex-plugin/plugin.json", native["mcpServers"], server["args"][0],
                     "hooks/hooks.json", "scripts/plugin_mcp_adapter.py"):
            self.assertEqual((dest / path).read_bytes(), (source / path).read_bytes())
        self.assertEqual(
            {p.name for p in (dest / native["skills"]).iterdir() if (p / "SKILL.md").is_file()},
            {p.name for p in (source / "skills").iterdir() if (p / "SKILL.md").is_file()},
        )

    def test_blender_codex_rejects_missing_native_server_before_copy(self):
        from host_preview import codex_copy

        source = self.out / "standard/blender-design"
        dest = self.out / "codex/blender-design"
        info = dict(self.info, name="blender-design", displayName="Blender")
        preview.write(source / "plugin.json", info)
        preview.write(source / ".codex-plugin/plugin.json",
                      dict(info, mcpServers="./.codex-plugin/mcp.json"))
        for config in (None, {"mcpServers": {}}):
            with self.subTest(config=config):
                if config is not None:
                    preview.write(source / ".codex-plugin/mcp.json", config)
                with self.assertRaises(ValueError):
                    codex_copy(source, dest)
                self.assertFalse(dest.exists())

    def test_other_codex_packages_keep_their_root_manifest(self):
        from host_preview import codex_copy

        dest = self.out / "codex/example"
        preview.write(self.pkg / "plugin.json", dict(self.info, displayName="Example"))
        codex_copy(self.pkg, dest)
        self.assertEqual(preview.read(dest / "plugin.json")["name"], "example")
        self.assertTrue((dest / ".codex-plugin/plugin.json").is_file())

    def test_comfy_platform_pin(self):
        rel = "vendor/comfyui-mcp-server/requirements-pinned.txt"
        base = Path(__file__).resolve().parents[1] / "plugins"
        original = (base / "comfy-design" / rel).read_bytes()
        result = original.replace(b"pywin32==312", b'pywin32==312; sys_platform == "win32"')
        self.assertNotEqual(result, original)
        self.assertIn(b"mcp==1.9.4", result)
        lock = self.pkg / rel
        lock.parent.mkdir(parents=True)
        lock.write_bytes(original)
        preview.protect_comfy_platform(self.pkg)
        self.assertEqual(lock.read_bytes(), result)
        packaged = base / "preview/comfy-design" / rel
        if packaged.exists():
            self.assertEqual(packaged.read_bytes(), result)
        lock.write_bytes(original.replace(b"==312", b"==313"))
        with self.assertRaises(ValueError):
            preview.protect_comfy_platform(self.pkg)

    def test_review_language(self):
        from skill_guidance import instructions, resources

        for name, case in preview.CASES.items():
            for text in [instructions(**case), *resources(**case).values()]:
                self.assertNotIn("先先", text, name)

    def test_no_fake_servers_or_skill_loss(self):
        before = self.skill.read_bytes()
        item = preview.adapt(self.pkg)
        preview.catalogs(self.out, [item])
        self.assertEqual(self.skill.read_bytes(), before)
        self.assertFalse((self.pkg / "mcp.json").exists())
        for path in preview.HOSTS:
            self.assertEqual(preview.read(self.pkg / path)["name"], "example")
        for path in preview.MARKETS:
            self.assertEqual(len(preview.read(self.out / path)["plugins"]), 1)

    def test_mcp_roots_and_unknown_extensions(self):
        doc = preview.read(self.pkg / "plugin.json")
        doc["extensions"] = {"org.example": {"toggle": True}}
        preview.write(self.pkg / "plugin.json", doc)
        (self.pkg / "server.js").touch()
        preview.write(
            self.pkg / "mcp.json",
            {
                "$schema": preview.schema("mcp", "1.0.0"),
                "mcpServers": {
                    "server": {
                        "type": "stdio",
                        "command": "node",
                        "args": ["./server.js"],
                    }
                },
            },
        )
        preview.adapt(self.pkg)
        self.assertEqual(
            preview.read(self.pkg / "plugin.json")["extensions"], doc["extensions"]
        )
        self.assertEqual(
            preview.read(self.pkg / "mcp.json")["$schema"], preview.schema("mcp")
        )
        self.assertEqual(
            preview.read(self.pkg / ".mcp.json")["mcpServers"]["server"]["args"],
            ["${CLAUDE_PLUGIN_ROOT}/server.js"],
        )

    def test_reject_missing_and_escaping_server(self):
        for arg in ["./missing.js", "./../../../escape.js"]:
            preview.write(
                self.pkg / "mcp.json",
                {
                    "$schema": preview.schema("mcp", "1.0.0"),
                    "mcpServers": {
                        "server": {"type": "stdio", "command": "node", "args": [arg]}
                    },
                },
            )
            with self.assertRaises(ValueError):
                preview.adapt(self.pkg)

    def test_bad_name_and_yaml(self):
        for body in [
            "name: wrong\ndescription: test",
            "name: example-use\ndescription: bad: yaml",
        ]:
            self.skill.write_text("---\n" + body + "\n---\n# 楼层平面图")
            with self.assertRaises(ValueError):
                preview.adapt(self.pkg)

    def test_nonstandard_metadata_and_long_body_survive(self):
        folder = self.pkg / "skills/video-sync"
        folder.mkdir()
        file = folder / "SKILL.md"
        body = "# 既有操作\n" + ("保留每一条说明。\n" * 462)
        file.write_text(
            "---\nname: video-sync\ndescription: 镜头对齐\nversion: 1.0.0\nallowed-tools: [Read, Glob]\n---\n"
            + body
        )
        preview.adapt(self.pkg)
        data = preview.check_skill(file)
        self.assertEqual(data["metadata"]["version"], "1.0.0")
        self.assertEqual(data["allowed-tools"], "Read Glob")
        self.assertIn(body, file.read_text())
        self.assertLess(len(file.read_text().splitlines()), 500)
        self.assertIn("原片时间戳", (folder / "references/review-guide.md").read_text())
        self.assertIn(
            "version: 1.0.0",
            (folder / "references/original-frontmatter.yaml").read_text(),
        )

    def test_conflicting_reference_is_preserved(self):
        dest = self.pkg / "skills/video-sync"
        (dest / "references").mkdir(parents=True)
        (dest / "SKILL.md").write_text(
            "---\nname: video-sync\ndescription: 对齐镜头\n---\n# 说明\n"
        )
        original = dest / "references/anti-patterns.md"
        original.write_text("珍贵原文")
        with self.assertRaises(ValueError):
            preview.adapt(self.pkg)
        self.assertEqual(original.read_text(), "珍贵原文")

    def test_hooks_translate_context_and_never_execute_a_prompt(self):
        import subprocess
        import sys

        hook = self.pkg / "hooks/check_example_intent.py"
        hook.parent.mkdir()
        hook.write_text(
            'import json,sys\nif json.load(sys.stdin)["prompt"] == "测试": print("核对来源")\n'
        )
        native = {
            "hooks": {
                "UserPromptSubmit": [
                    {
                        "hooks": [
                            {
                                "type": "command",
                                "command": 'python3 "${CLAUDE_PLUGIN_ROOT}/hooks/check_example_intent.py"',
                            }
                        ]
                    }
                ]
            }
        }
        preview.write(hook.parent / "hooks.json", native)
        preview.adapt(self.pkg)
        self.assertEqual(preview.read(hook.parent / "hooks.json"), native)
        adapter = preview.read(self.pkg / "hooks.json")["hooks"]["UserPromptSubmit"][0]
        for prompt, expected in [("测试", "核对来源"), ("$(echo bad)", None)]:
            argv = [
                arg.replace("${PLUGIN_ROOT}", str(self.pkg)) for arg in adapter["args"]
            ]
            result = subprocess.run(
                [sys.executable, *argv],
                check=True,
                text=True,
                input=json.dumps(
                    {
                        "hook_event_name": "UserPromptSubmit",
                        "prompt": prompt,
                        "session_id": "fixture",
                        "cwd": "/",
                    }
                ),
                capture_output=True,
            )
            self.assertEqual(
                json.loads(result.stdout) if expected else result.stdout,
                {"additional_context": expected} if expected else "",
            )

    def test_lock_order_is_case_sensitive_on_windows(self):
        from pathlib import PureWindowsPath

        from preview_integrity import sorted_paths

        files = [
            PureWindowsPath(name)
            for name in ("assets/a", "SKILL.md", "assets-old/x", "README.md")
        ]
        self.assertEqual(
            [p.as_posix() for p in sorted_paths(files)],
            ["README.md", "SKILL.md", "assets/a", "assets-old/x"],
        )

    def test_blender_bootstrap_keeps_stdout_for_protocol(self):
        import ast

        scripts = self.pkg / "scripts"
        scripts.mkdir()
        launcher = scripts / "mcp_bootstrap.py"
        launcher.write_text(
            'subprocess.run([*command, "-m", "venv", str(staging)], check=True, timeout=120)\n'
            'subprocess.run([python, "-m", "pip", "install"], check=True, timeout=300,)\n'
        )
        preview.protect_blender_stdio(self.pkg)
        calls = ast.parse(launcher.read_text()).body
        for call in calls:
            values = {k.arg: ast.unparse(k.value) for k in call.value.keywords}
            self.assertEqual(values.get("stdout"), "sys.stderr")
            self.assertEqual(values.get("check"), "True")
        launcher.write_text("unexpected_bootstrap()")
        with self.assertRaises(ValueError):
            preview.protect_blender_stdio(self.pkg)

    def test_blender_read_only_guides_keep_their_own_lock(self):
        import hashlib
        from preview_integrity import digest, verify_lock

        root = self.out / "blender-design"
        dest = "vendor/upstream/el4cteo-blender-skills/skills/"
        skill = root / dest / "blender-test"
        skill.mkdir(parents=True)
        notice = skill.parent.parent / "LICENSE"
        notice.write_bytes(b"MIT License")
        entry = skill / "SKILL.md"
        entry.write_bytes(b"external guide")
        source = {"package": "el4cteo-blender-skills", "dest": dest,
                  "repo": "https://github.com/EL4CTEO/blender-skills.git",
                  "license": {"spdx": "MIT", "sha256": hashlib.sha256(notice.read_bytes()).hexdigest()},
                  "skills": [skill.name], "sha256": {skill.name: digest(skill)}}
        preview.write(root / "skills.lock.json", {"sources": [source]})
        verify_lock(root)
        entry.write_bytes(b"changed")
        with self.assertRaises(ValueError):
            verify_lock(root, package=True)
        entry.write_bytes(b"external guide")
        notice.write_bytes(b"modified")
        with self.assertRaises(ValueError):
            verify_lock(root)
        notice.write_bytes(b"MIT License")
        source["dest"] = "../other/"
        preview.write(root / "skills.lock.json", {"sources": [source]})
        with self.assertRaises(ValueError):
            verify_lock(root)

    def test_blender_checks_stdout_in_pinned_environment_module(self):
        import hashlib
        import zipfile

        root = self.out / "blender-design"
        (root / "scripts").mkdir(parents=True)
        (root / "scripts/mcp_bootstrap.py").write_text("env.install_sdk(version)\n")
        bundle = root / "addon.zip"

        def build(stream):
            with zipfile.ZipFile(bundle, "w") as z:
                z.writestr("partme_blender_mcp/mcp_environment.py",
                           'subprocess.run([*cmd, "-I", "-m", "venv", folder], check=True, stdout=sys.stderr)\n'
                           f'subprocess.run([python, "-I", "-m", "pip"], check=True, stdout={stream})\n')
            entry = {"path": bundle.name, "sha256": hashlib.sha256(bundle.read_bytes()).hexdigest()}
            preview.write(root / "runtime.lock.json", {"artifacts": {"managedAddon": entry}})

        build("sys.stderr")
        preview.protect_blender_stdio(root)
        with bundle.open("ab") as f:
            f.write(b"modified")
        with self.assertRaises(ValueError):
            preview.protect_blender_stdio(root)
        build("sys.stdout")
        with self.assertRaises(ValueError):
            preview.protect_blender_stdio(root)

    def test_field_examples_keep_the_original_and_reject_overwrites(self):
        from field_cases import extend, load_cases, validate

        name = "example-use"
        case = {name: load_cases()["blender-mcp-setup"]}
        old = self.skill.read_text()
        extend(self.skill, case)
        validate(self.skill, case)
        self.assertIn(old.split("---", 2)[-1], self.skill.read_text())
        with self.assertRaises(ValueError):
            extend(self.skill, case)
        answer = self.skill.parent / "examples/decision.md"
        answer.write_text("这是另一项技能的回答")
        with self.assertRaises(ValueError):
            validate(self.skill, case)
        with self.assertRaises(ValueError):
            extend(self.skill, {})

    def test_concrete_decisions_and_no_accidental_reruns(self):
        from field_cases import load_cases

        cases = load_cases()
        for key, mandatory in {
            "blender-background-jobs": ["4 帧", "解码"],
            "blender-procedural-modeling": ["九段", "10 厘米"],
            "comfy-harness": ["状态未知", "查重"],
            "dreamina-canvas-cli-text2audio": ["音乐模式", "不提交"],
            "dreamina-design-use": ["不上传", "不调用"],
            "easyeda-netlist-review": ["端点", "重命名"],
            "jianying-draft-schema": ["单位", "换算"],
            "maya-export-preview": ["50 帧", "两秒"],
            "video-factory-plan": ["63 秒", "减 3 秒"],
            "volcengine-design-use": ["转写", "合成"],
            "xuanji-tarot": ["缺失", "分开"],
        }.items():
            with self.subTest(skill=key):
                for fact in mandatory:
                    self.assertIn(fact, cases[key]["answer"])

    def test_gemini_uses_aggregate_git_root_without_server_collisions(self):
        from gemini_market import servers_for

        root = "${extensionPath}/plugins/preview/artist"
        servers = servers_for(
            "artist",
            {
                "stdio": {"command": "node", "args": ["${extensionPath}/start.mjs"]},
                "pkg": {
                    "command": "python3",
                    "args": ["-m", "scripts.main"],
                    "env": {"PYTHONPATH": "${extensionPath}"},
                },
                "remote": {"serverUrl": "https://example.test/mcp"},
            },
        )
        self.assertEqual(servers["stdio"]["args"], [root + "/start.mjs"])
        self.assertNotIn("env", servers["pkg"])
        self.assertEqual(servers["pkg"]["args"], ["-m", "scripts.main"])
        self.assertEqual(servers["pkg"]["cwd"], root)
        self.assertEqual(servers["remote"], {"httpUrl": "https://example.test/mcp"})
        with self.assertRaises(ValueError):
            servers_for(
                "artist",
                {"bad": {"serverUrl": "https://example.test/mcp", "command": "node"}},
            )
        with self.assertRaises(ValueError):
            servers_for("../bad", {})

    def test_gemini_python_module_uses_cwd_without_overriding_host_path(self):
        from gemini_market import servers_for

        module = {
            "command": "python3",
            "args": ["-m", "scripts.dreamina_mcp_server"],
            "env": {"PYTHONPATH": "${extensionPath}", "LANG": "zh_CN.UTF-8"},
        }
        actual = servers_for("dreamina-design", {"dreamina_design": module})
        self.assertEqual(actual["dreamina_design"]["env"]["LANG"], "zh_CN.UTF-8")
        self.assertEqual(
            actual["dreamina_design"]["cwd"],
            "${extensionPath}/plugins/preview/dreamina-design",
        )
        self.assertIn("PYTHONPATH", module["env"])

    def test_gemini_mcp_does_not_create_files_in_verified_extension(self):
        from gemini_market import servers_for

        for name, key in (("blender-design", "partme_blender"),
                          ("dreamina-design", "dreamina_design")):
            server = servers_for(name, {key: {"command": "python3"}})[key]
            self.assertEqual(server["env"]["PYTHONDONTWRITEBYTECODE"], "1")
        config = servers_for("comfy-design", {"comfy-mcp": {
            "command": "python3",
            "args": ["${extensionPath}/scripts/comfy_mcp_bootstrap.py"],
        }})["comfy-mcp"]
        self.assertEqual(config["args"], ["-B", "${extensionPath}/scripts/gemini_comfy.py"])

    def test_comfy_discovery_is_read_only_before_explicit_setup(self):
        import gemini_comfy as adapter

        source, runtime = self.out / "source", self.out / "runtime"
        vendor = source / "vendor/comfyui-mcp-server"
        vendor.mkdir(parents=True)
        (vendor / ".env.example").write_text("example")
        (vendor / ".env").write_text("private")
        (source / "scripts").mkdir()
        for name in ("setup_comfy_mcp.py", "comfy_mcp_bootstrap.py"):
            (source / "scripts" / name).write_text(
                "from pathlib import Path\nPath('local-state').touch()\n"
            )
        self.assertNotEqual(adapter.run(source, runtime, False), 0)
        self.assertFalse(runtime.exists())
        self.assertEqual(adapter.run(source, runtime, True), 0)
        self.assertFalse((runtime / "vendor/comfyui-mcp-server/.env").exists())
        self.assertEqual(adapter.run(source, runtime, False), 0)
        self.assertTrue((runtime / "local-state").exists())
        self.assertFalse((source / "local-state").exists())
        self.assertEqual((vendor / ".env").read_text(), "private")

    def test_localized_route_retains_source_and_validates_fallbacks(self):
        from field_cases import load_cases
        from local_routes import enrich_route, verify_route
        import yaml

        folder = self.out / "blender-design/skills/blender-ai-replication"
        folder.mkdir(parents=True)
        skill = folder / "SKILL.md"
        source = "Replicate 《清明上河图》 " + "detail " * 140
        body = "# 复刻\n保留所有原有流程。\n"
        skill.write_text("---\nname: blender-ai-replication\ndescription: '" +
                         source + "'\n---\n" + body, encoding="utf-8")
        faq = folder / "references/faq-deep.md"
        faq.parent.mkdir()
        faq.write_text("原有说明。\n", encoding="utf-8")
        cases = load_cases()
        enrich_route(skill, cases)
        verify_route(skill, cases)
        text = skill.read_text(encoding="utf-8")
        desc = yaml.safe_load(text.split("---", 2)[1])["description"]
        self.assertIn("参考图", desc)
        self.assertTrue(text.endswith(body))
        self.assertLessEqual(len(desc), 1024)
        self.assertIn(source, (folder / "references/route-source.yaml").read_text(encoding="utf-8"))
        self.assertIn("原有说明", faq.read_text(encoding="utf-8"))
        self.assertIn("商用", faq.read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            enrich_route(skill, cases)
        (folder / "examples/missing-input.md").write_text("空", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_route(skill, cases)

    def test_content_routes_cover_existing_cases_without_implied_email_tools(self):
        from local_routes import content_route

        product = content_route("product-marketing")
        self.assertIn("**copywriting**", product)
        self.assertIn(".agents/product-marketing.md", product)
        self.assertIn("不创建", product)
        audit = content_route("content-strategy")
        for expected in ("Content audit", "主题簇", "合并", "归档", "40%", "未知"):
            self.assertIn(expected, audit)
        for skill in ("copywriting", "social", "content-strategy"):
            hint = content_route(skill)
            self.assertIn("emails", hint)
            self.assertIn("未随本市场提供", hint)
            self.assertIn("不发送", hint)
        self.assertIn("missingInputs", content_route("content-harness"))
        self.assertEqual(content_route("blender-use"), "")

    def test_chinese_guide_keeps_source_and_refuses_drift(self):
        from chinese_guides import render

        old = "---\nname: example-use\ndescription: Old use\n---\n> 首段\n\n# Original\n\nAll operations.\n\n## 什么时候使用\n\n已有中文\n"
        source = "# Original\n\nAll operations.\n\n"
        digest = __import__("hashlib").sha256(source.encode()).hexdigest()
        text, archived = render(old, "# 中文指南\n\n使用全套操作。", digest,
                                "何时使用", "## 什么时候使用")
        self.assertIn("已有中文", text)
        self.assertIn("使用全套操作", text)
        self.assertIn("guide.original.md", text)
        self.assertEqual(archived, old)
        with self.assertRaises(ValueError):
            render(old.replace("operations", "commands"), "# 中文\n\n操作", digest,
                   "何时使用", "## 什么时候使用")
        with self.assertRaises(ValueError):
            render(old, "# 中文\n\n操作", digest, "何时使用", "## 无此段")

    def test_no_inline_credential_assignments(self):
        from chinese_guides import credential_examples

        raw = 'PARTME_BLENDER_REMOTE_TOKEN="dummy" python3 scripts/mcp_bootstrap.py ' + chr(92) + '\n  serve-remote streamable-http --host 127.0.0.1 --port 8901'
        for lang in ("en", "zh"):
            result = credential_examples(raw, lang)
            self.assertNotIn("dummy", result)
            self.assertIn("PARTME_BLENDER_REMOTE_TOKEN:?", result)
            self.assertIn("serve-remote streamable-http --host 127.0.0.1 --port 8901", result)
            with self.assertRaises(ValueError):
                credential_examples("no matching example", lang)


    def test_decision_paths_stop_on_conflict_and_keep_source_intact(self):
        from field_cases import load_cases
        from decision_paths import attach, verify

        skill = self.out / "blender-design/skills/blender-inspect/SKILL.md"
        skill.parent.mkdir(parents=True)
        original = "---\nname: blender-inspect\n---\n> [中文示例 · 示例](examples/decision.md)\n\n# 场景\n\n保留正文。\n"
        skill.write_text(original, encoding="utf-8")
        cases = load_cases()
        attach(skill, cases)
        self.assertEqual(verify(skill, cases), original)
        self.assertIn("不记录", skill.read_text(encoding="utf-8"))
        path = skill.parent / "references/diagnosis/decision.md"
        self.assertIn("外部纹理", path.read_text(encoding="utf-8"))
        self.assertIn("渲染和视口", path.read_text(encoding="utf-8"))
        outcome = skill.parent / "references/acceptance/compare.md"
        self.assertIn("相机", outcome.read_text(encoding="utf-8"))
        with self.assertRaises(ValueError):
            attach(skill, cases)
        outcome.write_text("不明结果", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify(skill, cases)

    def test_workflow_remains_complete_and_required(self):
        from workflow_routes import route_entry

        raw = "---\nname: social\ndescription: 中文触发。具体核对场景为“改“提纲”后核对”\n---\n> [中文示例 · 改“提纲”后核对](examples/decision.md)\n\n# Social\n\nLong instructions.\n"
        review = "## 快速开始\n\n[反例](anti-patterns.md)\n"
        new = route_entry(raw, review, "social")
        self.assertIn("workflow.full.md", new)
        self.assertIn("必须", new)
        self.assertIn("references/anti-patterns.md", new)
        self.assertIn("轮播", new)
        self.assertIn("中文触发。具体核对场景为“改“提纲”后核对”", new)
        with self.assertRaises(ValueError):
            route_entry(new, review, "social")

    def test_packaged_guides_resolve_in_single_skill(self):
        from portable_guides import adapt_links, verify_links

        home = self.out / "easyeda-api"
        doc = home / "upstream/format/index.md"
        doc.parent.mkdir(parents=True)
        nav = home / "references/bundled-official.md"
        nav.parent.mkdir()
        nav.write_text("[导航](../upstream/format/index.md)", encoding="utf-8")
        keys = ("project", "schematic", "pcb")
        raw = "\n".join(f"[{k}](/en/format/{k}/index/)" for k in keys)
        doc.write_text(raw, encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_links(home)
        with self.assertRaises(ValueError):
            adapt_links(home)
        self.assertEqual(doc.read_text(encoding="utf-8"), raw)
        for key in keys:
            target = doc.parent / key / "index.md"
            target.parent.mkdir()
            target.write_text(f"[图](/en/format/{key}/chart.md)", encoding="utf-8")
            target.with_name("chart.md").write_text("![图](/storage/images/chart.png)", encoding="utf-8")
        adapt_links(home)
        verify_links(home)
        self.assertEqual(doc.read_text(encoding="utf-8"), raw)
        copy = home / "references/format/index.md"
        for key in keys:
            self.assertIn(f"]({key}/index.md)", copy.read_text(encoding="utf-8"))
            chart = copy.parent / key / "chart.md"
            self.assertIn("未随包提供", chart.read_text(encoding="utf-8"))
        chart.write_text("错误", encoding="utf-8")
        with self.assertRaises(ValueError):
            verify_links(home)
        cms = self.out / "content-strategy"
        page = cms / "references/headless-cms.md"
        page.parent.mkdir(parents=True)
        page.write_text("\n".join(f"[{k}](../../../tools/integrations/{k}.md)" for k in
                                 ("sanity", "contentful", "strapi")), encoding="utf-8")
        adapt_links(cms)
        verify_links(cms)
        self.assertEqual(page.read_text(encoding="utf-8").count("](https://"), 3)
        with self.assertRaises(ValueError):
            adapt_links(cms)


class ComfyRuntimeTest(unittest.TestCase):
    def setUp(self):
        import importlib.util
        import os
        from unittest.mock import patch
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        env = patch.dict(os.environ, XDG_DATA_HOME=temp.name, LOCALAPPDATA=temp.name)
        env.start()
        self.addCleanup(env.stop)
        module = Path(__file__).parent / "templates/comfy_runtime.py"
        spec = importlib.util.spec_from_file_location("comfy_runtime", module)
        self.rt = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.rt)
        self.lock = self.base / "v1/requirements-pinned.txt"
        self.lock.parent.mkdir()
        self.lock.write_bytes(b"mcp==1.9.4\n")

    def test_reinstall_upgrade_and_abi(self):
        from unittest.mock import patch
        current = self.rt.location(self.lock)
        self.assertFalse(current.exists())
        self.assertFalse(current.is_relative_to(self.lock.parent))
        other = self.base / "v2/requirements-pinned.txt"
        other.parent.mkdir()
        other.write_bytes(self.lock.read_bytes())
        self.assertEqual(current, self.rt.location(other))
        with patch.object(self.rt.sysconfig, "get_platform", return_value="other"):
            self.assertNotEqual(current, self.rt.location(other))
        other.write_bytes(b"mcp==2.0.0\n")
        self.assertNotEqual(current, self.rt.location(other))

    def test_reject_partial_or_outside(self):
        data = self.rt.location(self.lock)
        self.assertIsNone(self.rt.ready(self.lock))
        self.assertFalse(data.exists())
        data.mkdir(parents=True)
        for value in ["../outside", "/tmp/x", "env-missing", ""]:
            (data / "active").write_text(value)
            self.assertIsNone(self.rt.ready(self.lock))

    def test_only_current_server_can_launch(self):
        import subprocess
        import sys
        for name in ("previous", "current"):
            folder = self.base / name / "src"
            folder.mkdir(parents=True)
            (folder / "__init__.py").touch()
            (folder / "__main__.py").write_text(f"print({name!r})")
            result = subprocess.check_output(self.rt.command(sys.executable), cwd=folder.parent, text=True)
            self.assertEqual(result.strip(), name)

    def test_failed_setup_preserves_pointer_and_does_not_relocate(self):
        from unittest.mock import patch
        data = self.rt.location(self.lock)
        data.mkdir(parents=True)
        active = data / "active"
        active.write_text("env-original")
        with patch.object(self.rt, "verified", return_value=None):
            self.assertNotEqual(self.rt.prepare(self.lock, lambda _: 1), 0)
            self.assertNotEqual(self.rt.prepare(self.lock, lambda _: 0), 0)
        self.assertEqual(active.read_text(), "env-original")
        self.assertEqual(list(data.iterdir()), [active])
        created = []

        def install(folder):
            created.append(folder)
            return 0

        with patch.object(self.rt, "verified", side_effect=lambda p, _: "python" if p in created else None):
            self.assertEqual(self.rt.prepare(self.lock, install), 0)
            self.assertEqual(self.rt.prepare(self.lock, install), 0)
        self.assertEqual(created, [data / active.read_text()])

    def test_reject_wrong_python_or_broken_dependency(self):
        import sys
        import subprocess
        py = self.rt.command(sys.executable)[0]
        check = subprocess.run([py, "-I", "-B", "-c", self.rt._VERIFY, self.lock, self.base / "wrong"],
                               capture_output=True)
        self.assertEqual(check.returncode, 1)

    def test_diagnostics_distinguish_missing_and_broken(self):
        self.assertEqual(self.rt.status(self.lock), "missing")
        data = self.rt.location(self.lock)
        data.mkdir(parents=True)
        (data / "active").write_text("env-damaged")
        self.assertEqual(self.rt.status(self.lock), "invalid")
