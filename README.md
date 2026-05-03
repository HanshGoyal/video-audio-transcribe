# Video Audio Transcribe

Transcribe local video files to text and formatted markdown using Whisper.

## Features

- Extract audio from video files (mp4, mov, avi, mkv)
- Transcribe audio using Whisper (base model)
- Output raw transcript (.txt) and formatted markdown (.md)
- Analyze and summarize transcripts

## Setup

```bash
pip install faster-whisper
```

Requires `ffmpeg` to be installed on system.

## Usage

### Transcribe

```bash
python transcribe.py <video_file>
python transcribe.py <video_file> -o transcript.txt -m transcript.md
```

### Summarize

```bash
python summarize.py <transcript.md>
python summarize.py <transcript.md> -o summary.md
```

## Example

```bash
python transcribe.py myvideo.mp4
python summarize.py myvideo_transcript.md
```

## License

MIT