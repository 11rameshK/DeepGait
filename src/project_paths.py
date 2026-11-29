import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def _resolve_env(name, fallback):
    value = os.environ.get(name)
    if value:
        return Path(value).expanduser().resolve()
    return Path(fallback).expanduser().resolve()

CASIAB_RAW = _resolve_env("DEEPGAIT_CASIAB_RAW", PROJECT_ROOT.parent / "CASIA-B")
CASIAB_PKL = _resolve_env("DEEPGAIT_CASIAB_PKL", PROJECT_ROOT.parent / "CASIA-B-pkl")
CASIAB_ARCHIVES = _resolve_env(
    "DEEPGAIT_CASIAB_ARCHIVES",
    PROJECT_ROOT.parent / "GaitDatasetB-silh" / "GaitDatasetB-silh",
)
OUTPUTS = PROJECT_ROOT / "outputs"
DOCS = PROJECT_ROOT / "docs"
