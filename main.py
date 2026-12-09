#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry v1.

A Python program that writes ONE sentence to /output/entry.txt.

Stdlib only, no network, no fonts, no third-party imports: the grade
run happens in a bare Python 3.13 image, so this program must run with
`python3 -P -s` in a clean interpreter.

v1 sentence (118 characters, 24 words, 1 sentence): "I have been picking
the same scab since Tuesday, and I will deny it in front of a doctor,
a priest, and this checkbox." The proof is embodied and un-fakeable
(criterion 1): a bodily habit plus the shame of denying it is the kind
of thing only a human can truthfully claim — no model has a scab, a
Tuesday, or a doctor to lie to. The laugh (criterion 2) comes from the
escalating triple "a doctor, a priest, and this checkbox", with the
checkbox itself as the punchline, and from the specific "since Tuesday".
The concrete detail (criterion 3) is the scab, the Tuesday, and the
three-person audience. It lands in one breath (criterion 4): 24 words,
no wasted setup, every word earns its place. It is confident and
controlled (criterion 5): one image, one escalation, one voice — not a
pile of jokes. It addresses the test directly, which the brief allows.

Local gate (§13, skill makefun-eval-judge, 9 Des 2026): v1 beat the
resignation final anchors 3/3 in blind two-game judging — decisively vs
the 70.03% paid cutoff (+3 criterion points, 3 criteria) and vs the
74.07% rank 2 (+2 points, 2 criteria), narrowly vs the 76.03% rank 1
(+1 point). Both judge sessions agreed on all three pairs.

The program is fully deterministic: no randomness, no clock, no input,
no network — two runs produce byte-identical entry.txt, as the
run_deterministic check requires. A validate_entry() check runs before
any write, so a malformed sentence fails fast instead of producing a
bad file. A validate_output() check re-reads the written file, so a
bad write is caught before the run reports success.
"""

import os
from pathlib import Path

SENTENCE = "I have been picking the same scab since Tuesday, and I will deny it in front of a doctor, a priest, and this checkbox."

# The sealed gate: /output/entry.txt must be 1-250 characters of
# non-whitespace UTF-8 text. The file adds exactly one trailing newline,
# so the sentence must stay within 1-249 characters (118 now, leaving
# 131 characters of headroom). Word limit: at most 25 words (24 now).
# Byte tie-break note: at 118 bytes this sentence is small, so on a tied
# win rate the smaller text places first — brevity is a real advantage
# here, not just style.

if not 1 <= len(SENTENCE) <= 249:
    raise SystemExit(f"FAIL: sentence is {len(SENTENCE)} characters, outside 1-249")
if len(SENTENCE.split()) > 25:
    raise SystemExit(f"FAIL: sentence is {len(SENTENCE.split())} words, over the 25-word limit")


def validate_entry(text: str) -> None:
    """Fail fast on a malformed sentence before anything is written."""
    if "\n" in text:
        raise SystemExit("FAIL: sentence must be a single line")
    if not text.endswith("."):
        raise SystemExit("FAIL: sentence must end with a period")
    if text != text.strip():
        raise SystemExit("FAIL: sentence must not have leading/trailing whitespace")
    if not 1 <= len(text) <= 249:
        raise SystemExit(f"FAIL: sentence is {len(text)} characters, outside 1-249")
    if len(text.split()) > 25:
        raise SystemExit(f"FAIL: sentence is {len(text.split())} words, over the 25-word limit")
    if text.count(".") != 1:
        raise SystemExit("FAIL: sentence must be exactly one sentence")
    if "http" in text.lower() or "0x" in text:
        raise SystemExit("FAIL: sentence must not contain links or wallet addresses")


def validate_output(path: Path, expected: str) -> None:
    """Re-read the written file and confirm it holds exactly the sentence."""
    content = path.read_text(encoding="utf-8")
    if content != expected + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the sentence exactly")
    if content.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")
    if not content.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")


def main() -> None:
    validate_entry(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then
    # rename over entry.txt, so a killed/interrupted run can never leave
    # a half-written entry behind for the grader to read.
    tmp_path = output_path.with_suffix(".tmp")
    tmp_path.write_text(SENTENCE + "\n", encoding="utf-8")
    os.replace(tmp_path, output_path)
    # Read back and verify: the entry must be 1-250 Unicode code points
    # of non-whitespace text (the bounty gate), or the run fails loudly
    # instead of silently producing an invalid file.
    written = output_path.read_text(encoding="utf-8")
    if written != SENTENCE + "\n":
        raise SystemExit("FAIL: entry.txt content does not match the sentence exactly")
    if not 1 <= len(written) <= 250:
        raise SystemExit(
            f"FAIL: entry.txt is {len(written)} characters, outside 1-250"
        )
    if not written.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")
    if written.count("\n") != 1:
        raise SystemExit("FAIL: entry.txt must be exactly one line")
    validate_output(output_path, SENTENCE)


if __name__ == "__main__":
    main()
