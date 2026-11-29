import sys, argparse, os, glob, json, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from project_paths import CASIAB_RAW, DOCS

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default=str(CASIAB_RAW))
    ap.add_argument("--out", default=str(DOCS / "casiab_stats.json"))
    args = ap.parse_args()

    root = Path(args.raw)
    out = Path(args.out)
    subjects = sorted(d.name for d in root.iterdir() if d.is_dir())
    condition_frames = collections.Counter()
    condition_sequences = collections.Counter()
    views = collections.Counter()
    total_frames = total_sequences = 0

    for sid in subjects:
        sp = root / sid
        for seqp in sorted((p for p in sp.iterdir() if p.is_dir()), key=lambda p: p.name):
            for vp in sorted((p for p in seqp.iterdir() if p.is_dir()), key=lambda p: p.name):
                frames = list(vp.glob("*.png"))
                if not frames:
                    continue
                cond = seqp.name.split("-")[0]
                n = len(frames)
                total_frames += n
                total_sequences += 1
                condition_frames[cond] += n
                condition_sequences[cond] += 1
                views[vp.name] += 1

    data = {
        "subjects": len(subjects),
        "subject_ids": subjects,
        "total_sequences": total_sequences,
        "total_frames": total_frames,
        "condition_sequences": dict(condition_sequences),
        "condition_frames": dict(condition_frames),
        "view_sequence_counts": dict(sorted(views.items())),
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2))
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    main()
