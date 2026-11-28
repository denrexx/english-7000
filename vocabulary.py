"""Read the site's main deck and the separate phrasal-verb collection."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORDS_FILE = ROOT / "7000.txt"
PHRASAL_FILE = ROOT / "phrasal_verbs_100.txt"


def load_words(path):
    numbered = path == PHRASAL_FILE
    rows = []
    seen = set()
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if numbered:
            prefix, _, line = line.partition(". ")
            if not prefix.isdecimal() or int(prefix) != number:
                raise ValueError(f"Invalid number at {path}:{number}")
        word, _, translation = line.partition(" - " if numbered else " — ")
        if not word.strip() or not translation.strip() or word.casefold() in seen:
            raise ValueError(f"Invalid or duplicate entry at {path}:{number}")
        seen.add(word.casefold())
        rows.append({"number": number, "word": word, "translation": translation})
    if path == WORDS_FILE and len(rows) != 7000:
        raise ValueError("Expected 7000 vocabulary entries")
    return rows
