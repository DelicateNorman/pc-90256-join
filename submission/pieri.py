"""Independent small cases: Pieri recursion, direct prefix tests and nested loops."""

from functools import cache
from itertools import accumulate
from pathlib import Path


@cache
def parts(n):
    if not n:
        return [()]
    return [
        p + (k,) for k in range(1, n + 1) for p in parts(n - k) if not p or p[-1] >= k
    ]


@cache
def ge(a, b):
    return all(x >= y for x, y in zip(accumulate(a + (0,) * len(b)), accumulate(b)))


@cache
def theta(t):
    return sum(x * y for i, x in enumerate(t) for y in t[:i]) + sum(
        i * x for i, x in enumerate(t)
    )


@cache
def horizontal(v, r):
    return [
        s
        for s in parts(sum(v) + r)
        if len(s) <= len(v) + 1
        and len(s) >= len(v)
        and all(s[i] >= x >= (s + (0,))[i + 1] for i, x in enumerate(v))
    ]


@cache
def multiply(u, v):
    if not v:
        return {u: 1}
    r, w = v[0], v[1:]
    counts = {}
    for x, n in multiply(u, w).items():
        for t in horizontal(x, r):
            counts[t] = counts.get(t, 0) + n
    assert v in horizontal(w, r)
    for z in horizontal(w, r):
        if z == v:
            continue
        assert ge(z, v)
        for t, n in multiply(u, z).items():
            counts[t] -= n
    assert min(counts.values()) >= 0
    return {t: n for t, n in counts.items() if n}


def rows(a, b):
    table = {t: [] for t in parts(a + b)}
    for u in parts(a):
        for v in parts(b):
            for t in multiply(u, v):
                table[t].append((u, v, theta(t) - theta(u) - theta(v)))
    counts = ties = gaps = 0
    for t, X in table.items():
        assert X
        for u, v, c in X:
            worst = max(
                min(p for i, j, p in Y if ge(i, u) and ge(j, v))
                for s, Y in table.items()
                if ge(s, t)
            )
            assert 0 <= 2 * worst <= 3 * c
            counts += 1
            ties += int(2 * worst == 3 * c and c > 0)
            gaps += int(worst > c)
    return counts, ties, gaps


if __name__ == "__main__":
    total = n = 0
    for line in Path(__file__).with_name("table.txt").read_text().splitlines()[1:]:
        a, b, *results = map(int, line.split())
        if a + b <= 12:
            assert rows(a, b) == tuple(results)
            total += results[0]
            n += 1
    print(n, "size pairs;", total, "constituents: independent checks passed")
