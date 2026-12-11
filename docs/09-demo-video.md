# Faculty-requested short demo: honest storyboard and checklist

The faculty requested a **completed GitHub repository and short demo video**. An appropriate target is a concise **2–3 minute** video; confirm any actual length or format requirement with your professor. The goal is to show the **whole historical arc**, while distinguishing teleoperation demonstrations from autonomous success.

## Proposed edit (approx. 2:30)

| Time | Visual | Narration points |
|---|---|---|
| 0:00–0:15 | Title + SO-100 tabletop overview | Research goal: low-cost physical learning from demonstrations |
| 0:15–0:40 | Assembly, leader/follower arm and camera | What you built; LeRobot, motor/calibration, DroidCam/OBS |
| 0:40–1:05 | Teleoperation / dataset clip | 50-demo ACT baseline, 100k training steps; demonstration of physical arm |
| 1:05–1:25 | Early ACT issue clip and corrected grasp (if available) | Camera geometry and contact timing caused failures |
| 1:25–1:50 | SmolVLA 5-demo dataset + DeltaAI training screenshot or logs | Five recorded demos, training at 1k/5k/20k |
| 1:50–2:15 | **Actual verified** 20k, 60-second autonomous success footage | One observed grasp-and-place; disclose jitter and limited reliability |
| 2:15–2:30 | Roadmap / closing | New 5/10/25/50/100 demo study remains in progress |

## Narration starter

> I built and calibrated a low-cost SO-100 robot and began with teleoperated demonstrations and ACT imitation learning. While the ACT model was trained on fifty demonstrations for one hundred thousand steps, deploying it revealed practical challenges, especially camera alignment and grasp timing. I then moved to adapting SmolVLA with only five human demonstrations. On NCSA DeltaAI, I fine-tuned the model through twenty thousand steps. In one real-robot evaluation, it successfully picked up the yellow block and placed it on the black paper, although its movement was still inconsistent. My next goal is a controlled study of how demonstration count and diversity affect physical reliability.

## Do not accidentally misrepresent

- **Not** five autonomous successful SmolVLA executions: five refers to *training demonstrations*.
- **Not** a proven high success rate: only one observed successful 20k physical trial in records.
- **Not** a completed five-budget data-efficiency comparison.
- **Not** a completed TrustLight prototype.
- Label teleoperation, autonomous deployment, recorded playback and simulation clearly.

## Production checklist

- [ ] Find and verify 20k success source clip.
- [ ] Obtain permission to use media of other people if present.
- [ ] Confirm original ACT success or teleoperation media are available.
- [ ] Capture a title slate, physical hardware, and camera view.
- [ ] Include visible labels and subtitles.
- [ ] Normalize clip sizes/audio without discarding original sources.
- [ ] Show scientific caveat about the single-success preliminary result.
- [ ] Export the short video and link it in root README.
