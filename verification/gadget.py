"""Exhaust all sets of 3–9 distinct labels in [-4, 4], scaling heights by four."""
from itertools import combinations


def turn(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])


def chain(points):
    result = []
    for p in points:
        while len(result) >= 2 and turn(result[-2], result[-1], p) <= 0:
            result.pop()
        result.append(p)
    return result


def score(labels, chosen):
    points = [(x, 4*x**3) for x in chosen]
    hull = chain(points)[:-1] + chain(reversed(points))[:-1]

    def inside(p):
        return chosen[0] <= p[0] <= chosen[-1] and all(
            turn(hull[i-1], v, p) >= 0 for i, v in enumerate(hull))

    return sum(weight for x in labels for dy, weight in [(0, 1), (-1, -1), (1, -1)]
               if inside((x, 4*x**3 + dy)))


yes = no = 0
for size in range(3, 10):
    for labels in combinations(range(-4, 5), size):
        triple = any(sum(t) == 0 for t in combinations(labels, 3))
        best = max(score(labels, chosen) for k in range(2, size+1)
                   for chosen in combinations(labels, k))
        if best != 2 + triple:
            raise AssertionError((labels, best, triple))
        yes += triple
        no += not triple
print(f"{yes + no} label sets: {yes} yes, {no} no")
