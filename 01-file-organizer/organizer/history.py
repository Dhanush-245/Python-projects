"""Remember the last run's moves so they can be undone."""
from __future__ import annotations

import json
import shutil
from pathlib import Path

from .utils import collision_safe_path

HISTORY_FILE = ".organizer_history.json"  # hidden, so the scanner skips it


def save(root: str | Path, moves: list[tuple[Path, Path]]) -> None:
    root = Path(root)
    data = [[str(s.relative_to(root)), str(d.relative_to(root))] for s, d in moves]
    (root / HISTORY_FILE).write_text(json.dumps(data), encoding="utf-8")


def undo(root: str | Path) -> int:
    """Move files from the last run back, never overwriting. Returns the count."""
    root = Path(root)
    history = root / HISTORY_FILE
    if not history.exists():
        return 0
    restored = 0
    for source, destination in reversed(json.loads(history.read_text(encoding="utf-8"))):
        moved = root / destination
        if not moved.exists():
            continue
        target = collision_safe_path(root / source)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(moved), str(target))
        restored += 1
    history.unlink()
    return restored
