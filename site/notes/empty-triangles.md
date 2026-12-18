---
id: empty-triangles
number: 7
title: Maximum-weight triangles with a blocker budget
project: weighted-triangles
type: research-note
status: unreviewed
revised: '2026-12-18'
topics: [computational-geometry, algorithms]
techniques: [visibility, range-searching]
kind: Draft theorem
formula: \widetilde O(n^2(k+1))
summary: Maximize the sum of three vertex weights while allowing at most k blockers. Empty triangles take near-quadratic time, even with collinear sites.
statement: Near-quadratic time for a fixed blocker budget. Only the vertices contribute to the score.
proof:
  group: Geometry
  name: Weighted triangles
  scope: Planar sites, real vertex weights and a separate set of blockers. Boundary blockers may be counted or ignored.
  steps:
  - - target: coordinates
      label: Fix a corner
      explanation: Map the opposite edge to a chord. Blockers inside the triangle lie above that chord.
  - - target: split
      label: Split the budget
      explanation: Each allocation leaves one slope threshold per endpoint, even when several blockers are collinear.
  - - target: search
      label: Find the best pair
      explanation: Split the thresholds so that only one halfplane test remains in each of two cases.
  - - target: cost
      label: Sum the work
      explanation: Each anchor and budget split costs near-linear time across the recursive partitions.
---

