# Troubleshooting history: symptom → investigation → resolution/status

| Issue | Observed symptom | Resolution or current interpretation |
|---|---|---|
| Serial mapping | Leader/follower connections changed after reboot | Use and verify USB-by-id device symlinks |
| Calibration | Motor communication, unexpected movement | Reuse backed-up known calibration and inspect servo/connection; do not recalibrate casually |
| Old camera configuration | Wrong webcam; incompatible 1920×1080 request | Specify OBS `/dev/video4`, 640×480, nominal 30 FPS |
| Camera timeout | `Timed out waiting for frame ... OpenCVCamera(4)` | Verify camera feed, device ownership, network/USB transport and OBS stability |
| DroidCam disconnection | Later recording captured potentially frozen image | Preserve compromised batch; inspect or recollect under consistent framing |
| ACT gripper air-grasp | Gripper closed above/behind block | Camera alignment plus historical micro-descent and settling step, with supervision |
| ACT retreat loop | Advance → retreat repeated | Investigated mismatch between policy, visual pose and execution timing |
| Wrong ACT policy invocation | Config/CLI rejected checkpoint path | Inspect installed version's `record --help`; use actual compatible pretrained-policy option |
| Dataset name/cache | `FileExistsError` on reruns | Prefer unique evaluation IDs and paths; preserve older data, don't blindly clear caches |
| Interrupted training | Checkpoint missing despite compute time | Save checkpoint before interrupt; verify output path and frequency |
| TorchCodec/FFmpeg | Decoder errors | Historical fallback used PyAV; ensure supported combination of package versions |
| Temporal ensembling | ACT error requiring `n_action_steps=1` | Do not enable with incompatible ACT chunk settings |
| SmolVLA jitter | Command spikes; inconsistent movement | Investigate chunk boundaries, latency, dataset diversity and calibration; no proven single root cause |
| Small local GPU | Memory/performance constraints | Fine-tune on DeltaAI; mixed-precision local inference on RTX 3050 |

### Evidence caution

Early issue notes include provisional explanations and some conflicting interim status entries. Treat the dated final ACT deployment report and the later 20k SmolVLA trial as progress milestones, **without erasing older failures**.

### Safe debugging

1. Validate camera and serial connectivity before enabling actuators.
2. Make one controlled variable change per test.
3. Preserve original logs/checkpoints and use unique eval roots.
4. Write down the exact observation, expected behavior, intervention, and result.
5. Never mask an unstable arm with aggressive repeated position offsets without mechanical safety controls.
