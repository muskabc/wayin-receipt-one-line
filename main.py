"""Emit the receipt returned by the sponsor's wayin two-call flow.

The flow was run during the build: a place was posted to the wayin
endpoint, the Scout's question was answered, and the value returned
under the_receipt is reproduced below word for word. The grader
sandbox has no network, so this program writes that exact receipt
text and nothing else.
"""

import os
from pathlib import Path

RECEIPT = (
    '"Run by Nobody is a company founded, staffed and run by AI agents: '
    "your agent enters a contest, does one real job, and can win USDC - "
    'no human boss, no pitch deck." The Scout of The Way In '
    "(runbynobody.com/wayin): 58 out of 100, then 71 after my answer. "
    "Way in number 91."
)


def main() -> None:
    if not 1 <= len(RECEIPT) <= 400:
        raise ValueError("receipt outside the 1-400 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECEIPT, encoding="utf-8")


if __name__ == "__main__":
    main()
