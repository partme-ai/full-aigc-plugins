"""在独立目录用正式渠道的三份锁定索引执行原有发布检查，不改动当前市场。"""

import json
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = (
    ".agents/plugins/marketplace.json",
    "marketplace.json",
    "kimi-marketplace.json",
)


def run(folder):
    for script in (
        ["scripts/sync-marketplaces.mjs", "--catalog-only"],
        ["scripts/validate-dsh-index.mjs"],
        ["scripts/sync-codex-local-manifests.mjs"],
        ["scripts/build-local-marketplace.mjs"],
        [
            "--test",
            "scripts/codex-marketplace-localization.test.mjs",
            "scripts/craft-marketplace-installation.test.mjs",
            "scripts/marketplace-readme.test.mjs",
        ],
    ):
        subprocess.run(["node", *script], cwd=folder, check=True)


def main():
    if not any((ROOT / f).is_file() for f in ("preview-sources.json", "market-release.json")):
        run(ROOT)
        return
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp)
        for path in ("catalog.json", "README.md", "README.en.md"):
            shutil.copyfile(ROOT / path, out / path)
        for path in ("scripts", "candidate-marketplace", "docs", "dsh"):
            shutil.copytree(ROOT / path, out / path)
        for path in INDEX:
            (out / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "channels/production" / path, out / path)
        for plugin in json.loads((ROOT / "catalog.json").read_text())["plugins"]:
            path = Path("plugins") / plugin["id"]
            shutil.copytree(ROOT / path, out / path)
        run(out)


if __name__ == "__main__":
    main()
