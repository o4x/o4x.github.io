"""Exact finite checks for projective guards and factorial-component examples."""
from fractions import Fraction
from itertools import combinations, permutations, product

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


def det(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])


def check_forced_guards(mains, guards):
    for tri in combinations(mains, 3):
        a, b, c = sorted(tri)
        if det(a, b, c):
            g = guards[2*mains.index(b)+int(det(a, b, c) > 0)]
            assert all(det(u, v, g)*det(a, b, c) > 0 for u, v in ((a, b), (b, c), (c, a)))


def projected(triple):
    mains, guards = [], []
    for i in range(-3, 4):
        x = i+Fraction(int(i not in triple), 10**15)+Fraction(i*i, 10**45)
        y = x**3
        z = 123456+13*x+5*y
        a, b = (230*x+17*y+27)/z, (11*x+199*y+62)/z
        mains.append((a, b))
        for s in (-1, 1):
            guards.append((a+Fraction(s*(i+10)+1, 10**38), b+Fraction(s, 10**28)))
    points = mains+guards
    assert all(det(*t) for t in combinations(points, 3))
    for i, j, k in combinations(range(7), 3):
        a, b, c = mains[i], mains[j], mains[k]
        forced = any(all(det(u, v, g)*det(a, b, c) > 0 for u, v in ((a, b), (b, c), (c, a)))
                     for g in guards)
        assert forced == ({i-3, j-3, k-3} != set(triple))
    return points


def signs(points):
    def sign(v):
        return (v > 0)-(v < 0)
    for ids in combinations(range(len(points)), 4):
        a, b, c, d = [points[i] for i in ids]
        def q(p):
            return (p[0]-a[0])**2+(p[1]-a[1])**2
        circle = det(a, b, c)*q(d)-det(a, b, d)*q(c)+det(a, c, d)*q(b)
        yield ids, sign(circle), sign(det(a, b, d)-det(a, b, c))


def boxes():
    count = 0
    for order in permutations(range(1, 4)):
        for offsets in product((-1, 0, 1), repeat=3):
            mains = [(0, 0)]
            mains.extend((x, x*(10000*j+e)) for x, j, e in zip((101, 137, 193), order, offsets))
            mains.extend((x+s, (x+s)*(10000*j+s))
                         for j, x in enumerate((287, 353, 411), 1) for s in (-1, 1))
            guards = [(x, y+Fraction(s, 10**8)) for x, y in mains for s in (-1, 1)]
            if not any(offsets):
                assert all(det(*t) for t in combinations(mains, 3))
                check_forced_guards(mains, guards)
            else:
                i = next(i for i, e in enumerate(offsets) if e)
                a = mains[i+1]
                assert sum(det(mains[0], a, p) == 0 for p in mains) >= 3
                assert all(det(mains[0], a, g) for g in guards)
            count += 1
    return count


if __name__ == '__main__':
    base = list(signs(projected(())))
    tests = 0
    for triple in combinations(range(-3, 4), 3):
        if sum(triple):
            continue
        for x, y in zip(base, signs(projected(triple)), strict=True):
            if x != y:
                assert set(triple) <= {i-3 if i < 7 else (i-7)//2-3 for i in x[0]}
            tests += 1
    def size(xs):
        return len(hull([(x, 1000*x*x+i) for i, x in enumerate(xs)]+[(0, 100000), (7, 100000)]))
    collisions = 0
    for order in permutations(range(1, 7)):
        assert size(order) == 8
        for i, j in combinations(range(6), 2):
            xs = list(order)
            xs[i] = xs[j]
            assert size(xs) < 8
            collisions += 1
    print(tests, 'four-label comparisons;', boxes(), 'box samples;', collisions, 'collisions')
