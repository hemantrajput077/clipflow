"""Background music helpers: pick a random track for a clip category, list all available tracks."""
import random
from pathlib import Path

from . import config

MOOD_MAP = {
    "funny": "funny",
    "fail": "dramatic",
    "clutch": "hype",
    "rage": "hype",
    "shock": "hype",
    "take": "chill",
    "story": "chill",
    "other": "chill",
}
EXTS = {".mp3", ".wav", ".ogg", ".m4a", ".flac"}


def pick(category: str) -> Path | None:
    """Return a random track path for this clip category, or None if the folder is empty."""
    folder = config.MUSIC_DIR / MOOD_MAP.get(category, "chill")
    tracks = [f for f in folder.glob("*") if f.suffix.lower() in EXTS] if folder.exists() else []
    return random.choice(tracks) if tracks else None


def resolve(music_ref: str) -> Path | None:
    """Turn a 'folder/filename' reference (from the UI) into a full path, or return None if invalid."""
    if not music_ref:
        return None
    parts = music_ref.replace("\\", "/").split("/", 1)
    if len(parts) != 2:
        return None
    folder, filename = parts
    path = config.MUSIC_DIR / folder / filename
    return path if path.exists() else None


def list_all() -> dict:
    """Return {folder_name: [sorted filenames]} for every non-empty music subfolder."""
    out = {}
    if not config.MUSIC_DIR.exists():
        return out
    for folder in sorted(config.MUSIC_DIR.iterdir()):
        if folder.is_dir():
            tracks = sorted(f.name for f in folder.glob("*") if f.suffix.lower() in EXTS)
            if tracks:
                out[folder.name] = tracks
    return out
