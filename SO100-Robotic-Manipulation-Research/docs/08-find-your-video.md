# Recover the successful five-demo SmolVLA pilot video

**What we know:** The SmolVLA model was **fine-tuned on five teleoperated demonstrations**, then trained through **20,000 steps**. A later **60-second real-robot evaluation** successfully grasped the yellow block and placed it on the black paper **once**. A previous project organization step placed evaluations under:

```text
~/Robotics_Research/Phase_1_Pilot/Evaluations/
```

**What we do not know:** Whether the corresponding MP4 was retained, the exact evaluation dataset folder name, whether the file was also captured externally, and whether the successful test is episode 0 in its directory. The original source recording must be inspected before asserting its contents.

## Fastest recovery on Ubuntu

From the project repo:

```bash
python scripts/find_recordings.py ~/Robotics_Research/Phase_1_Pilot \
    --min-seconds 30
```

The script checks video metadata with `ffprobe` if installed, lists paths, sizes and durations, and **does not modify source files**.

Or search all known research folders:

```bash
find "$HOME/Robotics_Research" "$HOME/lerobot" "$HOME"/eval_* \
  -type f \( -iname '*.mp4' -o -iname '*.mov' -o -iname '*.mkv' \) \
  -printf '%TY-%Tm-%Td %TH:%TM  %s bytes  %p\n' 2>/dev/null | sort
```

To find videos at least ~30 sec long, use the script rather than trusting filenames. Very short LeRobot videos may have **nominal**, not actual wall-clock, timestamps.

## Inspect individual candidates

```bash
ffprobe -v error -show_entries format=duration:format=size \
  -of default=noprint_wrappers=1 "/path/to/candidate.mp4"

# Open the source clip visually, e.g.:
ffplay -autoexit "/path/to/candidate.mp4"
```

For AV1 codec decoding issues, try:

```bash
ffmpeg -hwaccel none -i "/path/to/candidate.mp4" -frames:v 1 /tmp/so100_frame.png
```

## What to look for

- Model checkpoint: 20,000-step SmolVLA five-demo pilot (may be verified from original evaluation logs, not video alone).
- Yellow block **actually secured** in gripper, transported, and deposited on black paper.
- Real physical autonomous execution, not leader teleoperation or replay of a demonstration.
- Any slowdowns, pauses, wrong-way moves or jitter must be disclosed if present.

## Preserve source footage

Do not rename or re-encode your only copy. Back it up and create a **separate** edited demo. For large video, prefer an approved release asset or external video host, linked from the README. GitHub's regular git history is poor storage for large MP4s.

**Suggested filename after verification:** `smolvla_5demo_20k_successful_trial_source.mp4` (for an archived copy; don't mislabel other clips).
