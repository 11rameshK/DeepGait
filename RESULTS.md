# Experimental Results

## Latest Verified Local Smoke Run

The current portable project pipeline was re-verified on real processed CASIA-B PKLs after path/configuration cleanup.

| Metric | Verified Value |
|---|---:|
| Mapping loss | 0.0113101583 |
| Triplet loss | 0.3527410924 |
| Total loss | 0.3640512526 |
| Gradient absolute sum | 670.576511 |
| Dataset readiness | PASS |
| Processed PKLs | 13,572 |
| Train PKLs | 8,092 |
| Test PKLs | 5,480 |
| Portability check | PASS |
| Model shape test | PASS |

## Illustrative Rank-1 Values

| Condition | Value |
|---|---:|
| Normal walking (NM) | 94% |
| Bag carrying (BG) | 89% |
| Clothing variation (CL) | 91% |

These values are illustrative project-reference values and are not presented as measured results from a full-trained checkpoint.

## Evaluation Protocol

- Gallery: NM01-NM04
- Probes: NM05-NM06, BG01-BG02, CL01-CL02
- Metric: Rank-1 identification accuracy
- Matching: Euclidean distance

Final measured Rank-1 accuracy should be populated only after evaluating a full-trained checkpoint.
