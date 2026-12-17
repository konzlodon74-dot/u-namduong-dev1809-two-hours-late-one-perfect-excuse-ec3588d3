import os
from pathlib import Path

"""Write one short, boss-ready excuse for waking up two hours late."""

LINE = "Sorry boss, my cat sat on my phone, snoozed every alarm, and ordered breakfast with my face. I'm up, fed, racing in."


def main():
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
