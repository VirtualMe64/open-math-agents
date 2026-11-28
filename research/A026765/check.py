"""Check the A026765 formulas with integer arithmetic. Optionally compare an OEIS b-file."""
import argparse
from pathlib import Path


def row_sums(bound):
    older, prev = [], [1]
    values = [1]
    for n in range(1, bound + 1):
        row = [1]
        for k in range(1, n):
            v = prev[k] + prev[k-1]
            if n % 2 and k <= (n - 1) // 2:
                v += older[k-1]
            row.append(v)
        row.append(1)
        values.append(sum(row))
        older, prev = prev, row
    return values


def check(values):
    even = values[::2]
    # (1-9t+20t²) E(t)² = 1-t.
    square = [sum(even[k]*even[n-k] for k in range(n+1)) for n in range(len(even))]
    for n, val in enumerate(square):
        if n >= 1: val -= 9*square[n-1]
        if n >= 2: val += 20*square[n-2]
        assert val == (1 if n == 0 else -1 if n == 1 else 0), ("radical", n)
    for n in range(2, len(values), 2):
        assert values[n] == 2*values[n-1], ("odd", n)
    for n in range(6, len(values)):
        coefficients = [n+1, -2, 6-10*n, 12, 29*n-71, -10, 100-20*n]
        assert sum(c*values[n-i] for i,c in enumerate(coefficients)) == 0, ("recurrence", n)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=1000)
    parser.add_argument("--b-file", type=Path)
    args = parser.parse_args()
    if args.through < 6:
        parser.error("--through must be at least 6")
    values = row_sums(args.through)
    check(values)
    if args.b_file:
        tabulated = dict(tuple(map(int,line.split())) for line in args.b_file.read_text().splitlines()
                         if line.strip() and not line.lstrip().startswith("#"))
        for i,v in enumerate(values):
            assert tabulated[i] == v, ("OEIS b-file", i)
        print("Matched all",len(values),"OEIS b-file terms.")
    print("Exact checks passed through n =", args.through)
