# CASIA-B Dataset Setup

DeepGait uses the **CASIA-B gait dataset**.

## Important redistribution note

CASIA-B is obtained through the CASIA/NLPR application/download process. The application terms state that applicants must not redistribute the dataset to others. For that reason, the raw CASIA-B images and processed PKL files are intentionally **not committed to this GitHub repository**.

Official CASIA gait database information:
- https://english.ia.cas.cn/db/201610/t20161026_169403.html

CASIA-B application/download references are maintained by CASIA/NLPR. Obtain the dataset from the official/research access channel and follow its usage terms.

## Expected local layout

The project is portable. By default it looks for the dataset beside the repository:

```text
workspace/
├── DeepGait/
├── CASIA-B/
└── CASIA-B-pkl/
```

Raw silhouette layout:

```text
CASIA-B/
└── 001/
    ├── nm-01/
    │   ├── 000/
    │   ├── 018/
    │   └── ...
    ├── nm-02/
    ├── ...
    ├── bg-01/
    ├── bg-02/
    ├── cl-01/
    └── cl-02/
```

Processed layout:

```text
CASIA-B-pkl/
└── 001/
    └── nm-01/
        └── 090/
            └── 090.pkl
```

## Verified project dataset manifest

- Subjects: 124
- Views: 11
- Conditions: NM, BG, CL
- Raw sequence groups detected: 13,593
- Processed PKLs: 13,572
- Training PKLs: 8,092
- Testing PKLs: 5,480
- Low-frame source groups skipped: 21
- Processed silhouette size: 64 × 44

## Preprocess raw silhouettes

Windows:

```bat
scripts\preprocess_casiab.bat
```

Cross-platform:

```bash
python scripts/preprocess_casiab_64x44.py -i ../CASIA-B -o ../CASIA-B-pkl -n 6
```

## Verify processed dataset

```bash
python scripts/quick_verify_processed.py
```

Full validation:

```bash
python scripts/validate_pkl_64x44.py
```

## Custom paths

If the dataset is stored elsewhere, use command-line arguments or environment variables.

Windows PowerShell:

```powershell
$env:DEEPGAIT_CASIAB_RAW="D:\Datasets\CASIA-B"
$env:DEEPGAIT_CASIAB_PKL="D:\Datasets\CASIA-B-pkl"
```

Linux/macOS:

```bash
export DEEPGAIT_CASIAB_RAW=/data/CASIA-B
export DEEPGAIT_CASIAB_PKL=/data/CASIA-B-pkl
```

The scripts also accept explicit `--data` / `--raw` arguments where applicable.
