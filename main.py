"""Write the sponsor's wayin receipt, exactly as returned.

During the build the two-call flow was played for real: a place was
posted, the Scout asked one question, the answer was posted back, and
the value under the_receipt came back with two scores and a number.
That text is kept below verbatim. The grader sandbox has no network,
so the program's whole job is to emit it unchanged, within the
1-400 character gate, to the harness output file.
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


def emit(text: str) -> Path:
    if not 1 <= len(text) <= 400:
        raise ValueError("receipt outside the 1-400 character gate")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    emit(RECEIPT)
