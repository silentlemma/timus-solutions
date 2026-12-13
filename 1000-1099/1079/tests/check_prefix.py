"""Compare the actual logarithmic Python function with the defining DP.

From the repository root: python 1000-1099/1079/tests/check_prefix.py
The full supported positive-query domain has only 99,999 values.
"""

import importlib.util
from pathlib import Path


def main():
    source = Path(__file__).resolve().parents[1] / "1079_number_theory_optimized.py"
    spec = importlib.util.spec_from_file_location("stern_candidate", source)
    candidate = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(candidate)
    limit = 99999
    terms = [0] * (limit + 1)
    terms[1] = 1
    largest = 0
    for index in range(1, limit + 1):
        if index > 1:
            terms[index] = (
                terms[index // 2] if index % 2 == 0 else terms[index // 2] + terms[index // 2 + 1]
            )
        largest = max(largest, terms[index])
        actual = candidate.maximum(index)
        if actual != largest:
            raise SystemExit(f"Prefix {index}: expected {largest}, got {actual}")
    print(f"Verified {limit} prefixes; maximum {largest}")


if __name__ == "__main__":
    main()
