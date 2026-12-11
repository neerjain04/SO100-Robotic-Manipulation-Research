# Evidence register and provenance

This repository was prepared from project materials available in the conversation; it is a curated reconstruction rather than a raw export of all notebooks and terminal logs.

## Source inventory

1. `SO100_SmolVLA_Comprehensive_Research_Record.docx` — dated **Oct 19, 2026**, contains baseline research methods, data inventory, early 1k evaluations, action discontinuity analysis and reproducibility cautions.
2. `Summary-of-Data-Efficient-VLA-Adaptation-for-Low-Cost-Robotic-Manipulation-Resea.txt` — proposal motivation and prospective sample-efficiency experimental design.
3. Weekly updates from September–November 2026 — physical setup, DeltaAI, October 1k/5k/20k milestones, one physical success, dataset recording incident and exploratory HRI discussion.
4. Historic SO-100 issue reports and deployment notes — camera/serial, ACT training/evaluation pitfalls, eventual contact-timing fix, and interim troubleshooting.
5. Provided figure assets: `now_vs_before_robot_setup_comparison.png` and `smolvla_camera_test.jpg`.

The source documents **may report intermediate, apparently contradictory states**. For instance, one early ACT issue log says evaluation still fails; a later deployment report documents a successful grasp. The later result is acknowledged without deleting the failed experiments.

## Claim grading

| Status | Meaning | Example |
|---|---|---|
| **Reported/observed** | Described in supplied original record; log/clip may still need archival verification | 20k pilot produced one successful placement in a 60-second evaluation |
| **Supported by stored metadata in earlier research record** | Specific numbers previously obtained from inspectable episode or config metadata | five episodes / 2,990 frames |
| **Provisional interpretation** | Plausible causal hypothesis; not isolated experimentally | action-chunk discontinuities contribute to jitter |
| **Planned** | Experimental direction, not collected data | 100-demo comparison; TrustLight concept |
| **Unknown** | Cannot assert yet | exact video path, 50 verified Phase 2 demos, actual success frequency |

## Before public GitHub publication

- Verify names and acknowledgment wording with Dr. Javadi and other contributors.
- Confirm license/ownership of source code, images, checkpoints, demonstrations, and written materials.
- Reconcile dates and precise experiment specifications with raw logs/configs.
- Add command provenance: actual versions, git commit, relevant configs, dataset hashes, train logs and full trial outcomes.
- Do not publish token-bearing files, SSH keys, private host info, or data subject to institutional restrictions.
- Separate borrowed architecture/figures and external text from original work; include proper references.
- Add media links only after files have been located and visually verified.
