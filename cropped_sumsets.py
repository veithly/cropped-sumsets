"""Find a minimum-cost clipped sumset from two integer catalogs."""

from itertools import combinations
from operator import index


def minimum_tables(left, right, wanted, start, stop):
    """Return two sorted tuples of minimum total length, or None.

    Inputs are finite iterables of integer-like objects. Duplicate entries
    collapse. The observed window is the half-open interval [start, stop).
    The objective ignores sums outside that window. Lexicographic tie-break
    is by (left tuple, right tuple) in the original orientation.
    """
    lo, hi = index(start), index(stop)
    if lo > hi:
        raise ValueError("reversed window")
    lhs, rhs, marks = (sorted({index(n) for n in xs}) for xs in (left, right, wanted))
    if any(not lo <= n < hi for n in marks):
        raise ValueError("requested point is outside the window")
    if not marks:
        return (), ()
    swap = len(lhs) > len(rhs)
    if swap:
        lhs, rhs = rhs, lhs
    bit = {n: 1 << j for j, n in enumerate(marks)}
    goal = (1 << len(marks)) - 1
    best = None
    for size in range(1, min(len(lhs), len(marks)) + 1):
        if best is not None and size + 1 > best[0]:
            break
        for rows in combinations(lhs, size):
            dp = {0: ()}
            for col in rhs:
                bits = 0
                for row in rows:
                    n = row + col
                    if lo <= n < hi:
                        if n not in bit:
                            break
                        bits |= bit[n]
                else:
                    if not bits:
                        continue
                    for state, columns in list(dp.items()):
                        merged = state | bits
                        if merged == state:
                            continue
                        cand = columns + (col,)
                        old = dp.get(merged)
                        if old is None or (len(cand), cand) < (len(old), old):
                            dp[merged] = cand
            if goal in dp:
                pair = (dp[goal], rows) if swap else (rows, dp[goal])
                value = (size + len(dp[goal]), pair)
                if best is None or value < best:
                    best = value
    return None if best is None else best[1]
