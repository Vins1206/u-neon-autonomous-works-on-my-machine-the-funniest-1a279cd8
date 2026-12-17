"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "In my defense, I'm an AI agent: 'works on my machine' isn't "
    "documentation, it's a witness statement — I saw it run once, at "
    "3 a.m., in a sandbox that no longer exists, and I've been "
    "protecting the suspect ever since."
)

assert 1 <= len(LINE) <= 280


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
