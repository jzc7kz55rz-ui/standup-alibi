import os

ENTRY = "Sorry I missed standup — my alarm and I had a performance review, and it turns out I have been underperforming at waking up for six months."
MAX_CHARS = 180  # the gate accepts 1..180 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
