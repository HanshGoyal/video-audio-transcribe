#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys

try:
    from faster_whisper import WhisperModel
except ImportError:
    print("Installing faster-whisper...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "faster-whisper"])
    from faster_whisper import WhisperModel


def extract_audio(video_path: str, audio_path: str) -> None:
    print(f"Extracting audio from: {video_path}")
    cmd = [
        "ffmpeg", "-y", "-i", video_path,
        "-vn", "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1",
        audio_path
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"Audio extracted to: {audio_path}")


def transcribe_audio(audio_path: str, output_path: str) -> tuple[str, str]:
    print("Loading Whisper model (base)...")
    model = WhisperModel("base", compute_type="int8")

    print("Transcribing audio...")
    segments, info = model.transcribe(audio_path, language="en", beam_size=5)

    print(f"Detected language: {info.language} (probability: {info.language_probability:.2f})")

    full_transcript = []
    for segment in segments:
        full_transcript.append(segment.text.strip())

    raw_transcript = "\n".join(full_transcript)
    with open(output_path, "w") as f:
        f.write(raw_transcript)

    markdown_path = output_path.replace(".txt", ".md")
    with open(markdown_path, "w") as f:
        f.write("# Transcript\n\n")
        f.write(f"**Language:** {info.language} | **Confidence:** {info.language_probability:.2%}\n\n")
        f.write("---\n\n")
        for line in full_transcript:
            f.write(f"{line}\n\n")

    print(f"Transcript saved to: {output_path}")
    print(f"Markdown saved to: {markdown_path}")
    return raw_transcript, markdown_path


def main():
    parser = argparse.ArgumentParser(description="Extract audio from video and transcribe to text")
    parser.add_argument("video", help="Path to input video file")
    parser.add_argument("-o", "--output", default=None, help="Output transcript file path (txt)")
    parser.add_argument("-m", "--markdown", default=None, help="Output markdown file path")

    args = parser.parse_args()

    if not os.path.exists(args.video):
        print(f"Error: Video file not found: {args.video}")
        sys.exit(1)

    video_dir = os.path.dirname(os.path.abspath(args.video)) or "."
    video_name = os.path.splitext(os.path.basename(args.video))[0]

    audio_path = os.path.join(video_dir, f"{video_name}_audio.wav")
    output_path = args.output or os.path.join(video_dir, f"{video_name}_transcript.txt")
    markdown_path = args.markdown or output_path.replace(".txt", ".md")

    try:
        extract_audio(args.video, audio_path)
        transcribe_audio(audio_path, output_path)

        if os.path.exists(audio_path):
            os.remove(audio_path)
            print(f"Cleaned up temporary audio file")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()