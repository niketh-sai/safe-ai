"""Run the three sample cases and fail if any result differs from expectation."""

from checker import check_answer
from examples import EXAMPLES


def main() -> int:
    failed = False
    for example in EXAMPLES:
        actual = [result.verdict for result in check_answer(example["reference"], example["answer"])]
        ok = actual == example["expected"]
        print(f"{'PASS' if ok else 'FAIL'} {example['name']}: expected {example['expected']}, got {actual}")
        failed |= not ok
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
