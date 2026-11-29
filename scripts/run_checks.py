"""Zero-dependency check for the lab (use if pytest is unavailable)."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.rolling import rolling_max

CASES = [
    ([1, 3, 2, 5], [1, 3, 3, 5]),
    ([], []),
    ([5, 4, 3], [5, 5, 5]),
]


def main():
    failed = 0
    for values, expected in CASES:
        got = rolling_max(values)
        ok = got == expected
        status = "OK" if ok else "FAIL"
        print(
            f"{status} rolling_max({values!r}) -> {got!r} (expected {expected!r})"
        )
        if not ok:
            failed += 1
    if failed:
        print(f"\n{failed} failed")
        raise SystemExit(1)
    print("\nAll checks passed")


if __name__ == "__main__":
    main()
