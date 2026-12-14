"""Check ACE Music V1 Flash v0.1.2 text inputs without loading a model."""

import argparse
import json
from pathlib import Path
import re
import sys


LIMIT = 4096
FENCE = re.compile(r"^[ \t]*```(?:text|plaintext|txt|json)?[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.M | re.S)


def fields(text):
    """Read a sessions body or the Description and Lyrics blocks in a reply."""
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n").strip()
    blocks = [block.strip() for block in FENCE.findall(text)]
    if len(blocks) == 1 and blocks[0].startswith("{"):
        text = blocks[0]
    if text.startswith("{"):
        obj = json.loads(text)
        if not isinstance(obj.get("caption"), str) or not isinstance(obj.get("lyrics", ""), str):
            raise ValueError("Use a string caption and optional string lyrics.")
        return obj["caption"], obj.get("lyrics", "")
    if len(blocks) not in (1, 2):
        raise ValueError("Provide one Description block, optionally a Lyrics block, or an API JSON object.")
    return blocks[0], blocks[1] if len(blocks) == 2 else ""


def check(caption, lyrics, mode):
    caption, lyrics = caption.strip(), lyrics.strip()
    if not caption:
        raise ValueError("Description is required.")
    if re.search(r"(?im)^#\s+(caption|lyrics?)\s*$", caption + "\n" + lyrics):
        raise ValueError("Remove internal field headers. ACE supplies them.")
    lines = [line.strip() for line in lyrics.splitlines()]
    tags_only = all(re.fullmatch(r"(?:\[[^\]]+\]\s*)*", line) for line in lines)
    if mode == "vocal" and tags_only:
        raise ValueError("Add sung words. ACE treats empty or tag-only lyrics as instrumental.")
    if mode == "instrumental" and not tags_only:
        raise ValueError("Clear the Lyrics field. ACE could sing this text.")
    raw = len(caption) + len(lyrics)
    # The model receives trimmed lyric lines and a single marker for instrumentals.
    body = "[Instrumental]" if tags_only else "\n".join(lines)
    model = 21 + len(caption) + len(body)
    if max(raw, model) > LIMIT:
        raise ValueError(f"Input {raw}, model {model}. Shorten by at least {max(raw, model)-LIMIT} characters.")
    return raw, model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("vocal", "instrumental"))
    parser.add_argument("file", nargs="?", type=Path, help="UTF-8 draft, defaults to stdin")
    args = parser.parse_args()
    try:
        data = args.file.read_bytes() if args.file else sys.stdin.buffer.read()
        caption, lyrics = fields(data.decode("utf-8-sig"))
        raw, model = check(caption, lyrics, args.mode)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.mode == "instrumental" and lyrics.strip():
        print("Note: ACE discards tag-only lyrics. Move cues to Description and leave Lyrics empty.")
    print(f"OK {args.mode} | input {raw}/{LIMIT} | model {model}/{LIMIT} characters")


if __name__ == "__main__":
    main()
