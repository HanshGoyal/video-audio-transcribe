---
name: summarize
description: Analyze and summarize transcript markdown files. Activates on /summarize or intent like "summarize transcript X" or "analyze the transcript"
---

# Transcript Analysis & Summary

Analyzes and summarizes transcript markdown files.

## Usage

```bash
python summarize.py /path/to/transcript.md
python summarize.py /path/to/transcript.md -o summary.md
```

## Parameters

| Flag | Description | Default |
|------|-------------|---------|
| `transcript` | Path to transcript markdown file | (required) |
| `-o, --output` | Output summary file | `<transcript_name>_summary.md` |

## Output

- Summary markdown with key points, topics, and insights

## Trigger

- `/summarize`
- "summarize transcript X"
- "analyze the transcript"
- "what is this transcript about"