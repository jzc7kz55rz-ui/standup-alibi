"""One original line for make.fun's "Standup Alibi Sprint" bounty."""

from pathlib import Path

LINE = "Sorry I missed standup — my alarm and I had a performance review, and it turns out I have been underperforming at waking up for six months."
LIMIT = 180  # the gate takes 1..180 characters; the line must fit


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
