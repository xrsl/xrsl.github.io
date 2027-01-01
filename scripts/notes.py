"""Check published notes and keep the homepage's latest-notes list current.

    python scripts/notes.py           rewrite the list in docs/index.md
    python scripts/notes.py --check   change nothing, exit 1 on a fault or a stale list
"""

import re
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
START, END = "<!-- latest:start -->", "<!-- latest:end -->"
MIN_WORDS, MAX_WORDS = 100, 200


@dataclass(frozen=True)
class Note:
    slug: str
    title: str
    date: date | None
    category: str
    words: int


def _parse(path: Path) -> tuple[Note, bool]:
    """Return the note and whether it is a draft."""
    text = path.read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    # ponytail: flat `key: value` front matter only; use a YAML parser if notes need nesting
    meta = dict(re.findall(r"^(\w+):\s*(.+?)\s*(?:#.*)?$", front[1], re.M)) if front else {}
    body = text[front.end() :] if front else text
    body = re.sub(r"^ *```.*?^ *```", "", body, flags=re.S | re.M)
    body = re.sub(r"<pre>.*?</pre>", "", body, flags=re.S)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    title = re.search(r"^# (.+)$", body, re.M)
    prose = re.sub(r"^# .+$", "", body, count=1, flags=re.M)
    prose = re.sub(r"\]\([^)]*\)", "]", prose)  # link text counts, its URL does not
    try:
        day = date.fromisoformat(meta.get("date", ""))
    except ValueError:
        day = None
    note = Note(
        slug=path.stem,
        title=title[1] if title else path.stem,
        date=day,
        category=meta.get("categories", "").strip("[]").split(",")[0].strip(),
        words=sum(any(c.isalnum() for c in word) for word in prose.split()),
    )
    return note, meta.get("draft", "").lower() == "true"


def load(posts: Path) -> list[Note]:
    """Published notes, newest first, then by slug."""
    parsed = [_parse(path) for path in sorted(posts.glob("*.md"))]
    notes = [note for note, draft in parsed if not draft]
    return sorted(notes, key=lambda n: n.date or date.min, reverse=True)


def problems(notes: list[Note]) -> list[str]:
    found = []
    for n in notes:
        if n.date is None:
            found.append(f"{n.slug}.md: needs a date like 2027-01-31")
        if not n.category:
            found.append(f"{n.slug}.md: needs a category, like categories: [Agents]")
        if not MIN_WORDS <= n.words <= MAX_WORDS:
            found.append(
                f"{n.slug}.md: {n.words} words, keep it to {MIN_WORDS}-{MAX_WORDS}"
            )
    return found


def render(notes: list[Note]) -> str:
    if not notes:
        return "First notes coming soon."
    return "\n".join(
        f"- [{n.title}](notes/posts/{n.slug}.md) <span>{n.category}</span>" for n in notes[:3]
    )


def main() -> int:
    notes, index = load(DOCS / "notes" / "posts"), DOCS / "index.md"
    old = index.read_text(encoding="utf-8")
    head, _, rest = old.partition(START)
    _, found, tail = rest.partition(END)
    faults = problems(notes)
    if not found:
        faults.append(f"index.md: needs {START} and {END}")
    new = f"{head}{START}\n\n{render(notes)}\n\n{END}{tail}"
    if not faults and new != old:
        if "--check" in sys.argv:
            faults.append("index.md: latest notes are stale, run `just docs latest`")
        else:
            index.write_text(new, encoding="utf-8")
    print("\n".join(faults) or f"{len(notes)} published notes, no faults")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
