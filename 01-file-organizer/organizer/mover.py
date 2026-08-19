from __future__ import annotations

import shutil
from pathlib import Path

from .categorizer import categorize
from .utils import collision_safe_path


class FileMover:
    def __init__(self, root: str | Path):
        self.root = Path(root)

    def destination_for(self, source: str | Path) -> Path:
        source_path = Path(source)
        return self.root / categorize(source_path) / source_path.name

    def move(self, source: str | Path, dry_run: bool = False) -> Path:
        source_path = Path(source)
        destination = collision_safe_path(self.destination_for(source_path))
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source_path), str(destination))
        return destination
