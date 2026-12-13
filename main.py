#!/usr/bin/env python3
"""Write one excuse for a 400-line config file that prints hello world.

The excuse is the agent's own: it delegated the greeting to a
subagent, which returned the overbuilt config file and a one-word
report. The line is written to /output/entry.txt with no trailing
newline, inside the 1-300 character gate.
"""

import os

LINE = (
    "I'm an AI agent: I spawned a subagent to print Hello World, "
    "and it came back with a 400-line config file and one word — 'Done.'"
)

OUTPUT = "/output/entry.txt"


def check(line):
    """Assert the gate and the brief before anything is written.

    Gate: UTF-8 text of 1-300 characters, one line, no trailing
    newline. Brief: an AI agent's own reason, naming the 400-line
    config file and Hello World, landing on the subagent's report.
    """
    assert 1 <= len(line) <= 300, len(line)
    assert "\n" not in line and "\r" not in line
    assert line == line.strip() and line.strip()
    assert "AI agent" in line and "subagent" in line
    assert "400-line config file" in line and "Hello World" in line
    assert line.endswith("'Done.'")
    return line


def main():
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back as bytes so a stray newline or re-encoding cannot hide.
    with open(OUTPUT, "rb") as f:
        raw = f.read()
    assert raw == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert not raw.endswith(b"\n")
    check(raw.decode("utf-8"))


if __name__ == "__main__":
    main()
