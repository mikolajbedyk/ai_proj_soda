"""Resource path resolution supporting both source execution and PyInstaller bundles."""

from pathlib import Path
import sys


def get_base_dir() -> Path:
    """Return the root directory for bundled or source resources."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent


def get_resource_path(*parts: str) -> Path:
    """Resolve a path relative to the project root (or PyInstaller _MEIPASS)."""
    return get_base_dir().joinpath(*parts)
