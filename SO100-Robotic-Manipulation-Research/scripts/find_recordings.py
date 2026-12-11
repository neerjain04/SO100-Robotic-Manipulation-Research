#!/usr/bin/env python3
"""Read-only scan for local robot recording files and approximate video durations."""
import argparse
from pathlib import Path
import shutil
import subprocess

EXTS={'.mp4','.mkv','.mov','.avi','.webm'}

def duration(path):
    if not shutil.which('ffprobe'):
        return None
    cmd=['ffprobe','-v','error','-show_entries','format=duration',
         '-of','default=noprint_wrappers=1:nokey=1',str(path)]
    try:
        val=subprocess.run(cmd,capture_output=True,text=True,timeout=12,check=True).stdout.strip()
        return float(val)
    except (OSError,ValueError,subprocess.SubprocessError):
        return None

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('roots',type=Path,nargs='+',help='Existing folders to scan (recursively)')
    p.add_argument('--min-seconds',type=float,default=0,help='Show videos at least this long (unknown durations retained)')
    args=p.parse_args()
    total=0
    for root in args.roots:
        if not root.exists():
            print(f'[MISSING] {root}')
            continue
        for f in sorted(root.rglob('*')):
            if not f.is_file() or f.suffix.lower() not in EXTS:
                continue
            d=duration(f)
            if d is not None and d<args.min_seconds:continue
            total+=1
            mb=f.stat().st_size/(1024**2)
            ds=f'{d:.1f}s' if d is not None else 'unknown duration'
            print(f'{ds:>16} | {mb:>8.1f} MiB | {f}')
    print(f'\nFound {total} candidate videos. Inspect visually; duration alone does not establish success.')
if __name__=='__main__':main()
