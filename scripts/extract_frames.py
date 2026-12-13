#!/usr/bin/env python3
"""Extract first/middle/last frames from a clip for storyboard QA."""
import subprocess
import sys
from pathlib import Path


def frame_count(path: str) -> int:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-count_frames", "-show_entries", "stream=nb_read_frames",
         "-of", "csv=p=0", path], text=True)
    return int(out.strip())


def main() -> None:
    clip = sys.argv[1]
    total = frame_count(clip)
    picks = [0, total // 2, total - 1]
    select = "+".join(f"eq(n\\,{n})" for n in picks)
    out = Path(clip).with_suffix(".frames.jpg")
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", clip,
         "-vf", f"select='{select}',tile=3x1", "-frames:v", "1", str(out)],
        check=True)
    print(out)


if __name__ == "__main__":
    main()
