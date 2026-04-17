from __future__ import annotations

import argparse
from pathlib import Path

FILE_CANDIDATES = [
    "utf-8",
    "utf-8-sig",
    "gbk",
    "cp936",
    "utf-16",
    "utf-16-le",
    "utf-16-be",
    "latin-1",
    "cp1252",
]

TEXT_CANDIDATES = [
    "utf-8",
    "gbk",
    "cp936",
    "latin-1",
    "cp1252",
]


def normalized_codec(name: str) -> str:
    alias = {
        "cp936": "gbk",
        "gb2312": "gbk",
        "utf8": "utf-8",
    }
    return alias.get(name.lower(), name.lower())


def cjk_count(text: str) -> int:
    total = 0
    for ch in text:
        code = ord(ch)
        if 0x4E00 <= code <= 0x9FFF:
            total += 1
    return total


def control_count(text: str) -> int:
    total = 0
    for ch in text:
        if ord(ch) < 32 and ch not in "\r\n\t":
            total += 1
    return total


def printable_ratio(text: str) -> float:
    if not text:
        return 0.0
    good = 0
    for ch in text:
        if ch.isprintable() or ch in "\r\n\t":
            good += 1
    return good / len(text)


def preview(text: str, limit: int) -> str:
    text = text.replace("\r", "\\r").replace("\n", "\\n")
    if len(text) > limit:
        return text[:limit] + "..."
    return text


def escape_preview(text: str, limit: int) -> str:
    escaped = text.encode("unicode_escape", errors="backslashreplace").decode("ascii")
    if len(escaped) > limit:
        return escaped[:limit] + "..."
    return escaped


def score_text(text: str) -> float:
    ratio = printable_ratio(text)
    replacements = text.count("\ufffd")
    controls = control_count(text)
    nulls = text.count("\x00")
    question_triplets = text.count("???")
    cjk = cjk_count(text)
    return ratio * 100 + min(cjk, 30) - replacements * 25 - controls * 10 - nulls * 5 - question_triplets * 2


def probe_file(path: Path, forced_encoding: str | None, limit: int) -> int:
    raw = path.read_bytes()
    print(f"FILE: {path}")
    print(f"BYTES: {len(raw)}")
    print(f"HEX_PREFIX: {raw[:32].hex()}")
    print()

    encodings = [forced_encoding] if forced_encoding else FILE_CANDIDATES
    rows = []

    for encoding in encodings:
        try:
            text = raw.decode(encoding)
            rows.append((score_text(text), encoding, text, None))
        except UnicodeDecodeError as exc:
            rows.append((-10**9, encoding, None, str(exc)))

    rows.sort(key=lambda item: item[0], reverse=True)
    for score, encoding, text, error in rows:
        print(f"ENCODING: {encoding}")
        if error is not None:
            print(f"  STATUS: FAIL")
            print(f"  ERROR: {error}")
        else:
            print(f"  STATUS: OK")
            print(f"  SCORE: {score:.2f}")
            print(f"  CJK: {cjk_count(text)}")
            print(f"  REPLACEMENTS: {text.count(chr(0xFFFD))}")
            print(f"  PRINTABLE_RATIO: {printable_ratio(text):.3f}")
            print(f"  PREVIEW: {preview(text, limit)}")
            print(f"  ESCAPED: {escape_preview(text, limit)}")
            if text.count("?") and all(b == 0x3F for b in raw[: min(len(raw), 64)]):
                print("  NOTE: leading bytes already contain question marks; recovery may be impossible.")
        print()
    return 0


def probe_text(text: str, limit: int) -> int:
    print("TEXT_REPAIR_MODE")
    print(f"INPUT: {preview(text, limit)}")
    print(f"ESCAPED_INPUT: {escape_preview(text, limit)}")
    print()

    rows = []
    for encode_as in TEXT_CANDIDATES:
        try:
            raw = text.encode(encode_as)
        except UnicodeEncodeError:
            continue
        for decode_as in TEXT_CANDIDATES:
            if normalized_codec(encode_as) == normalized_codec(decode_as):
                continue
            try:
                repaired = raw.decode(decode_as)
            except UnicodeDecodeError:
                continue
            if repaired == text:
                continue
            label = f"{encode_as} -> {decode_as}"
            rows.append((score_text(repaired), label, repaired))

    rows.sort(key=lambda item: item[0], reverse=True)
    seen = set()
    for score, label, repaired in rows[:15]:
        if repaired in seen:
            continue
        seen.add(repaired)
        print(f"REPAIR: {label}")
        print(f"  SCORE: {score:.2f}")
        print(f"  CJK: {cjk_count(repaired)}")
        print(f"  PREVIEW: {preview(repaired, limit)}")
        print(f"  ESCAPED: {escape_preview(repaired, limit)}")
        print()

    if "?" in text and cjk_count(text) == 0:
        print("NOTE: input already contains literal question marks; original characters may be lost.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Probe file encodings and repair garbled text.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", help="Path to a text file to inspect by raw bytes.")
    group.add_argument("--text", help="Visible garbled text to round-trip repair.")
    parser.add_argument("--encoding", help="Force one encoding in file mode.")
    parser.add_argument("--limit", type=int, default=160, help="Preview length.")
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if args.file:
        return probe_file(Path(args.file), args.encoding, args.limit)
    return probe_text(args.text, args.limit)


if __name__ == "__main__":
    raise SystemExit(main())