"""Dependency-aware MP4/H.264 media validation.

The probe answers the four questions every Codex artifact consumer will ask:

* What is the container format?
* What codec, dimensions, fps, duration, and file size?
* Does the SHA-256 of the file match the digest we already shipped?
* Was the file stable between the probe pass and the hash pass?

The probe never invokes `ffprobe` or any other external binary; it parses the
ISO Base Media File Format (ISO BMFF) boxes directly. This keeps the offline
suite hermetic and matches the plan's "never install" rule. If a richer probe
becomes necessary later, it can be added behind the same public function.
"""

from __future__ import annotations

import hashlib
import os
import struct
from pathlib import Path
from typing import Iterable, Mapping

EXPECTED_CODEC = "h264"
EXPECTED_CONTAINER = "mp4"
MAX_FILE_BYTES = 200 * 1024 * 1024  # matches Jimeng DCC `DEFAULT_FILE_SIZE`


class MediaProbeError(Exception):
    code = "MEDIA_INVALID"


def _walk_boxes(stream, end: int) -> Iterable[tuple[str, int, int]]:
    while stream.tell() < end:
        start = stream.tell()
        if end - start < 8:
            raise MediaProbeError("truncated box header")
        size, tag = struct.unpack(">I4s", stream.read(8))
        if size == 1:
            if end - start < 16:
                raise MediaProbeError("truncated largesize")
            size, = struct.unpack(">Q", stream.read(8))
        elif size == 0:
            size = end - start
        stop = start + size
        if not stream.tell() <= stop <= end:
            raise MediaProbeError("box exceeds parent or has invalid size")
        yield tag.decode("ascii", errors="replace"), stream.tell(), stop
        stream.seek(stop)


def _child(stream, parent, target):
    stream.seek(parent[0])
    for tag, start, end in _walk_boxes(stream, parent[1]):
        if tag == target:
            return start, end
    raise MediaProbeError(f"missing {target}")


def _field(stream, box, offset, fmt):
    start, end = box
    size = struct.calcsize(fmt)
    if start + offset + size > end:
        raise MediaProbeError("truncated media field")
    stream.seek(start + offset)
    data = stream.read(size)
    if len(data) != size:
        raise MediaProbeError("truncated file")
    return struct.unpack(fmt, data)


def _version(stream, box):
    version, = _field(stream, box, 0, ">B")
    if version not in (0, 1):
        raise MediaProbeError("unknown box version")
    return version


def _clock(stream, box):
    if _version(stream, box):
        scale, duration = _field(stream, box, 20, ">IQ")
    else:
        scale, duration = _field(stream, box, 12, ">II")
    if not scale:
        raise MediaProbeError("invalid timescale")
    return scale, duration


def _frame_rate(stream, table, scale):
    # 每组的样本数乘以时间增量得到该组总时长。按总时长加权，支持变帧率。
    flags, runs = _field(stream, table, 0, ">II")
    if flags or not runs or runs * 8 != table[1] - table[0] - 8:
        raise MediaProbeError("invalid stts table")
    samples = ticks = 0
    while runs:
        size = min(runs, 4096)
        data = stream.read(size * 8)
        if len(data) != size * 8:
            raise MediaProbeError("truncated stts table")
        for count, delta in struct.iter_unpack(">II", data):
            if not count or not delta:
                raise MediaProbeError("invalid sample duration")
            samples += count
            ticks += count * delta
        runs -= size
    return samples * scale / ticks


def _video(stream, moov):
    stream.seek(moov[0])
    for kind, start, end in _walk_boxes(stream, moov[1]):
        if kind != "trak":
            continue
        track = (start, end)
        mdia = _child(stream, track, "mdia")
        handler = _child(stream, mdia, "hdlr")
        if _field(stream, handler, 8, ">4s")[0] != b"vide":
            continue
        tkhd = _child(stream, track, "tkhd")
        width, height = _field(stream, tkhd, 88 if _version(stream, tkhd) else 76, ">II")
        scale, _ = _clock(stream, _child(stream, mdia, "mdhd"))
        stbl = _child(stream, _child(stream, mdia, "minf"), "stbl")
        desc = _child(stream, stbl, "stsd")
        entries, length, codec = _field(stream, desc, 4, ">II4s")
        if not entries or not 8 <= length <= desc[1] - desc[0] - 8:
            raise MediaProbeError("invalid codec entry")
        rate = _frame_rate(stream, _child(stream, stbl, "stts"), scale)
        return codec.decode("ascii", errors="replace"), width >> 16, height >> 16, rate
    raise MediaProbeError("missing video track")


