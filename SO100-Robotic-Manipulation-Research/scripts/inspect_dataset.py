#!/usr/bin/env python3
"""Read-only LeRobot metadata/episode/video inventory; no frame quality claims."""
import argparse
from pathlib import Path
import json

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path,help='LeRobot dataset root')
    a=p.parse_args();root=a.root.expanduser()
    if not root.is_dir():
        raise SystemExit(f'Dataset directory not found: {root}')
    meta=root/'meta'/'info.json'
    if meta.is_file():
        info=json.loads(meta.read_text())
        print('Meta:',meta)
        for key in ('total_episodes','total_frames','fps','robot_type','codebase_version','video'):
            if key in info: print(f'  {key}: {info[key]}')
    else: print('No meta/info.json found')
    videos=[f for f in root.rglob('*') if f.is_file() and f.suffix.lower() in ('.mp4','.mkv','.mov')]
    parquet=[f for f in root.rglob('*.parquet') if f.is_file()]
    print(f'Video files: {len(videos)}')
    print(f'Parquet files: {len(parquet)}')
    print('First few video paths:')
    for v in sorted(videos)[:8]: print(' ',v.relative_to(root), f'({v.stat().st_size/2**20:.2f} MiB)')
    print('WARNING: episode counts and file existence DO NOT prove camera frames are live or valid.')
if __name__=='__main__':main()
