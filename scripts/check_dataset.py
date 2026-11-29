import sys, json, argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from project_paths import CASIAB_RAW, CASIAB_PKL

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=str(CASIAB_RAW))
    ap.add_argument("--data", default=str(CASIAB_PKL))
    args = ap.parse_args()

    raw = Path(args.raw)
    data = Path(args.data)

    raw_subjects = sorted(p.name for p in raw.iterdir() if p.is_dir()) if raw.is_dir() else []
    pkls = list(data.glob("*/*/*/*.pkl")) if data.is_dir() else []
    train = [p for p in pkls if int(p.parts[-4]) <= 74]
    test = [p for p in pkls if int(p.parts[-4]) >= 75]

    result = {
        "raw_path": str(raw),
        "raw_exists": raw.is_dir(),
        "raw_subjects": len(raw_subjects),
        "processed_path": str(data),
        "processed_exists": data.is_dir(),
        "processed_pkls": len(pkls),
        "train_pkls": len(train),
        "test_pkls": len(test),
        "ready": raw.is_dir() and len(raw_subjects) == 124 and len(pkls) == 13572 and len(train) == 8092 and len(test) == 5480,
    }
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["ready"] else 1)

if __name__ == "__main__":
    main()
