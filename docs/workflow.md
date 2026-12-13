# Production Workflow

## 1. Audio first
The song is the timeline. Transcribe lyrics locally (faster-whisper) and mark
verse/chorus/bridge boundaries. Every lyric line becomes one 5-second shot.

## 2. Character lock
Keep one reference sheet of the character (multiple poses, same outfit).
Generate every shot's first frame from that reference. Accept a frame only if
hairstyle, outfit colors and signature items match the sheet.

## 3. Image-to-video with pinned prompts
Free-tier image-to-video models improvise: a missed bus becomes an arriving
bus. Every prompt must pin:
- static camera (unless movement is storyboarded)
- no new people, vehicles or props entering the frame
- the exact plot direction of the shot

## 4. Frame QA
Extract first/middle/last frames of every generated clip and compare with the
storyboard. Reject and re-run clips where the plot or character drifted.

## 5. Assembly
Stitch accepted clips with FFmpeg, lay the original audio track, export 720p.
Subtitles are added in final editing, not baked into generation.
