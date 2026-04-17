# Garbled Text Playbook

## Common Cases

### Case A: UTF-8 bytes decoded as GBK or CP936

Typical symptom:

- readable ASCII mixed with wrong Chinese characters
- filenames like a correct Chinese path turned into different Chinese-looking text

Typical repair idea:

- take the visible garbled string
- encode it with the codec that misread the bytes, often `gbk` or `cp936`
- decode the resulting bytes with `utf-8`

### Case B: UTF-8 bytes decoded as Latin-1 or CP1252

Typical symptom:

- strings full of `?`, `?`, `?`, `?`, or similar mojibake

Typical repair idea:

- encode the visible garbled string as `latin-1` or `cp1252`
- decode the bytes with `utf-8`

### Case C: Question-mark replacement

Typical symptom:

- `???` or many `?` characters
- missing original CJK characters

Interpretation:

- if the raw bytes are still non-ASCII, the console is probably wrong
- if the raw bytes are already `0x3F`, the replacement already happened and recovery is usually impossible without another source

## Fast Decision Tree

1. If the visible text is wrong but still made of printable characters, try text repair.
2. If Python throws a codec exception while reading a file, inspect bytes and test explicit encodings.
3. If only the terminal is wrong, keep the file unchanged and fix display or use escaped previews.
4. If the data already contains literal question marks, report possible loss instead of pretending the text can always be recovered.

## Windows Tactics

- Prefer Python byte inspection over shell display.
- Use `Path.glob(...)` or directory enumeration when a copied path literal is garbled.
- Use `repr(text)` or `text.encode('unicode_escape').decode()` to view stable debug output.
- Use explicit `encoding='utf-8'` or `encoding='gbk'` instead of locale defaults.

## Frequent Pitfalls

- Trusting terminal output too early.
- Overwriting the file before confirming a readable preview.
- Assuming every garbled string is a file-encoding issue when it may only be a console-encoding issue.
- Treating `???` as always recoverable.
- Forgetting that some helper scripts and validators on Windows still read text with the system ANSI codec by default.