import sys, argparse, tarfile, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from project_paths import CASIAB_ARCHIVES, CASIAB_RAW

DEFAULT_SUBJECTS = ["005", "026", "037", "048", "068", "079", "088", "096", "109"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archives", default=str(CASIAB_ARCHIVES))
    ap.add_argument("--raw", default=str(CASIAB_RAW))
    ap.add_argument("--subjects", nargs="*", default=DEFAULT_SUBJECTS)
    args = ap.parse_args()

    src = Path(args.archives)
    dst = Path(args.raw)
    total_mismatches = 0

    for sid in args.subjects:
        arc = src / f"{sid}.tar.gz"
        counts = collections.Counter()
        with tarfile.open(arc, "r:gz") as t:
            for m in t.getmembers():
                if m.isfile() and m.name.lower().endswith(".png"):
                    parts = m.name.replace("\\", "/").split("/")
                    if len(parts) >= 4:
                        counts[(parts[-3], parts[-2])] += 1

        mism = []
        for (seq, view), n in sorted(counts.items()):
            got = len(list((dst / sid / seq / view).glob("*.png")))
            if got != n:
                mism.append((seq, view, n, got))
        total_mismatches += len(mism)
        print(sid, "archive_png", sum(counts.values()), "pairs", len(counts), "mismatches", len(mism))
        for x in mism[:20]:
            print(" ", x)

    print("TOTAL_MISMATCHES", total_mismatches)
    raise SystemExit(0 if total_mismatches == 0 else 1)

if __name__ == "__main__":
    main()
