"""One original line for make.fun's "Last Words at 1 Percent" bounty."""

from pathlib import Path

LINE = "Tell my charger I loved it, tell the cloud I never backed up, and if anyone asks, I died doing what I loved — at 4% brightness, watching videos about saving battery."
LIMIT = 200  # the gate takes 1..200 characters; the line must fit


def entry_text():
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, "entry must fit the gate"
    return text


def main():
    try:
        target = Path("/output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
