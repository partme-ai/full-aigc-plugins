"""main 的推送验证全部通过后，清理已合并的非主线分支。"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
from urllib.parse import urlencode


def api(path, *options):
    return json.loads(subprocess.check_output(
        ["gh", "api", "repos/{owner}/{repo}/" + path, *options], text=True))


def pages(path, key=None, **filters):
    query = urlencode(dict(filters, per_page=100))
    data = api(f"{path}?{query}", "--paginate", "--slurp")
    return [item for page in data for item in (page[key] if key else page)]


def green(runs, required):
    return any(r["path"] == required for r in runs) and all(
        r["status"] == "completed" and r["conclusion"] == "success" for r in runs)


def deletable_branch(name):
    # branches API 返回分支短名，拒绝直接传入完整引用。
    return bool(name) and name != "main" and not name.startswith("refs/")


def eligible(name, protected, busy):
    return deletable_branch(name) and not protected and name not in busy


def in_use(pulls):
    return {pr[side]["ref"] for pr in pulls for side in ("base", "head")}


def contains(tip, main):
    return tip == main or api(f"compare/{tip}...{main}?per_page=1")["status"] in ("ahead", "identical")


def merged(repo, name, tip, main):
    if contains(tip, main):
        return True
    # Squash 和 Rebase 会换提交 ID，必须同时核对来源、原分支末端和合并结果。
    owner = repo.split("/")[0]
    for pr in pages("pulls", state="closed", base="main", head=f"{owner}:{name}"):
        head = pr["head"]
        if (pr["merged_at"] and pr["base"]["ref"] == "main"
                and (head["repo"] or {}).get("full_name") == repo
                and head["ref"] == name and head["sha"] == tip
                and pr["merge_commit_sha"] and contains(pr["merge_commit_sha"], main)):
            return True
    return False


def delete(name, tip, cwd="."):
    if not deletable_branch(name):
        raise ValueError(f"拒绝删除 {name!r}")
    # pre-push 复核服务端通告的旧 SHA，后续并发更新由 Git 的引用事务拒绝。
    ref = "refs/heads/" + name
    with tempfile.TemporaryDirectory() as hooks:
        hook = Path(hooks) / "pre-push"
        hook.write_text("""#!/bin/sh
set -eu
read -r local_ref local_sha remote_ref remote_sha
test "$local_sha" = 0000000000000000000000000000000000000000
test "$remote_ref" = "$EXPECTED_REF"
test "$remote_sha" = "$EXPECTED_SHA"
! read -r extra
""")
        hook.chmod(0o700)
        subprocess.run(["git", "-c", "core.hooksPath=" + hooks, "push", "--delete", "origin", ref],
                       cwd=cwd, check=True, env=dict(os.environ, EXPECTED_REF=ref, EXPECTED_SHA=tip))


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    sha = os.environ["VALIDATED_SHA"]
    required = os.environ["MARKET_WORKFLOW"]
    if api("branches/main")["commit"]["sha"] != sha:
        print("main 已更新，等待新提交通过 CI。")
        return
    runs = pages("actions/runs", "workflow_runs", branch="main", event="push", head_sha=sha)
    if not green(runs, required):
        print("此次 main 推送的验证尚未全部成功，保留分支。")
        return
    busy = in_use(pages("pulls", state="open"))
    deleted = 0
    for branch in pages("branches"):
        name, tip = branch["name"], branch["commit"]["sha"]
        if not eligible(name, branch["protected"], busy) or not merged(repo, name, tip, sha):
            continue
        if api("branches/main")["commit"]["sha"] != sha:
            print("main 已更新，停止本次清理。")
            return
        if name in in_use(pages("pulls", state="open")):
            continue
        print(f"删除已合并分支 {name} @ {tip}", flush=True)
        delete(name, tip)
        deleted += 1
    print(f"main {sha} 的 {len(runs)} 项推送验证全部通过，已删除 {deleted} 个分支。")


if __name__ == "__main__":
    main()
