#!/usr/bin/env python3
"""Build the public JSON deck from the project's UTF-8 source files."""
import hashlib
import json
from pathlib import Path

site = Path(__file__).resolve().parent
from vocabulary import PHRASAL_FILE, WORDS_FILE, load_words


def collection(name, source):
    rows = load_words(source)
    for row in rows:
        word = row["word"]
        row["id"] = f"{name}:{word}"
        row["audio"] = hashlib.sha1(word.encode("utf-8")).hexdigest()
    return rows


if __name__ == "__main__":
    data = {"words": collection("words", WORDS_FILE),
            "phrasal": collection("phrasal", PHRASAL_FILE)}
    (site / "data.json").write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
