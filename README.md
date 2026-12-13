# AI Animation Pipeline

A practical, low-cost pipeline for turning original music and a fixed character IP
into short-form animated videos: 5-second image-to-video clips stitched into a
full-length piece, storyboarded line-by-line against the lyrics.

## Why

Commercial AI video tools are expensive and character consistency drifts.
This project documents and automates a workflow built entirely on open-source
tools and free GPU tiers:

1. **Storyboard from audio** — transcribe lyrics locally with faster-whisper,
   align each line to a 5-second shot.
2. **Lock the character** — generate each shot's first frame from a fixed
   character reference sheet so the IP stays recognizable across shots.
3. **Animate on free GPU** — image-to-video (Wan2.2) on free tiers
   (e.g. Hugging Face ZeroGPU), with prompts that pin camera, props and plot
   direction to prevent the model from improvising story changes.
4. **Verify every clip** — extract first/middle/last frames and check them
   against the storyboard before a clip is accepted.
5. **Stitch locally** — FFmpeg assembly, 720p vertical output.

## Contents

- `scripts/extract_frames.py` — pull first/middle/last frames from a clip for QA
- `scripts/transcribe_lyrics.py` — local lyric transcription with timestamps
- `scripts/stitch_clips.sh` — concatenate accepted clips with FFmpeg
- `docs/workflow.md` — the full production workflow and lessons learned
- `docs/prompt-rules.md` — prompt rules that stop plot drift in image-to-video
- `docs/character-lock.md` — keeping one character recognizable across shots
- `examples/shot-list-template.md` — the per-shot storyboard table we use

## Status

Actively maintained. First production: a 36-shot music video built from an
original song, shot-by-shot against the lyric timeline.

## License

MIT
