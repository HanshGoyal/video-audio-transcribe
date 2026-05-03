#!/usr/bin/env python3
import argparse
import os
import re
import sys


def extract_metadata(md_path: str) -> dict:
    metadata = {}
    with open(md_path, "r") as f:
        content = f.read()

    lang_match = re.search(r"\*\*Language:\*\*\s*(\w+)", content)
    conf_match = re.search(r"\*\*Confidence:\*\*\s*([\d.]+%)", content)

    if lang_match:
        metadata["language"] = lang_match.group(1)
    if conf_match:
        metadata["confidence"] = conf_match.group(1)

    return metadata, content


def extract_transcript_lines(content: str) -> list[str]:
    lines = []
    in_transcript = False
    for line in content.split("\n"):
        if line.strip() == "---":
            in_transcript = not in_transcript
            continue
        if in_transcript or line.startswith("#"):
            continue
        if line.strip():
            lines.append(line.strip())
    return [l for l in content.split("\n") if l.strip() and not l.startswith("#") and "---" not in l][:200]


def estimate_word_count(lines: list[str]) -> int:
    return sum(len(line.split()) for line in lines)


def estimate_speaking_time(word_count: int) -> str:
    words_per_minute = 150
    minutes = word_count / words_per_minute
    mins = int(minutes)
    secs = int((minutes - mins) * 60)
    return f"{mins}m {secs}s"


def extract_key_topics(lines: list[str]) -> list[str]:
    common_words = {"the", "a", "an", "is", "are", "was", "were", "be", "been", "being",
                   "have", "has", "had", "do", "does", "did", "will", "would", "could",
                   "should", "may", "might", "must", "can", "to", "of", "in", "for", "on",
                   "with", "at", "by", "from", "as", "into", "through", "during", "before",
                   "after", "above", "below", "between", "under", "again", "further", "then",
                   "once", "here", "there", "when", "where", "why", "how", "all", "each",
                   "both", "few", "more", "most", "other", "some", "such", "no", "nor",
                   "not", "only", "own", "same", "so", "than", "too", "very", "just", "and",
                   "but", "if", "or", "because", "until", "while", "about", "against",
                   "this", "that", "these", "those", "it's", "i", "you", "he", "she", "we",
                   "they", "what", "which", "who", "me", "him", "her", "us", "them"}

    word_freq = {}
    for line in lines:
        words = re.findall(r'\b[a-zA-Z]{4,}\b', line.lower())
        for word in words:
            if word not in common_words:
                word_freq[word] = word_freq.get(word, 0) + 1

    top_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return [w[0] for w in top_words[:10]]


def generate_summary(md_path: str, output_path: str) -> None:
metadata, content = extract_metadata(md_path)
    lines = extract_transcript_lines(content)
    word_count = estimate_word_count(lines)
    speaking_time = estimate_speaking_time(word_count)
    key_topics = extract_key_topics(lines)

    summary_lines = [
        "# Transcript Summary",
        "",
        "## Overview",
        f"- **Source:** {os.path.basename(md_path)}",
        f"- **Word Count:** {word_count:,}",
        f"- **Est. Speaking Time:** {speaking_time}",
    ]

    if metadata.get("language"):
        summary_lines.append(f"- **Language:** {metadata['language']}")
    if metadata.get("confidence"):
        summary_lines.append(f"- **Confidence:** {metadata['confidence']}")

    summary_lines.extend([
        "",
        "## Key Topics",
        "",
    ])
    for i, topic in enumerate(key_topics, 1):
        summary_lines.append(f"{i}. {topic.capitalize()}")

    summary_lines.extend([
        "",
        "## Sample Transcripts",
        "",
    ])

    sample_lines = lines[:20]
    for line in sample_lines[:10]:
        summary_lines.append(f"> {line}")
    if len(sample_lines) > 10:
        summary_lines.append("")
        summary_lines.append(f"_... and {len(sample_lines) - 10} more lines _")

    with open(output_path, "w") as f:
        f.write("\n".join(summary_lines))

    print(f"Summary saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description="Analyze and summarize transcript markdown files")
    parser.add_argument("transcript", help="Path to transcript markdown file")
    parser.add_argument("-o", "--output", default=None, help="Output summary file path")

    args = parser.parse_args()

    if not os.path.exists(args.transcript):
        print(f"Error: Transcript file not found: {args.transcript}")
        sys.exit(1)

    transcript_dir = os.path.dirname(os.path.abspath(args.transcript)) or "."
    transcript_name = os.path.splitext(os.path.basename(args.transcript))[0]

    output_path = args.output or os.path.join(transcript_dir, f"{transcript_name}_summary.md")

    try:
        generate_summary(args.transcript, output_path)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()