An input in convex position has $\binom n3$ empty triangles. To find the heaviest one, we can avoid listing them. The same search works if we let a few points inside. {#statement}

**Draft theorem.** Let $V$ be candidate vertices with arbitrary real weights, and let $B$ be a set of blockers. The sets may overlap. Write $n=|V\cup B|$. Given an integer $k\ge 0$, find a nondegenerate triangle with vertices in $V$ maximizing their weight sum, subject to at most $k$ blockers in its interior. Alternatively, count blockers on the boundary too, except the three corners. Either version takes

$$
\widetilde O\bigl(n^2(k+1)\bigr)
$$

time with exact real arithmetic and comparisons. The algorithm returns the three vertices or reports infeasibility. Collinear sites are allowed. The tilde hides logarithmic factors.

**Empty triangles.** Set $B=V$ and $k=0$. The bound is near-quadratic under either boundary convention. For example, a point halfway along an edge is harmless under the first convention and disqualifies the triangle under the second.

Only the corners score. The argument also permits a score $c_s+f_s(a)+g_s(b)$ for the ordered corners defined below, with constant-time access to the terms. It does not sum arbitrary weights inside the triangle.

## Turn a triangle into a chord {#coordinates}

Make horizontal coordinates distinct by a shear. For example, replace $x$ by $Fx+y$ with $F$ larger than the vertical span divided by the smallest positive gap between distinct horizontal coordinates. If all sites are collinear, no triangle exists.

Fix the leftmost corner $s$. Ignore all sites at or left of $s$ except $s$ itself. For every remaining point put

$$
u=\frac{y-y_s}{x-x_s},\qquad v=\frac{1}{x-x_s}.
$$

The coordinate $u$ orders rays from $s$ and $v$ increases toward $s$ on each ray. Order the other corners by $u_a<u_b$, excluding equal rays. The segment $ab$ maps to the chord between the transformed endpoints: a line $1=A(y-y_s)+C(x-x_s)$ becomes $v=Au+C$. Thus a point is strictly inside exactly when its $u$ lies strictly between the endpoints and its $v$ is strictly above the chord.

## Split the budget, not the triangles {#split}

Build a balanced binary tree on distinct ray directions, keeping all sites on a ray together. Each pair $a,b$ belongs to the unique split separating its rays into left and right children. No blocker outside this node can matter.

At this split try all $k+1$ allocations: allow at most $i$ blockers in the left child and $k-i$ in the right. A pair with counts $p,q$ is feasible exactly when some $i$ satisfies $p\le i\le k-q$.

Write $z$ for the chord slope. For a left endpoint $a$, consider left blockers strictly to its right in $u$. A blocker contributes exactly when its slope from $a$ exceeds $z$. For a right endpoint $b$, consider right blockers strictly to its left. It contributes exactly when its slope from $b$ is less than $z$. Consequently the entire test is

$$
\ell_a\le z\le r_b,
$$

where $\ell_a$ is the $(i+1)$st largest left slope and $r_b$ the $(k-i+1)$st smallest right slope. Count ties with multiplicity. For a missing threshold use a sentinel below or above all slopes. The vertical span in transformed coordinates divided by the minimum positive $u$ gap, plus one, bounds their absolute values.

**Counting boundary blockers.** On each endpoint ray subtract from that endpoint's allowance the number of blockers strictly nearer to $s$ than the endpoint. Discard an endpoint if the allowance becomes negative. The remaining blockers at intermediate directions now count on equality, so use the adjusted ranks and the strict test $\ell_a<z<r_b$. The corners themselves never count.

## Find the heaviest compatible pair {#search}

Sort the thresholds together. For the weak test put left thresholds first on ties; for the strict test put right thresholds first. Recursively halve this list. At each split compare only left endpoints from the lower half with right endpoints from the upper half. This assigns every compatible threshold pair to exactly one split.

Choose $t$ halfway between the two middle threshold values, allowing equality. Every compared pair satisfies $\ell_a\le t\le r_b$. For the strict test we need $\ell_a<t<r_b$; group equal thresholds into one leaf in that version and split only between distinct values.

Define $F_p(x)=v_p-xu_p$. The difference $F_a-F_b$ increases strictly and vanishes at $z$. This gives two cases:

1. If $F_a(t)\ge F_b(t)$, then $z\le t$. The right threshold already holds. For each $a$, find the heaviest $b$ with $F_b(t)\le F_a(t)$ and $F_b(\ell_a)\ge F_a(\ell_a)$.
2. Otherwise $z>t$. The left threshold already holds. For each $b$, find the heaviest $a$ with $F_a(t)<F_b(t)$ and $F_a(r_b)\ge F_b(r_b)$.

For the strict version change only the final inequality in each case to $>$. In both cases the first comparison selects a prefix in sorted order. The second asks whether a line reaches a specified height.

Store the lines in a balanced tree ordered by their values at $t$. At each node store another tree ordered by decreasing endpoint weight, with the upper envelope of the lines below each secondary node. Decompose a query prefix into logarithmically many nodes. In each secondary tree, the envelope at the query coordinate tells whether any line qualifies. Descend toward the heavier half whenever it qualifies. Comparing the returned endpoints gives the best partner, even if every weight is negative.

## Running time {#cost}

For an angular node with $m$ sites, obtain the first $k+1$ relevant slopes per endpoint in $\widetilde O(m(k+1))$ time. Store blocker hulls in a balanced tree on blockers sorted by $u$. Each endpoint's eligible blockers form a contiguous range entirely to one side. Cover it with logarithmically many tree nodes. A tangent from the endpoint gives the extreme slope in each node by binary search on its convex hull. Keep a witnessing blocker, including for a one-point or collinear hull.

Use a heap to extract the next extreme. Replace its node by the sibling subtrees along the path to the winning leaf. This removes exactly one blocker and takes polylogarithmic time, even when slopes tie. Counts on the endpoint rays come from sorting by $v$ within each ray.

For one budget allocation, the threshold recursion, secondary trees and envelopes take $\widetilde O(m)$ time: at each tree level each line occurs once per parent structure, and a set of lines has an upper envelope constructible in sorting time. Queries also cost polylogarithmic time. Sum over the angular tree, then over at most $n$ choices of $s$. Keeping the best triple gives the claimed bound.

## Relation to earlier work

[Eppstein et al., Theorem 5.2](cite:k-gons) include vertex sums for empty polygons, giving cubic time for triangles. [Dobkin, Edelsbrunner and Overmars, §2](cite:empty-polygons) relate empty triangles to visibility in a star-shaped polygon.

For $B=V$, $k=0$ and no three collinear sites, the near-quadratic result also follows from [Katz, Saban and Sharir, §§2–3](cite:terrain). Join transformed sites in increasing $u$ to form a terrain. A chord gives an empty triangle exactly when it lies on or above the terrain. Query vertices by decreasing weight, removing the query itself from the active targets and reporting and deleting all visible active targets. Keep the terrain fixed and query even previously deleted vertices.

For an optimal pair, its later endpoint is either reported by the earlier one or was already reported by a vertex of at least that weight. Each target is reported at most once. The decremental visibility structure therefore takes near-linear time per anchor. The static proof above explains how to replace emptiness by a budget. No priority claim is made.

## Checks and limitations

The [finite check](../checks.html#check-empty-triangles) compared the feasible triples and best vertex sums with direct orientation tests in 960 cases, including collinearities, negative weights and overlapping vertex and blocker sets. It enumerates pairs to check the split decisions; it does not implement the accelerated range trees. AI assisted with the argument, tests and exposition. Independent review is pending.
