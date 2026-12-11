# Read-only local helpers

These scripts run on the machine that holds the **real datasets** and **video files**. They only inspect data; they do not connect to motors or change recordings.

## Video discovery

```bash
python scripts/find_recordings.py ~/Robotics_Research/Phase_1_Pilot --min-seconds 30
```

Requires `ffprobe` for durations; without it, prints paths/sizes and notes unknown duration.

## Dataset inventory

```bash
python scripts/inspect_dataset.py ~/Robotics_Research/Phase_2_Data_Efficiency/Dataset/so100_yellow_block_phase2
```

Only read-only metadata and inventory. Manual inspection is still necessary to detect frozen or blank camera frames.
