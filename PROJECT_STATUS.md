# DeepGait Project Status

## Complete and verified locally

- CASIA-B raw dataset present: 124 subjects
- Processed dataset present: 13,572 PKLs
- Train/Test processed split: 8,092 / 5,480
- Custom 64 x 44 preprocessing
- Generate Network
- Focal-Convolution Encoder
- AFRE + TPFE feature mapping
- 256 x 63 final embedding
- Dataset loader
- Batch-all triplet loss
- CPU smoke training with real PKLs
- Checkpoint generation
- GPU-training script
- Evaluation script
- Query-identification script
- Portable relative/environment dataset paths
- Dataset setup documentation and manifest
- Core verification batch script
- System-design diagrams
- Project documentation
- GitHub packaging

## GitHub dataset policy

The CASIA-B raw samples and processed PKLs are intentionally not committed to GitHub because the dataset access/application terms restrict redistribution. The repository contains the complete code, preprocessing, setup, manifest, and verification workflow needed to reproduce the local project once an authorized CASIA-B copy is placed in the documented folder.

## Fresh verification

- Python compilation: PASS
- Portability scan: PASS
- Hardcoded user-path hits in operational project files: 0
- Dataset readiness: PASS
- Processed PKLs: 13,572
- Quick sample bad files: 0
- Model shape test: PASS
- CPU smoke training: PASS
- Smoke total loss: 0.3640512526
- Non-zero gradient sum: 670.576511

## Hardware-dependent experimental stage

The full CUDA-scale training run and measured final NM/BG/CL Rank-1 accuracy require a full-trained checkpoint. The current repository includes the training and evaluation pipelines for that stage.
