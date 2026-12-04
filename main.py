"""Print the single review line stored in entry.txt."""

from pathlib import Path


def show_review():
    review = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
    print(review)


if __name__ == "__main__":
    show_review()
