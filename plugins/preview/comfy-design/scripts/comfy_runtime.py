"""用户目录只保存锁定依赖。每次启动均从当前市场包读取服务代码。"""

import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import sysconfig
import tempfile


def location(lock):
    var = "LOCALAPPDATA" if os.name == "nt" else "XDG_DATA_HOME"
    default = "AppData/Local" if os.name == "nt" else ".local/share"
    base = Path(os.getenv(var) or "")
    if not base.is_absolute():
        base = Path.home() / default
    abi = (sys.implementation.cache_tag, sysconfig.get_platform(), sysconfig.get_config_var("SOABI"))
    key = hashlib.sha256(repr(abi).encode() + Path(lock).read_bytes()).hexdigest()[:24]
    return base / "full-aigc-plugins" / "comfy-design" / key


def command(python):
    # 部分嵌入式 Python 不将 cwd 放进搜索路径。显式加载当前包，避免 editable 路径失效。
    return [str(python), "-I", "-B", "-c",
            "import os,runpy,sys; sys.path.insert(0,os.getcwd()); "
            "runpy.run_module('src',run_name='__main__',alter_sys=True)"]


_VERIFY = """
import sys, importlib.metadata as metadata
from pathlib import Path
if sys.prefix == sys.base_prefix or Path(sys.prefix).resolve() != Path(sys.argv[2]).resolve():
    sys.exit(1)
for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    pin, _, marker = line.partition(";")
    if marker.strip() == 'sys_platform == "win32"' and sys.platform != "win32":
        continue
    name, version = pin.strip().split("==")
    if metadata.version(name) != version:
        sys.exit(1)
import mcp.server, httpx, websockets, pydantic, loguru, dotenv
"""


def verified(directory, lock):
    python = directory / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file() or not (directory / "pyvenv.cfg").is_file():
        return None
    try:
        result = subprocess.run([str(python), "-I", "-B", "-c", _VERIFY, str(lock), str(directory)],
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=12)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return str(python) if result.returncode == 0 else None


def shared(lock):
    # 只跨启动器复用同一份依赖锁，使用 venv 自带的解释器，不混用 site-packages。
    digest = hashlib.sha256(Path(lock).read_bytes()).hexdigest()
    return location(lock).parent / ("runtime-" + digest)


def publish(base, lock):
    dest = shared(lock)
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as f:
        tmp = Path(f.name)
        f.write(base.name.encode("ascii"))
    try:
        tmp.replace(dest)
    finally:
        tmp.unlink(missing_ok=True)


def ready(lock):
    try:
        base = location(lock)
        if not (base / "active").exists():
            key = shared(lock).read_text(encoding="ascii")
            if not re.fullmatch(r"[a-f0-9]{24}", key):
                return None
            base = base.parent / key
        if base.is_symlink() or (base / "active").is_symlink():
            return None
        name = (base / "active").read_text(encoding="ascii")
        if not re.fullmatch(r"env-[a-z0-9_]{8,}", name):
            return None
        folder = base / name
        if folder.resolve().parent != base.resolve() or folder.is_symlink():
            return None
        return verified(folder, lock)
    except (OSError, UnicodeError, RuntimeError):
        return None


def status(lock):
    if ready(lock):
        return "ready"
    try:
        return "invalid" if (location(lock) / "active").exists() else "missing"
    except OSError:
        return "invalid"


def prepare(lock, install):
    """新建目录后不移动 venv，防止破坏解释器绝对路径。失败时不切换现有环境。"""
    import shutil
    base = location(lock)
    if ready(lock):
        if (base / "active").is_file():
            publish(base, lock)
        print("已复用通过校验的用户环境。")
        return 0
    base.mkdir(mode=0o700, parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix="env-", dir=base))
    pointer = base / (folder.name + ".tmp")
    published = False
    try:
        if install(folder) or not verified(folder, lock):
            print("环境未通过依赖校验，请检查安装输出及 Python 版本。", file=sys.stderr)
            return 1
        pointer.write_text(folder.name, encoding="ascii")
        pointer.replace(base / "active")
        published = True
        publish(base, lock)
        return 0
    finally:
        if not published:
            pointer.unlink(missing_ok=True)
            shutil.rmtree(folder, ignore_errors=True)
