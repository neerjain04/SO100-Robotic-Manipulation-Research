
# SO-100 Robotic Manipulation Research

### From Hardware Assembly to Data-Efficient Vision-Language-Action Learning

**Neer Jain | Illinois State University**  
**Research Advisor:** Dr. Elahe Javadi  
**Research Period:** December 2024 – Present

![Robot](https://img.shields.io/badge/Robot-SO--100-blue)
![Framework](https://img.shields.io/badge/Framework-LeRobot-yellow)
![Models](https://img.shields.io/badge/Models-ACT%20%7C%20SmolVLA-purple)
![Status](https://img.shields.io/badge/Status-Ongoing_Research-green)

---

## Project Overview

This repository documents my undergraduate robotics research at Illinois State University, beginning with the physical assembly and integration of the SO-100 robotic arm and progressing toward data-efficient adaptation of pretrained vision-language-action (VLA) models.

The project has evolved through three major stages:

1. **Robotic Hardware and Teleoperation:** Assembling the SO-100, configuring its motors and cameras, calibrating the leader and follower arms, and establishing a reliable demonstration collection pipeline.
2. **Imitation Learning with ACT:** Collecting 50 human demonstrations, training an Action Chunking Transformer for 100,000 steps, and resolving physical deployment failures.
3. **Data-Efficient VLA Adaptation with SmolVLA:** Fine-tuning a pretrained vision-language-action model using only five demonstrations and investigating how demonstration quantity affects manipulation performance.

The broader objective is to understand how affordable robotic systems can acquire reliable manipulation capabilities with limited human demonstrations and computing resources.

## Research Objectives

- Investigate imitation learning and VLA-based robotic manipulation on low-cost hardware.
- Understand the relationship between training performance and real-world execution.
- Evaluate the impact of demonstration quantity on task success and generalization.
- Identify practical limitations involving camera geometry, calibration, action timing, and inference latency.
- Develop reproducible workflows for collecting data, training models, and evaluating policies on physical robots.

---

## Research Highlights

| Component | Details |
|---|---|
| Robot | SO-100 leader and follower arms |
| Framework | Hugging Face LeRobot |
| Initial Policy | Action Chunking Transformer (ACT) |
| ACT Training | 50 demonstrations, 100,000 steps |
| VLA Model | SmolVLA (~450M parameters) |
| SmolVLA Pilot Dataset | 5 demonstrations, 2,990 frames |
| SmolVLA Fine-Tuning | 1,000 → 5,000 → 20,000 steps |
| Training Infrastructure | NCSA DeltaAI |
| Local GPU | NVIDIA RTX 3050 Laptop GPU |
| Camera | Smartphone via DroidCam and OBS Virtual Camera |
| Primary Task | Pick up the yellow block and place it on the black paper |

**Key result:** A SmolVLA model fine-tuned using five demonstrations successfully completed one observed autonomous pick-and-place trial after 20,000 training steps. However, the robot continued to exhibit jitter and inconsistent movement, so reliable performance has not yet been established.

---

## Research Demonstration

### SmolVLA: Autonomous Pick-and-Place Using Five Demonstrations

**October 22, 2026 | Physical SO-100 Robot | NCSA DeltaAI**

https://github.com/user-attachments/assets/46a018ab-58a4-4e23-9987-8281fe55a5cd

**Result:** The robot successfully grasped the yellow block and placed it on the black paper during one 60-second physical evaluation.

Although the task was completed, the policy exhibited jitter and inconsistent movement. This is a preliminary result rather than an established success rate.

[View original evaluation recording](assets/video/smolvla_5demo_20k_success.mp4)

### Experiment Details

| Parameter | Value |
|---|---|
| Model | SmolVLA (`lerobot/smolvla_base`) |
| Training demonstrations | 5 |
| Training frames | 2,990 |
| Fine-tuning steps | 20,000 |
| Training hardware | NCSA DeltaAI |
| Inference hardware | NVIDIA RTX 3050 Laptop GPU |
| Robot | SO-100 follower arm |
| Evaluation | 60-second physical trial |
| Result | Successful grasp and placement in one observed trial |

### Observations

The robot successfully grasped the yellow block and placed it on the designated black paper target.

However, the policy exhibited jitter, delayed movement, and inconsistent approach behavior before completing the task.

**This recording demonstrates a successful individual trial, not a reliable success rate or established generalization performance.**

The result motivated further investigation into action-chunk continuity, inference latency, and the relationship between demonstration quantity and physical execution reliability.

For additional experimental details, see [Results and Limitations](docs/06-results-and-limitations.md).

---

# Phase 1: Building the SO-100 Robotic Arm

**Period:** December 2024 – Early 2025

The project began with assembling and configuring the SO-100 robotic arm for learning-based manipulation.

### Hardware Integration

The initial development involved:

- Assembling the SO-100 mechanical structure.
- Configuring servo motors and motor communication.
- Connecting the leader and follower arms.
- Identifying serial communication ports.
- Calibrating joint positions and gripper movements.
- Establishing reliable teleoperation.
- Integrating a camera for visual observations.

The leader-follower system allows a human operator to physically manipulate the leader arm while the follower reproduces its movements.

This creates a practical method for collecting demonstrations without requiring a traditional motion-planning system.

### Initial Technical Challenges

Several issues emerged during setup:

- USB serial ports changing between sessions.
- Incorrect or missing calibration configurations.
- Motor communication and overload errors.
- Camera resolution and device-selection problems.
- Difficulties maintaining consistent workspace geometry.

These problems required repeated hardware testing, calibration, and adjustments to the LeRobot environment.

For additional information, see:

[Hardware Setup and Calibration](docs/02-hardware-and-calibration.md)

---

# Phase 2: Imitation Learning with ACT

**Period:** 2025

After establishing teleoperation, I began training the robot to perform tabletop pick-and-place tasks autonomously.

### Dataset Collection

I collected **50 teleoperated demonstrations**, recording synchronized camera observations, robot states, and actions.

The demonstrations provided examples of how the robot should approach, grasp, transport, and release an object.

### Model Training

I trained an Action Chunking Transformer (ACT) imitation-learning policy using the LeRobot framework.

| Parameter | Configuration |
|---|---|
| Algorithm | Action Chunking Transformer |
| Training demonstrations | 50 |
| Training steps | 100,000 |
| Training approach | Behavioral cloning / imitation learning |
| Evaluation platform | Physical SO-100 arm |

ACT predicts sequences of robot actions from observations, allowing the robot to learn manipulation behavior from demonstrations.

### Physical Deployment Challenges

Although the training process completed successfully, the robot initially struggled to grasp objects during physical evaluation.

The most significant observed problems included:

**1. Spatial misalignment**

The gripper repeatedly approached the object but stopped slightly above or behind the intended grasp position.

**2. Approach-retreat oscillation**

The robot sometimes moved toward an object and then retracted repeatedly instead of completing the grasp.

**3. Premature gripper closure**

The gripper closed before reaching the necessary contact height.

**4. Camera and evaluation instability**

Camera timeouts, inconsistent camera positioning, and evaluation configuration problems interrupted testing.

### Troubleshooting and Improvements

I investigated camera geometry, calibration, checkpoint selection, and execution timing rather than immediately retraining the policy.

The improvements included:

- Adjusting camera height and viewing angle.
- Correcting the camera's alignment with the workspace.
- Verifying that the intended trained checkpoint was loaded.
- Resolving dataset cache and evaluation configuration conflicts.
- Introducing a small pre-grasp descent adjustment.

A particularly important modification was adding approximately **5–8 mm of downward movement** before gripper closure, followed by a brief settling delay.

This addressed the repeated problem of the gripper closing above the object.

### ACT Results

**Model:** Action Chunking Transformer (ACT)  
**Training dataset:** 50 teleoperated demonstrations  
**Training steps:** To be verified from the recording/checkpoint

https://github.com/user-attachments/assets/dc682535-6160-4665-ac30-8c3ae7cd3b7a

This demonstration documents the physical deployment of an ACT imitation-learning policy on the SO-100 robotic arm.

During development, the robot initially struggled with grasp alignment, premature gripper closure, and repeated approach-retreat motions. Adjustments to camera positioning and the pre-grasp execution sequence helped resolve these issues without retraining the model.

**Outcome:** Successful physical pick-and-place execution after calibration and control adjustments.

---

# Phase 3: Data-Efficient VLA Adaptation with SmolVLA

**Period:** Fall 2026 – Present

Building on the ACT experiments, I began investigating whether a pretrained vision-language-action model could adapt to the SO-100 using substantially fewer demonstrations.

### Research Question

**How effectively can a pretrained VLA model adapt to low-cost robotic manipulation tasks when the available demonstration dataset is limited?**

### Why SmolVLA?

SmolVLA is a pretrained vision-language-action model designed to map visual observations and language instructions to robotic actions.

Unlike training an imitation-learning policy from scratch, fine-tuning a pretrained model provides a starting point based on previously learned representations.

The goal was to investigate whether this could reduce the amount of task-specific data required for robotic manipulation.

### Experimental Task

The initial task was:

> Pick up the yellow block and place it on the black paper.

The experiment used:

- A physical SO-100 follower arm.
- Human demonstrations collected through teleoperation.
- A smartphone camera connected through DroidCam and OBS.
- A consistent tabletop manipulation workspace.
- The pretrained `lerobot/smolvla_base` model.

### Five-Demonstration Pilot Dataset

The initial pilot dataset contained:

| Metric | Value |
|---|---|
| Demonstrations | 5 |
| Total frames | 2,990 |
| Task | Yellow-block pick-and-place |
| Camera resolution | 640 × 480 |
| Recording frequency | 30 FPS |

The small dataset intentionally tested a low-data adaptation scenario.

---

## GPU Training on NCSA DeltaAI

SmolVLA fine-tuning required more GPU memory than was conveniently available on my local laptop.

I used NCSA DeltaAI for training and my local NVIDIA RTX 3050 GPU for physical inference and evaluation.

### Computing Environment

The remote computing workflow involved:

1. Accessing DeltaAI through Open OnDemand.
2. Launching GPU-enabled interactive sessions.
3. Verifying CUDA and PyTorch functionality.
4. Preparing the training environment.
5. Submitting and monitoring training jobs.
6. Saving intermediate checkpoints.
7. Transferring trained models to the local Ubuntu laptop for physical evaluation.

During the initial environment setup, I verified access to an NVIDIA GH200 GPU.

### Fine-Tuning Progression

The same five-demonstration pilot dataset was used for successive training checkpoints.

| Checkpoint | Training steps | Observation |
|---|---:|---|
| Initial | 1,000 | Significant jitter and unsuccessful manipulation |
| Intermediate | 5,000 | Improved approach behavior, but unsuccessful grasping |
| Final pilot | 20,000 | One successful autonomous pick-and-place trial |

The final training continuation completed in approximately **3 hours and 30 minutes**.

Training loss decreased to approximately:

- **0.043** near 5,000 steps.
- **0.009** near 20,000 steps.

These are training-loss observations and should not be interpreted as physical task-success rates.

---

## Physical Evaluation of SmolVLA

After fine-tuning, the trained checkpoints were transferred to the local Ubuntu laptop for deployment on the SO-100.

### Inference Performance

The RTX 3050 was used to accelerate action prediction.

A local benchmark measured approximately:

| Inference device | Time per 50-action chunk |
|---|---:|
| CPU | ~20.4 seconds |
| RTX 3050 GPU | ~0.26–0.34 seconds |

GPU inference was substantially faster, although physical control still showed latency and motion-continuity issues.

### Observed Robot Behavior

The 1,000-step checkpoint showed severe oscillations and failed grasp attempts.

The 5,000-step checkpoint sometimes approached the block but did not successfully grasp it in the documented evaluation.

The 20,000-step checkpoint initially exhibited similar issues, including delayed motion, inaccurate approach, and jitter.

However, during a later **60-second physical evaluation**, the 20,000-step model successfully:

1. Approached the yellow block.
2. Grasped the block.
3. Transported it toward the target.
4. Released it onto the black paper.

This was an important preliminary result because the policy had been fine-tuned using only five demonstrations.

### Limitations

The successful trial does not establish consistent or generalized task performance.

Remaining issues include:

- Jitter between action predictions.
- Inference and control timing constraints.
- Inconsistent object approach behavior.
- Limited demonstration diversity.
- Potential discontinuities between action chunks.
- Sensitivity to camera and workspace positioning.

These observations motivated the next stage of the research.

![SmolVLA Camera Feed](assets/images/smolvla_camera_test.jpg)

---

# Phase 4: Data-Efficiency Experiments

**Status: Experimental design established; full comparison not yet completed.**

The next phase is designed to investigate how demonstration quantity affects physical robot performance.

### Proposed Dataset Sizes

Models will be fine-tuned using:

| Experiment | Demonstrations |
|---|---:|
| A | 5 |
| B | 10 |
| C | 25 |
| D | 50 |
| E | 100 |

The plan is to construct nested subsets from a consistent demonstration dataset and compare their performance under controlled evaluation conditions.

### Dataset Diversity

The proposed collection protocol uses five object-starting regions:

- Center
- Left
- Right
- Near
- Far

The objective is to introduce controlled spatial variations while keeping other factors consistent.

### Evaluation Metrics

Planned evaluation metrics include:

- Grasp success.
- Complete pick-and-place success.
- Performance at familiar object positions.
- Performance at held-out positions.
- Task completion time.
- Motion stability.
- Inference latency.
- Training time and loss.

### Data Collection Challenges

During an early Phase 2 collection session, the smartphone camera connection stopped unexpectedly.

Although the recording session generated dataset files, some observations may contain frozen frames.

The affected recordings were preserved separately for inspection rather than being automatically treated as valid demonstrations.

A complete, quality-verified 100-demonstration dataset and the corresponding comparative results have not yet been established.

[Future experiments and methodology](docs/10-future-experiments.md)

---

# Hardware and Software

## Hardware

| Component | Purpose |
|---|---|
| SO-100 follower arm | Physical robotic manipulation |
| SO-100 leader arm | Human teleoperation |
| Smartphone camera | Visual observations |
| Camera mount | Consistent camera positioning |
| Ubuntu laptop | Local control and evaluation |
| NVIDIA RTX 3050 | Local policy inference |
| NCSA DeltaAI | GPU-accelerated fine-tuning |

## Software

- Python
- Hugging Face LeRobot
- PyTorch
- Conda
- OpenCV
- DroidCam
- OBS Studio
- CUDA
- Slurm
- JupyterLab

---

# Reproducing the Workflow

> **Note:** LeRobot commands depend on the installed version. Verify the CLI options and robot calibration before running physical experiments.

## 1. Activate the Environment

```bash
conda activate lerobot
cd ~/lerobot
```

## 2. Verify the Connected Arms

```bash
ls -l /dev/serial/by-id/
```

## 3. Start Teleoperation

```bash
python -m lerobot.teleoperate \
  --robot.type=so100_follower \
  --robot.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_58CD177275-if00 \
  --robot.id=my_awesome_follower_arm \
  --teleop.type=so100_leader \
  --teleop.port=/dev/serial/by-id/usb-1a86_USB_Single_Serial_58FD016796-if00 \
  --teleop.id=my_awesome_leader_arm
```

These serial identifiers are specific to the original research hardware and may differ on another setup.

## 4. Recording and Training

Detailed configuration notes are available in:

- [Hardware and Calibration](docs/02-hardware-and-calibration.md)
- [Computing Environments](docs/03-environments.md)
- [Teleoperation and Dataset Collection](docs/04-teleoperation-and-data.md)
- [Training and Fine-Tuning](docs/05-training.md)
- [Troubleshooting](docs/07-troubleshooting.md)

The repository currently contains documentation and inspection utilities. Original experiment-specific training and deployment scripts will be added after verification.

---

# Key Research Findings

### 1. Low training loss does not guarantee reliable manipulation

The SmolVLA pilot achieved a low training loss but continued to exhibit unstable movement and unsuccessful grasp attempts.

### 2. Physical calibration is critical

Small differences in camera positioning and gripper height can significantly affect manipulation outcomes.

### 3. Execution timing matters

The earlier ACT experiments demonstrated that adjusting the timing and height of gripper closure could resolve systematic failures without retraining the policy.

### 4. Pretrained models offer a promising starting point

The five-demonstration SmolVLA pilot achieved one successful physical pick-and-place execution, supporting further investigation of low-data adaptation.

### 5. Dataset quality is as important as dataset quantity

Frozen camera frames, inconsistent demonstrations, and changes in workspace geometry can compromise experimental validity.

---

# Repository Structure

```text
SO100-Robotic-Manipulation-Research/
|
|-- README.md
|-- docs/
|   |-- 01-project-timeline.md
|   |-- 02-hardware-and-calibration.md
|   |-- 03-environments.md
|   |-- 04-teleoperation-and-data.md
|   |-- 05-training.md
|   |-- 06-results-and-limitations.md
|   |-- 07-troubleshooting.md
|   |-- 08-find-your-video.md
|   |-- 09-demo-video.md
|   |-- 10-future-experiments.md
|   |-- 11-evidence-and-provenance.md
|
|-- experiments/
|   |-- phase1_pilot_summary.csv
|   |-- trial_log_template.csv
|
|-- scripts/
|   |-- find_recordings.py
|   |-- inspect_dataset.py
|   |-- README.md
|
|-- assets/
|   |-- images/
|   |-- video/
|
|-- references/
|   |-- research-notes.md
|
|-- CITATION.cff
|-- LICENSE
|-- .gitignore
```

---

# Current Research Status

**Completed:**

- SO-100 assembly, integration, and teleoperation.
- ACT training using 50 demonstrations and 100,000 steps.
- Successful physical ACT deployment after calibration and execution adjustments.
- Five-demonstration SmolVLA pilot dataset.
- SmolVLA fine-tuning through 20,000 steps.
- Preliminary successful physical SmolVLA pick-and-place execution.

**Ongoing / Incomplete:**

- Validation of the expanded demonstration dataset.
- Controlled comparison across dataset sizes.
- Investigation of inference latency and action-chunk discontinuities.
- Repeated physical evaluations and held-out-position testing.
- Recovery and publication of original demonstration recordings.
- Consolidation of original experiment scripts and training logs.

---

# Acknowledgments

This research is conducted at **Illinois State University** under the mentorship of **Dr. Elahe Javadi**.

I would also like to acknowledge **Dr. Jeritt Williams** for hardware resources and practical guidance.

GPU computing resources were provided through **NCSA DeltaAI**. The research builds on the open-source Hugging Face LeRobot framework.

Institutional computing acknowledgments and contributor permissions should be verified before public release.

---

# References

- [Hugging Face LeRobot](https://github.com/huggingface/lerobot)
- [LeRobot Documentation](https://huggingface.co/docs/lerobot)
- [SO-100 Documentation](https://huggingface.co/docs/lerobot/en/so100)
- [SmolVLA Base Model](https://huggingface.co/lerobot/smolvla_base)
- [Research Notes](references/research-notes.md)

---

## Research Integrity and Reproducibility

This repository distinguishes between completed experiments, preliminary observations, and proposed experiments.

The successful five-demonstration SmolVLA result represents an observed physical trial rather than an established success rate.

Original videos, checkpoints, training logs, and datasets should be verified before publication. Large model files and datasets may be hosted externally with documented versions and download instructions.

Physical robot experiments require appropriate safety precautions and supervision.
