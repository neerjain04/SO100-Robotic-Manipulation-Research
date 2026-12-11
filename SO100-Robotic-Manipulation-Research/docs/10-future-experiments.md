# Planned data-efficiency experiments — not yet completed

**Hypothesis:** Performance will depend on both demonstration count and coverage of meaningful variations in object position, robot pose and camera geometry. Model improvement must be established through **repeated real-robot testing**, not train loss alone.

## Experimental design

1. Freeze camera mount, black-paper target, task instruction, robot start procedure and lighting as tightly as possible.
2. Recollect and verify a fresh canonical dataset of **100 successful demonstrations** (not the compromised Phase 2 25-episode batch).
3. Include five predefined yellow-block starting regions: center, left, right, near, and far, with controlled small variations.
4. Construct **nested training subsets** of 5, 10, 25, 50 and 100 demonstrations from the same canonical dataset; pre-register selection method to avoid cherry-picking.
5. Fine-tune the **same SmolVLA base revision** for each subset; control training protocol and document seeds, computation and checkpoint-selection rules.
6. Evaluate each policy on fixed familiar and held-out start placements, with a predeclared trial count (working proposal: ~10 familiar + ~10 held-out trials per model).
7. Record actual successes/trials, grasp and placement failures, time-to-completion, motion smoothness, inference latency/control rate and GPU requirements.
8. Archive trial videos, config manifests and checkpoints without altering source evidence.

The original 5-demo pilot was collected under earlier conditions; it should be reported separately unless conditions are shown sufficiently comparable.

## Suggested table for future reporting

| Demos | Seen trials | Held-out trials | Success rate | Training GPU-hours | Notes |
|---:|---:|---:|---:|---:|---|
| 5 | — | — | — | — | planned |
| 10 | — | — | — | — | planned |
| 25 | — | — | — | — | planned |
| 50 | — | — | — | — | planned |
| 100 | — | — | — | — | planned |

Never fill the blank cells with guessed scores.

## Optional extension: demonstration diversity

Compare diverse position-balanced subsets against randomly selected subsets of the same size, ideally with multiple draws/seeds. This would test whether collection strategy can reduce the burden of human teaching on low-cost robots.

## Separate HRI idea

**TrustLight** was proposed as a possible HRI design project with a simple interface for readiness, uncertainty and human-assisted recovery. It is currently exploratory, not proof of real confidence estimation, online learning, or completed human-user research.
