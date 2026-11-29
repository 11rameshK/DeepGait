import sys, argparse, tarfile, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from project_paths import CASIAB_ARCHIVES, CASIAB_RAW

EXPECTED_SEQS = [f"nm-0{i}" for i in range(1, 7)] + ["bg-01", "bg-02", "cl-01", "cl-02"]
EXPECTED_VIEWS = [f"{i:03d}" for i in range(0, 181, 18)]

def valid(root, sid):
    sp = root / sid
    if not sp.is_dir():
        return False
    for seq in EXPECTED_SEQS:
        qp = sp / seq
        if not qp.is_dir():
            return False
        for view in EXPECTED_VIEWS:
            vp = qp / view
            if not vp.is_dir():
                return False
            if len(list(vp.glob("*.png"))) < 5:
                return False
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=str(CASIAB_RAW))
    ap.add_argument("--archives", default=str(CASIAB_ARCHIVES))
    args = ap.parse_args()

    root = Path(args.raw)
    src = Path(args.archives)
    bad = [f"{i:03d}" for i in range(1, 125) if not valid(root, f"{i:03d}")]
    print("Repairing", len(bad), "subjects:", bad, flush=True)

    for i, sid in enumerate(bad, 1):
        dst = root / sid
        if dst.exists():
            shutil.rmtree(dst)
        arc = src / f"{sid}.tar.gz"
        with tarfile.open(arc, "r:gz") as t:
            t.extractall(root, filter="data")
        print(f"{i}/{len(bad)} repaired {sid}", flush=True)
    print("REPAIR_COMPLETE", flush=True)

if __name__ == "__main__":
    main()
