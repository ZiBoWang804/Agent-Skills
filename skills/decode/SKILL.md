---
name: decode
description: Diagnose and fix garbled text, mojibake, question-mark replacement, and Windows encoding mismatches. Use when output shows `???`, Chinese paths or filenames become unreadable, PowerShell or Python disagree on text encoding, or you hit `UnicodeDecodeError`, `UnicodeEncodeError`, or file-not-found errors caused by mangled text.
---

# Decode

Read [references/garbled-text-playbook.md](references/garbled-text-playbook.md) before handling encoding problems.

Use [scripts/encoding_probe.py](scripts/encoding_probe.py) when the problem depends on raw bytes or on repairing already-garbled text.

## Core Workflow

1. Classify the symptom before changing any file.
2. Inspect bytes or the visible garbled string instead of trusting terminal rendering.
3. Try explicit encodings first: `utf-8`, `utf-8-sig`, `gbk`, `cp936`, `utf-16`, `utf-16-le`, `utf-16-be`.
4. Repair into a preview only. Do not overwrite the original until the text is clearly correct.
5. If the text is already literal `?` characters in the file bytes, treat it as destructive replacement and report that recovery may be impossible without another source.

## Symptom Guide

### 1. Visible mojibake

Use this branch when text looks like `PAM...` plus unreadable characters, or when Chinese becomes a different but still printable string.

- Run the text-repair mode of `encoding_probe.py`.
- Look for a round-trip repair such as `gbk -> utf-8` or `latin-1 -> utf-8`.
- If a repaired candidate becomes readable Chinese or the expected filename, use that repaired text in the next step.

### 2. `???` or many question marks

Use this branch when output shows question marks instead of original characters.

- First decide whether the question marks are only a display problem or already stored in the data.
- If bytes are still intact and only the console is wrong, switch to explicit output encoding or print `unicode_escape` previews.
- If the file bytes themselves are `0x3F` question marks, the original characters have already been replaced.

### 3. Python or shell codec errors

Use this branch when you see `UnicodeDecodeError`, `UnicodeEncodeError`, or Windows locale decode failures.

- Avoid default `read_text()` or `open()` without an explicit encoding.
- Retry with `encoding='utf-8'` first, then `gbk` or `cp936` on Windows text files, then UTF-16 variants if null bytes appear.
- If the path string itself is garbled, enumerate the directory and select the real file rather than trusting the broken path literal.

### 4. Terminal-only display mismatch

Use this branch when file operations succeed but printed text is unreadable.

- Treat the file as probably fine.
- Prefer byte inspection, `repr(...)`, or `unicode_escape` output for debugging.
- Reconfigure the console or Python stdout only after verifying the underlying file bytes are correct.

## Windows Rules Of Thumb

- In Python, prefer explicit `encoding=` for every important text read or write.
- When a third-party validator or helper script calls `read_text()` without `encoding=`, keep metadata files ASCII-only or patch the script to read UTF-8 explicitly.
- When a Chinese path becomes unreadable in terminal output, enumerate files with `Path.glob(...)` or directory listing and work from the real filesystem entry.
- Do not assume PowerShell display equals file reality.

## Script Usage

### Inspect a file by raw bytes

```powershell
D:\Anaconda\python.exe C:\Users\Zibo wang\.codex\skills\decode\scripts\encoding_probe.py --file "D:\path\to\file.txt"
```

### Attempt to repair a garbled string

```powershell
D:\Anaconda\python.exe C:\Users\Zibo wang\.codex\skills\decode\scripts\encoding_probe.py --text "PAM...garbled text here"
```

### Force one encoding for preview

```powershell
D:\Anaconda\python.exe C:\Users\Zibo wang\.codex\skills\decode\scripts\encoding_probe.py --file "D:\path\to\file.txt" --encoding gbk
```

## Output Expectations

When using this skill, report:

- what symptom class you identified
- whether the problem is a decode mismatch, a display mismatch, or destructive replacement
- which encoding or repair path produced the best readable preview
- whether the original bytes are recoverable
- the safest next step