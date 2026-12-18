"""Check the strip and width estimates independently of representation computations."""

from itertools import accumulate
from functools import cache


@cache
def parts(n):
    if not n:
        return [()]
    return [
        (i,) + x for i in range(1, n + 1) for x in parts(n - i) if not x or i >= x[0]
    ]


def strips():
    total = 0
    for a in range(1, 14):
        for u in parts(a):
            for U in parts(a):
                if not all(x >= y for x, y in zip(accumulate(U), accumulate(u))):
                    continue
                scores = []
                for x in range(2 * a):
                    p = max(v for v in u + (0,) if v <= x)
                    scores.append(2 * p + sum(t > x for t in U) - x)
                for m, s in enumerate(accumulate(sorted(scores, reverse=True)[:a]), 1):
                    assert s <= m * a - m * (m - 1) // 2
                    total += 1
    return total


def small():
    counts = 0
    for b in range(1, 65):
        a = 3 * b + 3
        for R in range(b + 1):
            for W in (a, a - 3 * b / 2):
                assert R * (W - 3) + (b - R) * (a - W) >= 3 * R * (b - (R + 1) / 2)
        for i in range(b + 1):
            for j in range(b - i + 1):
                for h in range(b - i - j + 1):
                    B = i + j + h
                    m, k, l = sorted([i, j, h], reverse=True)
                    credit = sum(
                        (p - 1) * q
                        for p, q in [(m, b), (k, b - m), (l, b - m - k)]
                        if p > 0
                    )
                    # Six times the two available narrow-case budgets.
                    base = (
                        6 * (b + 5) * i
                        + 6 * (b + 1) * h  # e is an integer and e >= b + 1/3
                        + 9 * b * (b - B)
                        + 12 * credit
                    )
                    assert base + min(6 * b * j, 3 * B * (b - B)) >= 9 * b * (b - 1)
                    counts += 1
    return counts


if __name__ == "__main__":
    print("Strip checks:", strips())
    print("Narrow and wide endpoint checks; column count cases:", small())
