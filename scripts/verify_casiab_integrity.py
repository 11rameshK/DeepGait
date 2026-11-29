import sys, argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from project_paths import CASIAB_RAW

EXPECTED_SEQS = [f"nm-0{i}" for i in range(1, 7)] + ["bg-01", "bg-02", "cl-01", "cl-02"]
EXPECTED_VIEWS = [f"{i:03d}" for i in range(0, 181, 18)]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=str(CASIAB_RAW))
    ap.add_argument("--allow-low-frame-source-groups", action="store_true")
    args = ap.parse_args()

    root = Path(args.raw)
    bad = []
    subjects = [f"{i:03d}" for i in range(1, 125)]

    for sid in subjects:
        sp = root / sid
        reasons = []
        if not sp.is_dir():
            reasons.append("missing subject")
        else:
            seqs = {d.name for d in sp.iterdir() if d.is_dir()}
            miss_seq = [s for s in EXPECTED_SEQS if s not in seqs]
            if miss_seq:
                reasons.append("missing seqs:" + ",".join(miss_seq))
            for seq in EXPECTED_SEQS:
                qp = sp / seq
                if not qp.is_dir():
                    continue
                views = {d.name for d in qp.iterdir() if d.is_dir()}
                miss_views = [v for v in EXPECTED_VIEWS if v not in views]
                if miss_views:
                    reasons.append(f"{seq} missing views:{','.join(miss_views)}")
                    continue
                if not args.allow_low_frame_source_groups:
                    for view in EXPECTED_VIEWS:
                        n = len(list((qp / view).glob("*.png")))
                        if n < 5:
                            reasons.append(f"{seq}/{view} frames={n}")
                            break
        if reasons:
            bad.append((sid, reasons))

    print("RAW_ROOT", root)
    print("TOTAL_SUBJECTS", len([d for d in root.iterdir() if d.is_dir()]) if root.is_dir() else 0)
    print("BAD_SUBJECTS", len(bad))
    for sid, reasons in bad:
        print(sid, " | ".join(reasons))
    raise SystemExit(1 if bad else 0)

if __name__ == "__main__":
    main()
