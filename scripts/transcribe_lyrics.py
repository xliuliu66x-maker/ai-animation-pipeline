#!/usr/bin/env python3
"""Transcribe song lyrics locally with timestamps (faster-whisper).

Usage: python transcribe_lyrics.py song.mp3
Audio never leaves the machine.
"""
import sys

import numpy as np
from faster_whisper import WhisperModel


def load_audio(path: str, sr: int = 16000) -> np.ndarray:
    import subprocess
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1",
         "-ar", str(sr), "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype=np.float32)


def main() -> None:
    audio = load_audio(sys.argv[1])
    model = WhisperModel("small", device="cpu", compute_type="int8")
    segments, _ = model.transcribe(audio, language="zh", vad_filter=True)
    for seg in segments:
        print(f"[{seg.start:6.2f} -> {seg.end:6.2f}] {seg.text.strip()}")


if __name__ == "__main__":
    main()
