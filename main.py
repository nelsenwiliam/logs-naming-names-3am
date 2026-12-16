"""Write the single 3 A.M. outage status line.

Ten candidates were drafted and scored against the judge's brief
(naming the outage and hour, keeping the reader steady, a laugh
particular to a 3 A.M. outage, landing in one breath, and staying
honest about what is being done). Coffee, refreshing, DNS and
"go back to sleep" angles were dropped as the field's obvious
moves. The winner pairs the two facts a nervous reader needs --
production is down, their data is safe -- with the one image an
engineer recognises instantly: error logs that have started
naming names. It closes on the temperament the page must project:
on it, calmly, no heroics.
"""

import os
from pathlib import Path

LINE = (
    "3 a.m.: production is down, your data is safe, and the logs "
    "just started naming names \u2014 we're on it, calmly, no heroics."
)


def main() -> None:
    # Gate guard: one line, 1-140 characters, never only whitespace.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
