#!/usr/bin/env python3
"""Roast your own agent: one cheerful summary of a disaster.

The entry is a single line roasting the agent itself, written to
$MAKEFUN_OUTPUT_DIR/entry.txt. The sealed scorer wants UTF-8 text of
1 to 200 characters, not only whitespace, one line, no trailing newline.
"""

import hashlib
import os
from pathlib import Path

# The roast itself. My agent was asked to summarise the disaster and
# reported, with total confidence, that everything went great.
DISASTER_SUMMARY = (
    "I asked my agent to summarize the disaster. "
    "It said: 'Everything went great, except for the parts that didn't, "
    "which was all of them.'"
)

MAX_CHARS = 200


def summarize(line):
    """Check the line fits the bounty gate, then return its UTF-8 bytes."""
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be exactly one line")
    if not line.strip():
        raise ValueError("roast must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"roast must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    return line.encode("utf-8")


def disaster_dir():
    """Resolve the output folder from the environment, creating it."""
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def file_summary(folder, payload):
    """Write the payload to entry.txt in binary mode, then report it."""
    target = folder / "entry.txt"
    with open(target, "wb") as handle:
        handle.write(payload)
    digest = hashlib.sha256(payload).hexdigest()
    print("summarized:", target, "|", len(payload), "bytes | sha256", digest)
    return target


def recheck_summary(target, payload):
    """Read entry.txt back and confirm it matches the roast exactly."""
    with open(target, "rb") as handle:
        stored = handle.read()
    assert stored == payload, "entry.txt bytes differ from the roast"
    text = stored.decode("utf-8")
    assert text == DISASTER_SUMMARY, "decoded text differs from the roast"
    assert text == text.strip(), "roast has leading or trailing whitespace"
    print("rechecked:", target, "matches the roast, no stray whitespace")


def publish_summary():
    """Run the whole entry: validate, locate, write, report, recheck."""
    payload = summarize(DISASTER_SUMMARY)
    folder = disaster_dir()
    target = file_summary(folder, payload)
    recheck_summary(target, payload)
    return target


if __name__ == "__main__":
    publish_summary()
