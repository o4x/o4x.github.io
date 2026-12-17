---
id: 3sum
number: 1
title: A 3SUM reduction for signed convex enclosure
project: signed-convex-enclosure
type: research-note
status: graduate-research
revised: '2026-12-17'
topics:
- computational-geometry
- fine-grained-complexity
- 3sum
techniques:
- reductions
- collinearity
kind: Theorem
formula: \mathrm{OPT}\in\{2,3\}
summary: For each of at least three distinct integers *x*, place a reward of +1 at (x, x³) and a penalty of
  −1 a quarter unit above and below it. Three rewards are collinear exactly when their labels sum to zero.
  The optimum is 3 if a zero-sum triple exists and 2 otherwise.
statement: Linear arithmetic overhead for distinct inputs. The reduction alone gives no quadratic time bound.
featured: A 3SUM reduction.
highlight: Put integers on a cubic curve. A zero-sum triple becomes three points on a line, raising the optimum
  from 2 to 3.
experiment: explore.html
questions:
  - id: guard-clearance
    title: Can the same guards work for arbitrary real labels?
    kind: counterexample
    step: gap
    technique: collinearity
    assumption: A nonzero integer gap has magnitude at least one. The construction puts guards a quarter unit away.
    example: >-
      Take the labels $0,t,2t$ with $t=1/4$. They sum to $3/4$, yet their reward triangle
      scores 3. At the middle label the chord has height $4t^3$ and the reward has height
      $t^3$. The gap is only $3/64$. Neither middle guard lies in the triangle, and at
      the extreme labels the triangle contains just the rewards.
    conclusion: >-
      Collinearity still detects a zero sum. It is the fixed clearance that fails.
      For rational labels, multiplying by a common positive denominator restores integer
      gaps, but the cost in bits needs a separate analysis.
    related: [strict-ratio, five-labels]
proof:
  group: Reductions
  name: Integer 3SUM
  scope: Start with at least three distinct integers. Count arithmetic operations to build the instance, separately
    from the cost of solving it. The reduction alone gives no quadratic time bound.
  steps:
  - - target: gap
      label: Cubic gap
      explanation: The height above the chord factors as (x − a)(x − c)(a + x + c). For distinct integer labels
        its magnitude is zero or at least one.
  - - target: upper
      label: Upper bound
      explanation: Convexity forces a different guard for each intermediate reward off the chord. At most one
        intermediate reward can lie on it.
    - target: witness
      label: Matching witness
      explanation: A strip of vertical half-width ⅛ along the chord collects the chosen pair or triple without
        a guard.
  - - target: statement
      label: OPT ∈ {2, 3}
      explanation: The bounds agree. The optimum is 3 exactly when a zero-sum triple exists. Each label produces
        just three weighted points.
---

Can a polygon collect three rewards without paying a penalty? On the construction below, the answer depends on whether three input integers sum to zero.

## Problem

Given a set of $n\ge 3$ distinct integers, 3SUM asks whether three distinct members sum to zero. In signed convex enclosure, we choose a convex polygon with arbitrary vertices to maximize the sum of the weights of all sites inside or on its boundary.

## Theorem {#statement}

In linear arithmetic time we can construct $3n$ sites with weights $\pm1$ whose maximum score is **3 if a zero-sum triple exists and 2 otherwise.**

## Construction and intuition

For each integer *x*, put a reward of +1 at $P_x=(x,x^3)$ and a guard of −1 at each of $(x,x^3\pm\tfrac14)$.

The cubic turns a zero sum into collinearity [1]. The guards make that alignment matter: once a polygon takes two rewards, it contains their chord. Taking a reward between them but off the chord forces the polygon to take a guard too.

[Explore the construction](../explore.html)

## Proof {#gap}

**Measure the vertical gap.** For $a<c$, the line through the two rewards has height $\ell(x)=a^3+(x-a)(a^2+ac+c^2)$ by the difference of cubes. Subtracting and factoring gives

$$
x^3-\ell(x)=(x-a)(x-c)(a+x+c).
$$

For any other input *x*, the gap vanishes exactly when $a+x+c=0$. Otherwise its absolute value is at least one, since all factors are nonzero integers.

**Bound every polygon.** A polygon taking at most two rewards scores at most two. If it takes $k\ge3$, let $P_a,P_c$ be the leftmost and rightmost. For each other collected reward, the point $(x,\ell(x))$ lies on their chord. Convexity puts the entire vertical segment from the reward to this point in the polygon. {#upper}

Unless $x=-a-c$, that segment is at least one unit long and contains the guard a quarter unit toward the chord. Different rewards force different guards because their horizontal coordinates differ. At most one of the $k-2$ intermediate rewards escapes, so the score is at most $k-(k-3)=3$. Without a zero-sum triple none escapes, giving at most $k-(k-2)=2$.

**Attain both bounds.** Choose the extreme labels of a zero-sum triple as *a* and *c* if one exists; otherwise choose any pair in increasing order. Take the parallelogram {#witness}

$$
a\le x\le c,\qquad |y-\ell(x)|\le\tfrac18.
$$

It collects exactly the rewards on the chord: three in the first case, two in the second. Their guards are a quarter unit away vertically, and guards of off-line rewards are at least three quarters away. Thus no guard is collected. Each input takes a constant number of arithmetic operations to encode, completing the proof.

## Scope

The fixed guard spacing relies on integer inputs. For labels of magnitude at most *U*, scaling both coordinates by four gives integers of $O(\log(U+2))$ bits. Linear arithmetic time counts operations, not bit operations.

[Note 02 · What the gap says about approximation →](approximation.html)

## Reference

[1] [@3sum-background] Background on geometric reductions from 3SUM.

## Attribution

AI drafted this account from graduate research notes and checked the gap identity and guard clearance on small integer examples. These internal checks do not establish independent review or novelty.
