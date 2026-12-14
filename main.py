#!/usr/bin/env python3
"""Write one oversleeping excuse to entry.txt.

The excuse in one breath: the alarm did its job, but the dream had
already run a full workday ending in a layoff, so the sleeper stayed
down and collected the severance in the only currency left - sleep.
"""

import os

LINE = (
    "My 6 a.m. alarm rang, but in my dream I'd worked all day and "
    "been laid off, so I collected my severance in sleep."
)


def candidate_paths():
    """Output locations, most preferred first."""
    paths = []
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(script_dir, "entry.txt"))
    # De-duplicate while keeping preference order, so a repeated
    # location is never retried after failing once.
    return list(dict.fromkeys(paths))


def checked_line():
    """The excuse, guaranteed inside the 1-120 character gate."""
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 120:
        line = line[:120].rstrip()
    return line


def main():
    line = checked_line()
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(line + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
