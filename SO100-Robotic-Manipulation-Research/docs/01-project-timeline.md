# Project timeline: assembly to current research

This chronological reconstruction comes from supplied research notes, weekly updates and a research record dated October 19, 2026. It is **not** a complete lab notebook; exact dates and claims are flagged when they cannot be confirmed independently.

## December 2024 – 2025: Hardware, teleoperation and ACT

- Began constructing and configuring the SO-100 follower arm, including motors, firmware and calibration.
- Built leader/follower teleoperation via Hugging Face LeRobot; diagnosed USB serial mapping, camera resolution and device selection issues.
- Early experiments with ESP32-CAM/Edge Impulse did not result in a reliable input stream; subsequent work used a conventional OpenCV-compatible camera path.
- Collected **50 teleoperated demonstrations**, trained an ACT policy for **100,000 steps**, and demonstrated teleoperation at the **April 17, 2025 ISU Research Symposium**.
- Encountered approach/retraction loops, gripper closure above/behind the target, and camera timeout or evaluation-pipeline problems. Corrected camera positioning and introduced a short pre-grasp descent/pause in historical evaluation; real-robot pick-and-place succeeded.
- Historical issue reports dated December 2025 cover some of these problems. Some reports document interim failures and should not be mistaken for the final ACT status.

## September – early October 2026: Shift to data-efficient VLA work

- Changed research emphasis from a straightforward policy comparison to **few-demonstration adaptation** of a pretrained VLA on accessible hardware.
- Set up NCSA/DeltaAI access and verified GPU operation in Open OnDemand JupyterLab using PyTorch and `nvidia-smi` (an early GH200 120 GB GPU session was reported).
- Repaired/organized the physical workspace and acquired a stable phone mount; restored the original Ubuntu installation, existing ACT checkpoints and calibration.
- Resolved teleoperation setup issues and configured the smartphone → DroidCam → OBS Virtual Camera → `/dev/video4` feed.
- Conducted an initial camera/recording test; one early 30-second test was reported as approximately 897 frames at 30 FPS. This is **not** part of the five-demo pilot count.

## October 2026: Five-demo SmolVLA pilot

- Collected five successful teleoperated yellow-block-to-black-paper demonstrations, **2,990 total frames**, with distinct starting positions.
- Fine-tuned a pretrained SmolVLA checkpoint on DeltaAI for 1,000 steps; analyzed native LeRobot evaluation output and pronounced command jumps (see October 19 research record).
- Continued training from 1k to 5k and subsequently **20k steps**; final 20k continuation was reported to finish in about 3 h 30 min.
- Physical evaluation initially showed jitter and failed approaches at 5k/20k. A later **60-second 20k evaluation** completed one pick-and-place; this was not yet robust and should not be reported as a measured success rate.
- Archived the pilot dataset, models and evaluation recordings in `~/Robotics_Research/Phase_1_Pilot/` on the research laptop.
- Began a new Phase 2 dataset; the first **25 episodes** were compromised by a phone camera disconnect. The user intended to preserve those and recollect usable episodes.

## November – December 2026: Planning and reporting

- Planned a controlled **5, 10, 25, 50, 100**-demonstration study with varied block start regions and held-out evaluation positions.
- A Nov 2–6 weekly note mentions working toward 50 demos but there is **no verified count of 50 valid new episodes** in the supplied records.
- Explored **TrustLight**, an HRI concept for communicating robot uncertainty and asking for human assistance; it is not a validated prototype.
- Faculty requested a **completed GitHub research repository and a short video demo**; the current repository is the documentation scaffold for organizing and publishing verified results.

## Important integrity rules

1. Distinguish the ACT 50-demo study from the **SmolVLA five-demo pilot**.
2. Label historical, observed, inferred and planned statements separately.
3. Do not claim Phase 2 dataset counts or trial success rates until original metadata/videos have been inspected.
4. Do not treat lower training loss as evidence of improved physical task success without evaluation.
