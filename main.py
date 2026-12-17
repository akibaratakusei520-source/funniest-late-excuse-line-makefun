"""Funniest one-line excuse for being late; writes /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: my GPS rerouted me through my childhood, "
    "and every street made me stop and reconsider my life choices."
)


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
