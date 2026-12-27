"""验证 DSH 发现索引和 ZCode 的 GitHub 源码归档限制。在验证仓根目录执行。"""

import argparse
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path

from build_preview import read, write
from stage_preview import REPO, SUBDIR


OFFICIAL = Path("market-release.json").exists()
MANIFEST = "market-release.json" if OFFICIAL else "preview-sources.json"
if OFFICIAL:
    SUBDIR = "plugins/market"


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def index(commit, timestamp):
    source = read(Path(MANIFEST))
    if (
        not re.fullmatch("[0-9a-f]{40}", commit)
        or not isinstance(timestamp, int)
        or timestamp <= 0
    ):
        raise ValueError("DSH 需要完整的提交和对应时间")
    url = REPO + ".git"
    titles = {
        p["name"]: p["interface"]["displayName"]
        for p in read(Path(".agents/plugins/marketplace.json"))["plugins"]
    }
    entries = []
    for name, info in source["plugins"].items():
        path = f"{SUBDIR}/{name}"
        package = read(Path(path) / "package.json")
        portable = read(Path(path) / "plugin.json")
        if (
            package["name"] != source["dsh"][name]
            or package["version"] != info["version"]
            or portable["version"] != info["version"]
            or info["path"] != "./" + path
        ):
            raise ValueError("DSH 组合包不符 " + name)
        entries.append(
            {
                "name": package["name"],
                "title": titles[name],
                "description": portable["description"],
                "repository": {"url": url},
                "versions": [
                    {
                        "version": info["version"],
                        "publishTimestamp": timestamp,
                        "source": {
                            "type": "git",
                            "url": url,
                            "commit": commit,
                            "path": path,
                        },
                    }
                ],
            }
        )
    return {"format": 1, "title": "Full AIGC Plugins" if OFFICIAL else "Full AIGC Plugins（验证版）", "plugins": entries}


def check_archive():
    with tempfile.TemporaryDirectory() as temp:
        archive = Path(temp) / "source.zip"
        subprocess.run(
            [
                "git",
                "archive",
                "--prefix=full-aigc-plugins-0000000/",
                "--format=zip",
                "-o",
                archive,
                "HEAD",
            ],
            check=True,
        )
        with zipfile.ZipFile(archive) as z:
            names = {n.split("/", 1)[1] for n in z.namelist()}
            size = archive.stat().st_size
            if len(z.infolist()) > 20000 or size > 200 * 1024**2:
                raise ValueError(f"ZCode 归档超限 {len(names)} 项，{size} 字节")
            expected = set(
                git("-c", "core.quotePath=false", "ls-files", "--", SUBDIR).splitlines()
            )
            # 以实际 UTF-8 路径比对，覆盖中文文件名。
            if not expected.issubset(names) or "marketplace.json" not in names:
                raise ValueError("归档缺少标准插件文件或市场索引")
            print(f"ZCode 归档 {len(names)} 项，{size} 字节")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pin", help="从本市场已提交的插件目录生成 DSH 索引")
    args = parser.parse_args()
    path = Path("dsh/market.json" if OFFICIAL else "dsh/preview.json")
    if args.pin:
        commit = git("rev-parse", "--verify", args.pin + "^{commit}")
        if git("remote", "get-url", "origin") != REPO + ".git" or git(
            "diff", "--name-only", commit, "--", SUBDIR, MANIFEST
        ):
            raise ValueError("仓库来源或固定提交的插件文件与当前版本不符")
        write(path, index(commit, int(git("show", "-s", "--format=%ct", commit))))
    actual = read(path)
    first = actual["plugins"][0]["versions"][0]
    if actual != index(first["source"]["commit"], first["publishTimestamp"]):
        raise ValueError("DSH 发现索引与市场不一致")
    print("DSH 组合包", len(actual["plugins"]))
    check_archive()
