# 경로/파일 I/O, 캐시
## src.utils/io.py

from __future__ import annotations
import os
from pathlib import Path

def ensure_dir(path: str | Path) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

def make_path(*parts: str) -> Path:
    return Path(os.path.join(*parts))