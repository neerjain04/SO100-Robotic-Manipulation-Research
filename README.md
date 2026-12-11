# SO-100 Robotic Manipulation Research

**From hardware assembly and imitation learning to data-efficient vision-language-action adaptation on a low-cost robotic arm.**

[!\[Robot](https://img.shields.io/badge/robot-SO--100-3768aa)](#hardware-and-workspace) [!\[Framework](https://img.shields.io/badge/framework-LeRobot-ffcc00)](https://github.com/huggingface/lerobot) [!\[Research](https://img.shields.io/badge/research-ACT_+_SmolVLA-8957e5)](#research-phases) [!\[Status](https://img.shields.io/badge/status-ongoing-2ea44f)](#current-status)

> \\\*\\\*Research record, not a production robot controller.\\\*\\\* This repository documents completed experiments, observed limitations, and proposed next steps. Video evidence and new Phase 2 data must be inspected before being marked as verified. Physical robot motion requires supervision and a clear emergency-disconnect procedure.

## At a glance

||Research snapshot|
|-|-|
|Platform|SO-100 leader/follower robotic arms, camera, Ubuntu laptop|
|Tools|Hugging Face LeRobot, PyTorch, Conda, NCSA DeltaAI|
|Early baseline|ACT imitation learning: 50 teleoperated demonstrations, 100,000 training steps|
|VLA pilot|`lerobot/smolvla\\\_base` (\~450M parameters), fine-tuned on **5** teleoperated demonstrations|
|Fine-tuning schedule|1,000 → 5,000 → 20,000 training steps on DeltaAI|
|Physical result|**One observed successful autonomous grasp-and-place** with the 20,000-step five-demo pilot in a 60-second evaluation; reliability not established|
|Open problem|Improve task reliability, motion continuity, and sample efficiency under controlled conditions|
|Proposed next study|Matched 5/10/25/50/100 demonstration budgets, with seen/held-out object positions|

**Task instruction:** `Pick up the yellow block and place it on the black paper` (SmolVLA pilot). The earlier ACT phase involved vision-based tabletop pick-and-place with a distinct dataset and setup. Do not combine metrics between phases without controlling for those differences.

## Demo

A short submission video is to be added after the physical source clip is recovered, reviewed, and edited. **There is no uploaded demonstration video in this starter repository.**

* [Demo plan, shot list, and honest narration](docs/09-demo-video.md)
* [How to locate the successful SmolVLA evaluation recording](docs/08-find-your-video.md)
* [Media manifest](assets/video/README.md)

<!-- After uploading an approved short demo, uncomment and update this line:
\\\[Watch the short research demonstration](https://github.com/OWNER/REPO/releases/download/v1.0/demo.mp4)

## Why this project?

Even when a learned manipulation policy trains without errors and achieves a low loss, physical execution can fail from subtle differences in camera geometry, grasp height, action timing, motor tracking, and dataset quality. This research began by building the SO-100 platform and debugging an ACT policy's physical grasps. It progressed toward studying \*\*how many human demonstrations are needed to adapt a pretrained VLA to an affordable robot\*\*—and what practical limitations remain on real hardware.

### Primary research question

> How effectively can a pretrained vision-language-action model adapt to new tabletop manipulation tasks when both the physical robot and the human demonstration budget are intentionally low-cost?

## Research phases

|Phase|Period|Completed work|Status|
|-|-|-|-|
|\*\*0 — Hardware foundation\*\*|Dec 2024–2025|Built and calibrated the SO-100, integrated teleoperation and cameras, resolved mechanical/serial problems|Completed, subject to revalidation after setup changes|
|\*\*1 — ACT imitation learning\*\*|2025|Recorded 50 teleoperated demonstrations; trained ACT for 100k steps; diagnosed systematic grasp errors; achieved physical pick-and-place after alignment/execution adjustments|Historical baseline|
|\*\*2 — SmolVLA five-demo pilot\*\*|Fall 2026|Recorded five successful demonstrations (2,990 frames), fine-tuned SmolVLA through 20k steps on DeltaAI, evaluated on real SO-100|Preliminary success; jitter persists|
|\*\*3 — Data-efficiency comparison\*\*|Fall 2026 onward|Defined nested demonstration budgets and held-out evaluation protocol; started collecting a new dataset, but camera disconnection compromised early recordings|\*\*Planned / dataset quality not yet validated\*\*|
|\*\*Exploratory HRI concept\*\*|Nov 2026|Proposed TrustLight uncertainty communication and human-assisted recovery for shared spaces|Concept only; not presented as implemented|

Read the full \[chronological timeline](docs/01-project-timeline.md) and \[results and limitations](docs/06-results-and-limitations.md).

## Hardware and workspace

\* \*\*SO-100 follower arm\*\*, controlled through a corresponding \*\*SO-100 leader arm\*\* for demonstrations.
\* \*\*Laptop:\*\* Ubuntu; NVIDIA RTX 3050 Laptop GPU (\\\~4 GB VRAM).
\* \*\*Camera:\*\* smartphone via DroidCam and OBS Virtual Camera, available during documented tests as `/dev/video4` at \*\*640 × 480, 30 FPS\*\*.
\* \*\*Workspace:\*\* fixed tabletop, black-paper drop target, yellow block in varied starting regions.
\* \*\*Training compute:\*\* NCSA DeltaAI, including GPU-enabled interactive sessions and batch jobs; a GH200 GPU was verified in an early session.

See \[hardware/setup](docs/02-hardware-and-calibration.md) and \[compute environments](docs/03-environments.md). The photograph above is a supplied research comparison image, not proof of pixel-identical camera calibration.

## Reproduce the workflow

> \\\*\\\*Compatibility warning:\\\*\\\* LeRobot's CLI parameters have changed across releases. The commands below reflect the project's documented installation. Check `python -m lerobot.record --help` before using them. Do not run a physical policy unsupervised.

1. \[Assemble, wire, calibrate, and verify serial connections](docs/02-hardware-and-calibration.md).
2. \[Prepare Conda and camera environments](docs/03-environments.md).
3. \[Teleoperate / record demonstrations](docs/04-teleoperation-and-data.md).
4. \[Train ACT or fine-tune SmolVLA](docs/05-training.md).
5. \[Review evaluation results, failures, and limits](docs/06-results-and-limitations.md).
6. \[Inspect datasets and locate videos using read-only utilities](scripts/README.md).

\*\*Quick start: teleoperation\*\* (from `\\\~/lerobot`, within the historically named `lerobot` Conda environment):

```bash
python -m lerobot.teleoperate \\\\
  --robot.type=so100\\\_follower \\\\
  --robot.port=/dev/serial/by-id/usb-1a86\\\_USB\\\_Single\\\_Serial\\\_58CD177275-if00 \\\\
  --robot.id=my\\\_awesome\\\_follower\\\_arm \\\\
  --teleop.type=so100\\\_leader \\\\
  --teleop.port=/dev/serial/by-id/usb-1a86\\\_USB\\\_Single\\\_Serial\\\_58FD016796-if00 \\\\
  --teleop.id=my\\\_awesome\\\_leader\\\_arm
```

These USB-by-id strings are \*\*specific to the research machine\*\*, not universal device identifiers. Validate them with `ls -l /dev/serial/by-id/` before use. Stop safely and disconnect power if unexpected motion occurs.

## Selected findings

### ACT: perception and contact timing matter

The 50-demo, 100k-step ACT policy initially approached the object but closed the gripper slightly above it. Camera geometry, checkpoint selection, and evaluation pipeline issues complicated deployment. The historical deployment notes report successful real-robot grasps after camera realignment and a small pre-grasp descent (\\\~5–8 mm), followed by a short settling pause (\\\~0.2 s), \*\*without retraining\*\*. These are setup-specific observations, not a universal control fix.

### SmolVLA: low training loss is not sufficient

|Five-demo checkpoint|Physical evaluation observation|
|-|-|
|1,000 steps|Jitter/oscillation and no documented successful pick-and-place|
|5,000 steps|Approached the object in a pilot test, but no documented successful grasp|
|20,000 steps|\*\*One recorded successful grasp and placement\*\* in a later 60-second evaluation; early movement still erratic|

The 20,000-step continuation completed in about \*\*3 h 30 min\*\* on DeltaAI. Training loss was observed near \*\*0.043 at 5k\*\* and \*\*0.009 near 20k\*\*; these numbers are \*training metrics\*, not physical success rates. No statistically powered success-rate or generalization result is established.

!\\\[Phone/OBS camera feed example](assets/images/smolvla\\\_camera\\\_test.jpg)

## Current status

\* \*\*Confirmed:\*\* historical ACT pipeline and successful physical pick-and-place; five-demo SmolVLA fine-tuning through 20k; one preliminary successful 20k physical trial.
\* \*\*Unresolved:\*\* jitter, action-chunk discontinuities, possible throughput limits, and reliability outside a single successful trial.
\* \*\*Data quality warning:\*\* A later 25-episode Phase 2 collection suffered a DroidCam disconnection. A weekly note mentions work toward 50 demos, but this does \*\*not\*\* establish 50 verified usable Phase 2 episodes.
\* \*\*Planned:\*\* a fresh/validated 100-episode dataset; fair comparisons at 5/10/25/50/100 demonstrations, consistent evaluation scenarios and repeated trials.
\* \*\*Separate idea:\*\* TrustLight is an HRI design concept, not an implemented or evaluated system.

## Repository guide

```text
.
├── README.md
├── CITATION.cff
├── LICENSE
├── .gitignore
├── assets/
│   ├── images/                # supplied setup and camera images
│   └── video/                 # demo manifest; video added after recovery
├── docs/
│   ├── 01-project-timeline.md
│   ├── 02-hardware-and-calibration.md
│   ├── 03-environments.md
│   ├── 04-teleoperation-and-data.md
│   ├── 05-training.md
│   ├── 06-results-and-limitations.md
│   ├── 07-troubleshooting.md
│   ├── 08-find-your-video.md
│   ├── 09-demo-video.md
│   ├── 10-future-experiments.md
│   └── 11-evidence-and-provenance.md
├── scripts/
│   ├── find\\\_recordings.py     # read-only recording discovery
│   ├── inspect\\\_dataset.py     # read-only dataset metadata + video inventory
│   └── README.md
├── experiments/
│   ├── phase1\\\_pilot\\\_summary.csv
│   └── trial\\\_log\\\_template.csv
└── references/
    └── research-notes.md
```

## Research provenance, ethics, and limitations

\*\*Do not publish\*\* calibration secrets, private server paths with credentials, Hugging Face tokens, unpublished collaborator data, huge checkpoints, or raw participant footage without permission. This starter includes no learned model weights, original training dataset, actual robot control code, or demo video. See \[provenance and verification](docs/11-evidence-and-provenance.md) before adding any materials.

## Acknowledgments

Research conducted at \*\*Illinois State University\*\* under the mentorship of \*\*Dr. Elahe Javadi\*\*. \*\*Dr. Jeritt Williams\*\* contributed equipment access and practical hardware guidance. Compute resources included \*\*NCSA DeltaAI\*\*. Relevant platform development was supported by the open-source \*\*Hugging Face LeRobot\*\* ecosystem. Add the precise allocation acknowledgment required by NCSA/ACCESS before public release.

## References

\* \[Hugging Face LeRobot SO-100 documentation](https://huggingface.co/docs/lerobot/en/so100)
\* \[LeRobot source repository](https://github.com/huggingface/lerobot)
\* \[SmolVLA base model](https://huggingface.co/lerobot/smolvla\_base)
\* \[Additional research notes](references/research-notes.md)

## License and citation

A proposed MIT code license is included, but \*\*confirm authorship, institution policy, collaborator permissions, and dataset licenses before publishing\*\*. For academic citation, see `CITATION.cff`. Descriptive research text and photos may require separate permission.


