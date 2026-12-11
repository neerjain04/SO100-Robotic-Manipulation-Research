# Training: ACT baseline and SmolVLA pilot

## ACT historical baseline

- **50** teleoperated demonstrations.
- **100,000** ACT training steps.
- Deployment checkpoint reported at `outputs/train/act_so100_50eps_100k/checkpoints/last/pretrained_model` in historical notes.
- Earlier eval used `--policy.path=...` for one LeRobot version; other versions had incompatible argument requirements.
- Physical deployment required extensive debugging of camera geometry, evaluation dataset naming/cache and pre-grasp behavior.

The original training command, lockfile, and all model configs should be imported from the actual laptop if available. **No guessed command is included as a verified training invocation.**

## Five-demonstration SmolVLA fine-tuning

- Base checkpoint: project notes refer to `lerobot/smolvla_base` (~450M parameters).
- Data: **5 episodes, 2,990 frames**, nominal 30 FPS; yellow-block-to-black-paper task.
- Training compute: NCSA DeltaAI.
- Fine-tuning: **1k → 5k → 20k total training steps** (checkpoints retained).
- Reported loss: approximately **0.043** at 5k, **0.009** toward 20k.
- 20k continuation: roughly **3h 30m**; job `3419768` reportedly completed with `0:0` and an end-of-training log.
- Pilot checkpoint at 1k documented as `~/smolvla_5demo_pilot/pretrained_model/` in an October research record; later archived models under `~/Robotics_Research/Phase_1_Pilot/Models/`.
- In original policy config `chunk_size=50`, `n_action_steps=50`; a 10-action copy was tested during instability analysis **without changing weights**.

**Exact Slurm script, learning rate, batch size, seeds and train CLI are missing from the retained supplied material.** Retrieve `train_config.json`, job logs and shell history before asserting them.

## How to log future training

For each model, save: base revision, code commit, data manifest + hash, demo count, train/validation split, training config, seed, steps, scheduler/job ID, hardware, GPU-hours, checkpoints, loss plot, evaluation protocol and full trial table.

A decreasing loss is not a physical-robot success rate. Keep one-step pilot improvements and full multi-trial evaluations distinct.

## Compute benchmarking

A local RTX 3050 benchmark on the five-demo pilot measured approximately **0.264–0.335 seconds per 50-action chunk** in one mixed-precision GPU setup vs **~20.4 seconds** on CPU. Inference/synchronous action execution may contribute to apparent pauses, but causality was not established.