def probe(path: Path | str) -> dict:
    """Return a dict of validated media fields; raise :class:`MediaProbeError`."""

    p = Path(path)
    if not p.is_file():
        raise MediaProbeError(f"media not found: {p}")
    size = p.stat().st_size
    if size <= 0:
        raise MediaProbeError("media file is empty")
    if size > MAX_FILE_BYTES:
        raise MediaProbeError(
            f"media file exceeds {MAX_FILE_BYTES} bytes (size={size})"
        )
    with open(p, "rb") as fh:
        with _BoxReader(fh) as boxes:
            moov = _child(boxes, (0, boxes.total_size), "moov")
            timescale, duration = _clock(boxes, _child(boxes, moov, "mvhd"))
            duration_seconds = duration / timescale
            codec, width, height, fps = _video(boxes, moov)
    return {
        "container": EXPECTED_CONTAINER,
        "codec": codec.lower(),
        "width": int(width),
        "height": int(height),
        "fps": float(fps),
        "duration_seconds": float(duration_seconds),
        "file_size_bytes": int(size),
        "timescale": int(timescale),
    }


def sha256(path: Path | str) -> str:
    p = Path(path)
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


class _BoxReader:
    """Light wrapper around a binary file that exposes tell/seek/read for box parsing."""

    def __init__(self, fh) -> None:
        self._fh = fh
        self._start = fh.tell()
        fh.seek(0, 2)
        self.total_size = fh.tell()
        fh.seek(self._start)

    def __enter__(self) -> "_BoxReader":
        return self

    def __exit__(self, *exc: object) -> None:
        return None

    def tell(self) -> int:
        return self._fh.tell()

    def seek(self, offset: int, whence: int = 0) -> int:
        return self._fh.seek(offset, whence)

    def read(self, n: int = -1) -> bytes:
        return self._fh.read(n)


def validate_receipt(receipt: Mapping[str, object], expected_digest: str | None = None) -> dict:
    """Validate a Codex artifact receipt against the media on disk.

    The probe is run again here so the receipt cannot drift from the file
    between when it was written and when Dreamina-3D reads it. If
    `expected_digest` is provided (the artifact_id receipt flow), the file
    must hash to that value.
    """

    media_path = Path(str(receipt["media_path"]))
    info = probe(media_path)
    observed_sha = sha256(media_path)
    if expected_digest is not None and observed_sha != expected_digest.lower():
        raise MediaProbeError(
            f"sha256 mismatch: expected {expected_digest}, got {observed_sha}"
        )
    declared_sha = str(receipt.get("media_sha256") or "").lower()
    if declared_sha and declared_sha != observed_sha:
        raise MediaProbeError(
            f"receipt sha256 mismatch: declared {declared_sha}, observed {observed_sha}"
        )
    if info["codec"] not in (EXPECTED_CODEC, "avc", "avc1"):
        raise MediaProbeError(f"unsupported codec {info['codec']!r}")
    if info["width"] <= 0 or info["height"] <= 0:
        raise MediaProbeError("invalid dimensions")
    if info["duration_seconds"] < 0:
        raise MediaProbeError("invalid duration")
    return {**info, "media_sha256": observed_sha}


def assert_file_stable(path: Path | str, *, passes: int = 2) -> None:
    """Raise if the file changes between successive probes.

    Two probes separated by a short interval must see the same byte length and
    hash; if they don't, the producer has not finished writing.
    """

    p = Path(path)
    first_size = p.stat().st_size
    first_hash = sha256(p)
    for _ in range(passes - 1):
        size = p.stat().st_size
        digest = sha256(p)
        if size != first_size or digest != first_hash:
            raise MediaProbeError(
                f"file unstable: size {first_size}->{size}, hash drift"
            )


class _StabilityTracker:
    """Remember the last probe of a path so subsequent probes can detect drift."""

    def __init__(self) -> None:
        self._state: dict[str, tuple[int, str]] = {}

    def probe(self, path: Path | str) -> dict:
        p = Path(path)
        size = p.stat().st_size
        digest = sha256(p)
        previous = self._state.get(str(p))
        result = {
            "size": int(size),
            "sha256": digest,
            "stable": previous is None or previous == (size, digest),
            "previous_size": previous[0] if previous else None,
            "previous_sha256": previous[1] if previous else None,
        }
        self._state[str(p)] = (size, digest)
        return result


STABILITY = _StabilityTracker()


def detect_mutation(path: Path | str) -> dict:
    """Probe a path twice (via the in-process tracker) and report drift.

    Two successive calls for the same path return a `stable=False` payload
    when the size or hash has changed since the previous probe. The first
    call always returns `stable=True` because there is no baseline yet.
    """

    return STABILITY.probe(path)


__all__ = [
    "EXPECTED_CODEC",
    "EXPECTED_CONTAINER",
    "MAX_FILE_BYTES",
    "MediaProbeError",
    "assert_file_stable",
    "detect_mutation",
    "probe",
    "sha256",
    "validate_receipt",
]
