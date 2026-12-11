# SO-100 hardware, workspace, and calibration

## Robot hardware

The project uses a **SO-100 leader/follower pair**, with a six-motor follower (`shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll`, `gripper`). Hardware assembly, firmware setup, mechanical repairs, and physical calibration were performed across the early ACT and later VLA phases.

## Documented local USB mapping

```text
Follower: /dev/serial/by-id/usb-1a86_USB_Single_Serial_58CD177275-if00
Leader:   /dev/serial/by-id/usb-1a86_USB_Single_Serial_58FD016796-if00
Follower ID: my_awesome_follower_arm
Leader ID:   my_awesome_leader_arm
```

**Never assume these device IDs match another machine.** Enumerate serial devices with:

```bash
ls -l /dev/serial/by-id/
```

Use stable USB-by-id links instead of relying on `/dev/ttyACM0` and `/dev/ttyACM1`, which may swap after reconnecting. A prior issue report uses the opposite enumeration from later working commands; USB-by-id is the authoritative mapping **only after confirming it on the actual laptop**.

## Camera and tabletop

- Phone via DroidCam and OBS Virtual Camera (historically `/dev/video4`).
- OpenCV video: **640 × 480 at nominal 30 FPS**.
- Black-paper placement target fixed relative to the table.
- Yellow block placed in varying start positions.
- Stable phone stand and repeatable camera pose are important: even small changes affect learned visuomotor policies.

The original ACT studies involved camera-alignment corrections and an execution-level micro-descent (~5–8 mm) before gripper closure. These were historical, setup-dependent troubleshooting steps and should **not** be automatically inserted into SmolVLA or new datasets.

## Safety checklist

- Clear the workspace and keep people away from the arm's reach.
- Confirm the expected follower and leader are connected.
- Verify the arm starts from a safe position before enabling motion.
- Maintain direct supervision and an accessible **physical power disconnect**.
- Never use emergency software commands as the sole safety control.
- Stop testing if motors overheat, experience overload, or the arm moves unexpectedly.
- Do not overwrite known calibration files; back up and version them separately (without publishing machine secrets).

## Before every recording session

1. Confirm camera is connected and live, not a frozen OBS frame.
2. Confirm calibration and safe, smooth teleoperation.
3. Place object and black paper within the established workspace.
4. Keep lighting, table, phone position, and task wording consistent.
5. Record a short test clip and inspect frames **before** collecting a long batch.
