#!/usr/bin/env python3
"""Import authorized Sideshow sources. Requires yt-dlp and FFmpeg."""
import argparse
import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path

VIDEOS = {
    'episode': 'HiV4mL3h-eg',
    'shonyx': 'zwurgPOC1zw',
    'jellybean': 'qoBnWtNdHRY',
    'forever_nenaa': 'o-bEtJBdHRM',
    'galaxy_geeks': 'rJ7Bq-ZDHmE',
    'queenblaze': 'e77bx9iJGCk',
    'gorthemoviegod': 'W88ysO0q7ZM',
    'thinknoodles': 'LB2cPbVcowA',
    'kreekcraft': 'TiT1H8ZpeyU',
}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, default=Path('source_media'))
    p.add_argument('--include-episode', action='store_true', help='Use only if the episode is separately authorized for download.')
    p.add_argument('--dry-run', action='store_true')
    args = p.parse_args()
    selected = {k:v for k,v in VIDEOS.items() if k != 'episode' or args.include_episode}
    if args.dry_run:
        for name, video in selected.items(): print(f'{name}: https://www.youtube.com/watch?v={video}')
        return 0
    if not shutil.which('ffmpeg') or not shutil.which('ffprobe'):
        p.error('Install FFmpeg and ffprobe first.')
    if not importlib.util.find_spec('yt_dlp'):
        p.error('Install yt-dlp in this Python environment: python -m pip install -U yt-dlp')
    args.output.mkdir(parents=True, exist_ok=True)
    failed = []
    for name, video in selected.items():
        print(f'Importing {name}', flush=True)
        result = subprocess.run([sys.executable, '-m', 'yt_dlp', '--no-playlist', '--no-overwrites', '--continue', '--retries', '2', '-f', 'bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080][ext=mp4]/b[height<=1080]', '--merge-output-format', 'mp4', '--remux-video', 'mp4', '-o', str(args.output / (name + '.%(ext)s')), f'https://www.youtube.com/watch?v={video}'])
        target = args.output / (name + '.mp4')
        if result.returncode or not target.is_file() or subprocess.run(['ffprobe', '-v', 'error', str(target)]).returncode:
            failed.append(name)
    if failed:
        print('Failed: ' + ', '.join(failed), file=sys.stderr)
        return 1
    print(f'All {len(selected)} selected sources imported into {args.output}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
