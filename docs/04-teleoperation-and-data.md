# Teleoperation and demonstration data

## Start teleoperation

```bash
conda activate lerobot
cd ~/lerobot
ls -l /dev/serial/by-id/
python -m lerobot.teleoperate \
  --robot.type=so100_follower \
  --robot.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_58CD177275-if00 \
  --robot.id=my_awesome_follower_arm \
  --teleop.type=so100_leader \
  --teleop.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_58FD016796-if00 \
  --teleop.id=my_awesome_leader_arm
```

Check that both arms are mapped correctly before motion. The command reflects an earlier working local installation; CLI spelling may vary by LeRobot version.

## Record a *new* Phase 2 batch (example; do not overwrite an existing dataset)

```bash
conda activate lerobot
cd ~/lerobot
python -m lerobot.record \
  --robot.type=so100_follower \
  --robot.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_58CD177275-if00 \
  --robot.id=my_awesome_follower_arm \
  --robot.cameras='{"front":{"type":"opencv","index_or_path":"/dev/video4","width":640,"height":480,"fps":30}}' \
  --teleop.type=so100_leader \
  --teleop.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_58FD016796-if00 \
  --teleop.id=my_awesome_leader_arm \
  --dataset.repo_id=neer/so100_yellow_block_phase2 \
  --dataset.root="$HOME/Robotics_Research/Phase_2_Data_Efficiency/Dataset/so100_yellow_block_phase2" \
  --dataset.single_task="Pick up the yellow block and place it on the black paper" \
  --dataset.fps=30 \
  --dataset.episode_time_s=25 \
  --dataset.reset_time_s=15 \
  --dataset.num_episodes=25 \
  --dataset.push_to_hub=false \
  --display_data=false \
  --play_sounds=false
```

> **Before running:** this path may already exist (or contain compromised recordings). Inspect it first. Rename/archive an existing dataset rather than overwriting/deleting it. The code above is an example from the known configuration, **not** a claim that a fresh run was performed.

## Data provenance and known counts

| Dataset | Historical count | Interpretation |
|---|---:|---|
| ACT | 50 episodes | Earlier imitation-learning dataset; not comparable to the SmolVLA pilot without controls |
| SmolVLA pilot | 5 episodes / 2,990 frames | Verified in October 2026 research record; task yellow block → black paper |
| Phase 2 first batch | 25 episodes in metadata / 18,652 frames in one inspection | Camera feed disconnected during collection; **not 25 verified usable episodes** |
| Phase 2 later progress | Weekly note mentions work toward 50 | **Usable episode count unverified** |

## Recording quality checks

- Confirm the phone stays powered and the camera feed remains live.
- View the *beginning, middle and end* of every video; static thumbnails cannot establish continuous video quality.
- Confirm six-element actions/states and consistent episode metadata.
- Discard/recollect failed or frozen-image demonstrations under a documented rule.
- Freeze a canonical verified dataset before training subset models.
- Store large datasets separately (Hugging Face dataset repo, institution-approved storage, or release archive); include links/metadata here.

Use `python scripts/inspect_dataset.py /path/to/dataset` for **read-only inventory**.
