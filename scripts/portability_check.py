from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SCAN_DIRS = [ROOT / "src", ROOT / "scripts", ROOT / "configs"]
SCAN_FILES = [ROOT / "README.md", ROOT / "DATASET_SETUP.md", ROOT / "SETUP_PROJECT.bat", ROOT / "VERIFY_PROJECT.bat"]

patterns = [
    re.compile(r"[A-Za-z]:\\Users\\", re.I),
    re.compile(r"/home/[^/]+/"),
]

hits = []
files = []
for d in SCAN_DIRS:
    if d.exists():
        files.extend(p for p in d.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.name != "portability_check.py")
files.extend(p for p in SCAN_FILES if p.exists())

for p in files:
    if p.suffix.lower() not in {".py", ".md", ".yaml", ".yml", ".json", ".bat", ".ps1", ".txt"}:
        continue
    text = p.read_text(encoding="utf-8", errors="ignore")
    for rx in patterns:
        for m in rx.finditer(text):
            hits.append((str(p.relative_to(ROOT)), m.group(0)))

print("PORTABILITY_FILES_SCANNED", len(files))
print("HARDCODED_USER_PATH_HITS", len(hits))
for path, match in hits:
    print("HIT", path, match)
ok = not hits
print("PORTABILITY_CHECK_PASS", ok)
raise SystemExit(0 if ok else 1)
