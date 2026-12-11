# Environments and compute

The setup evolved; this is a **historical record**, not a frozen reproducible lockfile.

| Environment | Role | Notes |
|---|---|---|
| Ubuntu laptop + Conda `lerobot` | Teleoperation, demonstration recording | Existing calibration and robot communication setup |
| Ubuntu laptop + Conda `smolvla` | Policy evaluation | Mixed precision on RTX 3050 Laptop GPU (~4 GB VRAM) |
| NCSA DeltaAI | GPU training/fine-tuning | Remote Slurm jobs and Open OnDemand/JupyterLab sessions |

An early DeltaAI session verified Python **3.12.9**, PyTorch **2.10.0+cu129**, and an **NVIDIA GH200 120 GB** GPU. These are **observed environment details from one session**, not a guarantee that every node/job used the same versions.

For the local laptop, one documented CUDA setup reported PyTorch **2.6.0+cu124**. GPU inference benchmarks were approximately **0.264–0.335 seconds per 50-action chunk** with mixed precision, versus **~20.4 seconds on CPU** in one test. These are preliminary measurements under specific conditions.

## Read-only inspection commands

```bash
conda env list
conda activate lerobot
python --version
python -c 'import torch; print(torch.__version__, torch.cuda.is_available())'
python -m lerobot.record --help
nvidia-smi
```

## Reproducibility to add

Before publishing a claim of exact reproducibility, capture:

```bash
conda env export --no-builds > environment-lerobot.yml
python -m pip freeze > pip-freeze-lerobot.txt
python -c 'import lerobot; print(getattr(lerobot,"__version__", "unknown"))'
git -C ~/lerobot rev-parse HEAD
```

Inspect exports for private paths or tokens before publishing. Repeat inside the `smolvla` environment with a differently named output file. For DeltaAI training, retain the exact Slurm script, package versions, job ID, and model/dataset config—**not** account tokens or private allocation details if those are restricted.
