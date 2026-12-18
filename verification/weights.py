"""Verify signed chain masks, batched sign decisions and inference certificates."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from random import Random

def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2:
        return pts
    lo = []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    up = []
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def in_hull(q, H):
    if len(H) == 1:
        return q == H[0]
    if len(H) == 2:
        a, b = H
        return (cross(a, b, q) == 0
                and min(a[0], b[0]) <= q[0] <= max(a[0], b[0])
                and min(a[1], b[1]) <= q[1] <= max(a[1], b[1]))
    return all(cross(H[i], H[(i + 1) % len(H)], q) >= 0 for i in range(len(H)))


def brute(w, stats):
    pos = [p for p in w if w[p] > 0]
    best = 0
    for k in range(1, len(pos)+1):
        for sub in combinations(pos, k):
            poly = hull(sub)
            best = max(best, sum(v for p, v in w.items() if in_hull(p, poly)))
            stats['hulls'] += 1
    return best


def diff(a, b):
    return tuple(x-y for x, y in zip(a, b))


def dot(a, w):
    return sum(x*y for x, y in zip(a, w))


def infer(rows, w, stats):
    rows = sorted(set(rows), key=lambda h: dot(h, w))
    gaps = [diff(b, a) for a, b in zip(rows, rows[1:])]
    seen = {(0,)*len(w): 0}
    for j, g in enumerate(gaps):
        extra = {}
        for key, mask in seen.items():
            new = tuple(a+b for a, b in zip(key, g))
            if new in seen:
                alpha = [1+((seen[new] >> i) & 1)-((mask >> i) & 1) for i in range(j)]
                assert all(0 <= v <= 2 for v in alpha)
                assert rows[j+1] == tuple(rows[0][k]+sum(v*gaps[i][k] for i, v in enumerate(alpha))
                                          for k in range(len(w)))
                assert dot(rows[j+1], w) >= dot(rows[0], w) > 0
                stats['certificates'] += 1
                stats['nonzero gaps'] += dot(g, w) > 0
                return
            extra[new] = mask | 1 << j
        seen.update(extra)


def solve(w, stats):
    p = sorted(w)
    n = len(p)
    weights = tuple(w[a] for a in p)
    slopes = defaultdict(list)
    for i, j in combinations(range(n), 2):
        a, b = p[i], p[j]
        slopes[Fraction(b[1]-a[1], b[0]-a[0])].append((i, j))

    def choose(batches, sign):
        comparisons = {diff(a, b) for row in batches.values() for a, b in combinations(row, 2)}
        assert all(abs(v) <= 1 for h in comparisons for v in h)
        stats['forms'] += len(comparisons)
        signs = {h: sign*dot(h, weights) for h in comparisons}
        out = {}
        for key, row in batches.items():
            best = row[0]
            for b in row[1:]:
                if signs[diff(best, b)] < 0:
                    best = b
            out[key] = best
        return out

    def chains(upper):
        level = [{(a, b): tuple(int(a < k <= b and cross(p[a], p[b], q) >= int(upper))
                               for k, q in enumerate(p)) for a, b in slopes[r]}
                 for r in sorted(slopes, reverse=upper)]
        while len(level) > 1:
            batches = defaultdict(list)
            for i in range(0, len(level), 2):
                left = level[i]
                right = level[i+1] if i+1 < len(level) else {}
                for (a, b), mask in {**left, **right}.items():
                    batches[i//2, a, b].append(mask)
                for (a, b), mask in left.items():
                    for (c, d), other in right.items():
                        if b == c:
                            assert not any(x*y for x, y in zip(mask, other))
                            batches[i//2, a, d].append(tuple(x+y for x, y in zip(mask, other)))
                            stats['joins'] += 1
            level = [{} for _ in range((len(level)+1)//2)]
            for (i, a, b), mask in choose(batches, -1 if upper else 1).items():
                level[i][a, b] = mask
        return level[0]

    lo, hi = chains(False), chains(True)
    options = [(0,)*n]+[tuple(int(i == k) for k in range(n)) for i in range(n)]
    for (a, b), mask in lo.items():
        result = tuple(int(k == a)+v for k, v in enumerate(diff(mask, hi[a, b])))
        assert set(result) <= {0, 1}
        options.append(result)
    return dot(choose({0: options}, 1)[0], weights)


if __name__ == '__main__':
    rng = Random(31)
    stats = Counter()
    for _ in range(250):
        w = {(6*x+y, y): rng.randrange(-4, 5) for x, y in
             rng.sample(list(product(range(5), repeat=2)), 9)}
        assert solve(w, stats) == brute(w, stats)
        stats['instances'] += 1
    for _ in range(100):
        w = tuple(rng.randrange(1, 100000) for _ in range(4))
        infer([v for v in product((-1, 0, 1), repeat=4) if dot(v, w) > 0], w, stats)
    print(stats)
