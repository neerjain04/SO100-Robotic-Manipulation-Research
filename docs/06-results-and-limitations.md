# Results, failure modes, and limitations

## ACT physical deployment (historical)

The trained ACT policy initially failed to contact its target: approaches stopped slightly behind/above the object, with premature gripper closure and retreat loops. Debugging included correcting a wrong checkpoint/evaluation configuration, resolving cache collisions, optimizing the phone camera angle, and adjusting a pre-grasp descent/settle sequence. Historical notes ultimately report **successful physical pick-and-place** with the 50-demo, 100k-step ACT policy **without additional retraining**. No controlled trial-count success rate is supplied, and some contemporaneous issue reports still describe intermediate failed states.

## SmolVLA pilot (five demonstration episodes)

| Checkpoint | Observation | Conclusion |
|---|---|---|
| 1,000 steps | Oscillatory/jerky movement, missed target | No verified success |
| 5,000 steps | Jitter and delayed approach, no grasp | No verified success |
| 20,000 steps, early tests | Erratic approach and failed trials | Policy not reliable |
| 20,000 steps, later 60-second test | Reached, grasped and placed yellow block on black paper once | **One preliminary autonomous success** |

**Do not summarize this as 100% success, five successful model trials, robust generalization, or completed sample-efficiency study.** The model was trained on five demonstrations; observed physical success was only one test.

## October 19 pilot quantitative diagnostic (prior to later 20k success)

The earlier detailed project record analyzed `action` and `observation.state` parquet arrays and observed abrupt command discontinuities, especially near candidate action-chunk boundaries. A 10-action execution variant did not remove jitter. The record estimates lower-than-nominal action throughput in 20-second evaluation windows, but **nominal 30 FPS dataset timestamps are not true measured 30 Hz control frequency**.

These measurements were preliminary diagnostics on early checkpoints; they are **not** controlled final comparisons with the later 20k model.

## Phase 2 experimental validity

A new 25-episode batch suffered a camera feed disconnect. Even if its metadata lists episodes, the recorded visual input may be frozen. The supplied notes do not establish how many subsequent episodes were recollected successfully. **Do not treat Phase 2 as a complete 50- or 100-episode verified dataset.**

## Hypotheses, not proven causes

- Visual training examples may be insufficiently diverse.
- Inference latency may cause pauses or reduce effective control frequency.
- Predicted action chunks may be discontinuous at replanning boundaries.
- Camera geometry / calibration or gripper contact timing may differ between recording and evaluation.
- Model trajectory priors may bias object position and gripper motion.

## What would establish rigorous results?

A fixed test protocol, verified datasets, multiple independent real-robot trials per checkpoint, a failure taxonomy, held-out object placements, recorded wall-clock timing, safe operation notes, and clear reporting of uncertainty or variance.
