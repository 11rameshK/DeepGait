import sys, argparse, pickle
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from project_paths import CASIAB_PKL

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(CASIAB_PKL))
    ap.add_argument("--sample-count", type=int, default=100)
    args = ap.parse_args()

    root = Path(args.data)
    files = list(root.glob("*/*/*/*.pkl"))
    train = [p for p in files if int(p.parts[-4]) <= 74]
    test = [p for p in files if int(p.parts[-4]) >= 75]
    step = max(1, len(files) // max(1, args.sample_count))
    sample = files[::step][:args.sample_count]
    bad = []

    for p in sample:
        try:
            with open(p, "rb") as f:
                a = pickle.load(f)
            if not isinstance(a, np.ndarray) or a.ndim != 3 or a.shape[1:] != (64, 44) or len(a) < 5:
                bad.append((str(p), getattr(a, "shape", None)))
        except Exception as e:
            bad.append((str(p), repr(e)))

    print("DATA_ROOT", root)
    print("PKL_COUNT", len(files))
    print("TRAIN_COUNT", len(train))
    print("TEST_COUNT", len(test))
    print("SAMPLE_CHECKED", len(sample))
    print("SAMPLE_BAD", len(bad))
    for x in bad:
        print("BAD", x)
    ok = len(files) == 13572 and len(train) == 8092 and len(test) == 5480 and not bad
    print("QUICK_VERIFY_PASS", ok)
    raise SystemExit(0 if ok else 1)

if __name__ == "__main__":
    main()
