"""Aica Boss Line.

A make.fun entry for "u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70".

Deterministic and standard-library only: validates the entry text,
runs a strengthened self-check on its specifics (exact length, required
details in order, no tabs, quoted sign-off intact), and writes it to
``/output/entry.txt`` (falling back to ``./output/entry.txt`` when
``/output`` is not writable, e.g. on a local run).
"""

import os
from pathlib import Path

ENTRY = "Per my last email — which you clearly used as a coaster — final_v7_REAL was approved by you, at 2:07 a.m., with the words 'ship it, I trust you.'"

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 200
EXPECTED_LENGTH = 145
REQUIRED = ['final_v7_REAL', '2:07 a.m.', 'coaster']


def validate(text):
    """Reject anything that is not one clean, single-spaced line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}"
        )
    return text


def self_check(text):
    """Pin the exact final text so an accidental edit fails loudly."""
    validate(text)
    assert len(text) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    for detail in REQUIRED:
        assert detail in text, f"missing specific detail: {detail}"
    assert text.index("coaster") < text.index("final_v7_REAL"), "setup before punchline"
    assert text.endswith("'ship it, I trust you.'"), "quoted sign-off must close the line"
    assert text.count("—") == 2, "both em-dash asides must survive"
    assert len(text.split()) >= 15, "entry looks truncated"


def main():
    self_check(ENTRY)
    data = (validate(ENTRY) + "\n").encode("utf-8")
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(data)
        out_path = OUTPUT_PATH
    except OSError:
        # Fallback for local runs where /output is not writable.
        out_path = Path(os.getcwd()) / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
