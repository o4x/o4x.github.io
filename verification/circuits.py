"""Exact integer checks for a triangle face of signed enclosure."""
from itertools import combinations, product


def rotate(p, r):
    return p[-r:] + p[:-r]


def turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])


def inside(poly, q):
    return all(turn(poly[i-1], poly[i], q) >= 0 for i in range(3))


def check(n):
    m = 48*n*n
    center = (8*m//3,)*3
    labels = range(n)
    colors = range(3)
    sites = [[rotate((8*m, 8*i, -8*i), c) for i in labels] for c in colors]
    scale = 8*m
    def toward_center(i):
        mid = (scale, 8*i+4, -8*i-4)
        return tuple((scale-1)*v + u for v, u in zip(mid, center))

    guards = [[rotate(toward_center(i), c) for i in range(n-1)] for c in colors]
    probes = [(c, r, rotate((4*m-2*r-1, 4*m-2*r-1, 4*r+2), c))
              for c in colors for r in range(1-n, n-1)]
    for i, j in product(labels, repeat=2):
        for _, _, p in probes:
            u, v, z = p
            assert turn(sites[0][i], sites[1][j], p) == scale*z + 64*i*j + 8*i*u - 8*j*v

    def scaled(p):
        return tuple(scale*v for v in p)

    for c in colors:
        for i, j in combinations(labels, 2):
            tri = [scaled(p) for p in (sites[c][i], sites[c][j], center)]
            for guard in guards[c][i:j]:
                assert all(turn(tri[k-1], tri[k], guard) > 0 for k in colors)
    rows = []
    for choices in product(labels, repeat=3):
        poly = [sites[c][choices[c]] for c in colors]
        large = [scaled(p) for p in poly]
        assert all(turn(poly[i-1], poly[i], center) > 0 for i in colors)
        for c in colors:
            assert not any(inside(large, p) for p in guards[c])
            assert [i for i in labels if inside(poly, sites[c][i])] == [choices[c]]
        count = 0
        suffixes = [0]*3
        for c, r, p in probes:
            expected = r >= choices[(c+1) % 3]-choices[c]
            assert inside(poly, p) == expected
            assert all(turn(poly[i-1], poly[i], p) != 0 for i in colors)
            count += expected
            suffixes[c] = 2*suffixes[c] + int(inside(poly, p))
        assert count == 3*(n-1)
        rows.append((*choices, *suffixes))
    masks = {(i, j): (1 << (n-1+i-j))-1 for i, j in product(labels, repeat=2)}
    rectangles = 0
    for (a, b), (c, d) in product(combinations(labels, 2), repeat=2):
        x, y, z, t = masks[a, c], masks[b, d], masks[a, d], masks[b, c]
        assert (x & y, x | y) != (z & t, z | t)
        rectangles += 1
    fibers = [{} for _ in range(6)]
    for i, row in enumerate(rows):
        for column, value in zip(fibers, row):
            column[value] = column.get(value, 0) | (1 << i)
    codes = [tuple(column[value] for column, value in zip(fibers, row)) for row in rows]
    pairs = 0
    for a, b in combinations(codes, 2):
        allowed = a[0] | b[0]
        for t in range(1, 6):
            allowed &= a[t] | b[t]
        assert allowed.bit_count() == 2
        pairs += 1
    return n**3, rectangles, pairs


if __name__ == "__main__":
    print("triangles, rectangles, edges:", *map(sum, zip(*(check(n) for n in range(2, 14)))))
