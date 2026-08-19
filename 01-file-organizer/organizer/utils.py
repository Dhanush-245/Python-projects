from pathlib import Path


def collision_safe_path(destination: Path) -> Path:
    """Return an unused destination without overwriting an existing file."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(f"{destination.stem}_{counter}{destination.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1
