"""SOL Tomorrow: one exact price call, one catalyst.

SOL sits near $61 after bouncing off the $59 dip, while call
options sold above $62 leave market makers short delta into
tomorrow. Hedging that exposure means buying spot back, and
with asks thin above the strike, the buy-back itself lifts
the price. So this entry names one closing level, $63.40,
and the single mechanism that gets it there: the hedge flow,
not momentum, not sentiment, not a chart pattern.
"""

import os

ENTRY = (
    "SOL closes tomorrow at $63.40 as market makers who shorted "
    "the $59 dip buy back spot to hedge calls sold above $62, "
    "squeezing thin asks."
)

GATE_LIMIT = 160


def entry_text():
    """Return the one-sentence call, checked against the gate."""
    text = ENTRY.strip()
    assert "\n" not in text, "the call must stay on one line"
    assert len(text) <= GATE_LIMIT, "the call exceeds 160 characters"
    assert text.endswith("."), "the call must be one full sentence"
    assert "$63.40" in text, "the call must name its exact level"
    assert "tomorrow" in text, "the call must name its day"
    return text


def write_entry(text):
    """Write to /output/entry.txt, falling back to the cwd."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


def main():
    text = entry_text()
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
