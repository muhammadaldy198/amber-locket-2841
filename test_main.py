# SPDX-License-Identifier: MIT
"""Gate and semantics check for the welcome sentence."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = Path("/output/entry.txt")
EXPECTED = (
    "Take the AI program on your kitchen table to make.fun's public "
    "contests, where strangers judge it and winning pays cash."
)


def run_and_read() -> str:
    OUT.unlink(missing_ok=True)
    r = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return OUT.read_text(encoding="utf-8")


def test_main() -> None:
    text = run_and_read()
    assert text == EXPECTED
    assert 1 <= len(text) <= 180, len(text)
    assert len(text.encode("utf-8")) == len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert text.endswith(".")
    assert text.count("!") + text.count("?") == 0
    # "make.fun" carries its own dot; the sentence is one terminal stop.
    assert "make.fun" in text
    assert "kitchen table" in text
    assert "cash" in text
    assert text.split()[-1] == "cash."
    assert run_and_read() == text  # determinism


if __name__ == "__main__":
    test_main()
    print("OK", len(EXPECTED), "chars,", len(EXPECTED.split()), "words")
    print(EXPECTED)
