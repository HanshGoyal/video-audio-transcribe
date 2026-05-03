---
name: transcribe
description: Transcribe local video files to text and formatted markdown using Whisper. Activates on /transcribe or intent like "transcribe video X"
---

# Video Transcription

Transcribes local video files to text and formatted markdown using Whisper.

## Usage

```bash
python transcribe.py /path/to/video.mov
python transcribe.py /path/to/video.mov -o output.txt -m output.md
```

## Output

- Raw transcript: `*_transcript.txt`
- Formatted markdown: `*_transcript.md`

## Trigger

- `/transcribe`
- "transcribe video X"
- "convert video to transcript"