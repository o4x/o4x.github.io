"""Check split budgets and the two visibility tests against original coordinates."""
from fractions import Fraction
from itertools import combinations
from random import Random


def cross(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])


def direct(s, a, b, blockers, closed):
    count = 0
    for p in blockers - {s, a, b}:
        nearest = min(cross(s, a, p), cross(a, b, p), cross(b, s, p))
        count += nearest > 0 or (closed and nearest == 0)
    return count


def check(weights, blockers, budget, closed):
    sites = set(weights) | blockers
    shear = max(y for x,y in sites) - min(y for x,y in sites) + 1
    x = {p: shear*p[0]+p[1] for p in sites}
    expected, found = set(), set()
    for s in weights:
        u = {p: Fraction(p[1]-s[1], x[p]-x[s]) for p in sites if x[p]>x[s]}
        v = {p: Fraction(1, x[p]-x[s]) for p in u}
        rays = sorted(set(u.values()))
        candidates = sorted((p for p in u if p in weights), key=u.get)
        for a,b in combinations(candidates, 2):
            if u[a]<u[b] and direct(s,a,b,blockers,closed)<=budget:
                expected.add((s,a,b))

        def threshold(p, side, left, k):
            relevant = [r for r in u if r in blockers and u[r] in side]
            if closed:
                k -= sum(u[r]==u[p] and v[r]>v[p] for r in relevant)
            if k<0:
                return None
            slopes = sorted(((v[r]-v[p])/(u[r]-u[p]) for r in relevant
                             if (u[r]>u[p] if left else u[r]<u[p])), reverse=left)
            if k<len(slopes):
                return slopes[k]
            return -bound if left else bound

        if len(rays)<2:
            continue
        bound = 1+(max(v.values())-min(v.values()))/min(b-a for a,b in zip(rays,rays[1:]))
        stack = [rays]
        while stack:
            group = stack.pop()
            if len(group)<2:
                continue
            L,R = group[:len(group)//2],group[len(group)//2:]
            stack.extend((L,R))
            for i in range(budget+1):
                left = [(p,threshold(p,L,True,i)) for p in candidates if u[p] in L]
                right = [(p,threshold(p,R,False,budget-i)) for p in candidates if u[p] in R]
                for a,l in left:
                    for b,r in right:
                        if l is None or r is None or l>r or (closed and l==r):
                            continue
                        def diff(t):
                            return v[a]-v[b]+t*(u[b]-u[a])
                        for t in (l,(l+r)/2,r):
                            d = diff(l) if diff(t)>=0 else -diff(r)
                            ok = d<0 if closed else d<=0
                            if closed and (t==l or t==r):
                                continue
                            assert ok == (direct(s,a,b,blockers,closed)<=budget and
                                          (diff(l)<0 if closed else diff(l)<=0) and
                                          (diff(r)>0 if closed else diff(r)>=0))
                            if ok:
                                found.add((s,a,b))
    assert found==expected
    def best(triples):
        return max((sum(weights[p] for p in tri) for tri in triples), default=None)
    assert best(found)==best(expected)
    return len(found)


if __name__ == '__main__':
    rng = Random(107)
    grid = [(x,y) for x in range(5) for y in range(5)]
    cases = total = 0
    for i in range(120):
        P = rng.sample(grid,10) if i else [(x,0) for x in range(10)]
        weights = {p:rng.randrange(-20,0 if i%7==0 else 21) for p in P[:8]}
        blockers = [set(weights),set(P[5:]),set(P[8:]),set()][i%4]
        for k in (0,1,2,5):
            for closed in (False,True):
                total += check(weights,blockers,k,closed)
                cases += 1
    print(f"{cases} budgeted instances; {total} feasible triangle occurrences")
