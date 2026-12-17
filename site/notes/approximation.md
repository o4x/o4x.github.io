---
id: approximation
number: 2
title: 3SUM hardness of approximating signed convex enclosure
project: signed-convex-enclosure
type: research-note
status: graduate-research
revised: '2026-12-17'
topics:
- computational-geometry
- fine-grained-complexity
- approximation
techniques:
- reductions
- gap-constructions
kind: Corollary
formula: \rho > 2/3
summary: On an instance with optimum 3, a feasible solution guaranteeing strictly more than two thirds of the
  optimum must score more than 2. That is impossible on a no-instance. So such an approximation would also
  decide 3SUM. This reduction alone gives no quadratic time lower bound.
statement: A feasible ratio ρ > 2/3 suffices to decide the same instances.
featured: The approximation threshold.
highlight: Even a feasible solution guaranteed to score strictly more than two thirds of a positive optimum
  distinguishes these two cases.
questions:
  - id: strict-ratio
    title: Does a two-thirds guarantee still decide 3SUM by score?
    kind: counterexample
    step: strict
    technique: gap-constructions
    assumption: The solver returns a feasible score at least $\rho$ times the optimum. The decision rule accepts scores above 2.
    example: >-
      Compare $(-1,0,1)$ with $(0,1,2)$. The optima are 3 and 2 respectively.
      On either input a thin polygon around the first two rewards scores 2.
      At $\rho=2/3$ this is a legal answer even on the first input.
    conclusion: >-
      Any strictly larger ratio separates these scores. The example rules out this
      score test at equality; it says nothing about whether an efficient two-thirds
      approximation exists for arbitrary polygons.
proof:
  group: Reductions
  name: Approximation
  scope: Require a feasible solution with a multiplicative guarantee on the constructed instances. An estimate
    without a feasible score need not satisfy the same upper bound.
  steps:
  - - target: 3sum#statement
      label: 3SUM score gap
      explanation: The reduction gives optimum 3 on yes-instances and 2 otherwise.
    - target: strict
      label: Ratio strictly above ⅔
      explanation: On a yes-instance the guarantee forces a score strictly above 2. At equality the two cases
        can overlap.
  - - target: proof
      label: Decide by the score
      explanation: Accept exactly when the returned score exceeds 2. Feasibility excludes that score on every
        no-instance.
---

A score of 2 is optimal on one kind of input and exactly two thirds of optimal on the other. Any strictly better guarantee separates the two.

## Problem

In signed convex enclosure, a convex polygon scores the sum of the weights of all sites inside or on its boundary. Write $\mathrm{OPT}$ for the maximum score. A ratio $\rho$ means that the algorithm returns a feasible polygon whose score *s* satisfies $s\ge\rho\,\mathrm{OPT}$ whenever the optimum is positive.

## Theorem

For any fixed $2/3<\rho\le1$, such an algorithm on sites of weight ±1 decides whether a set of $n\ge3$ distinct integers contains three distinct members summing to zero. One call on $3n$ sites suffices.

## Proof {#proof}

For each input *x*, give $(x,x^3)$ weight +1 and each of $(x,x^3\pm\tfrac14)$ weight −1. By the [gap theorem [1]](3sum.html), the optimum is 3 with a zero-sum triple and 2 without one. Run the algorithm and accept exactly when its score exceeds 2.

**With a triple,** the guarantee gives $s\ge3\rho>2$. Since the score is integral and at most 3, it must be 3.

**Without a triple,** feasibility gives $s\le\mathrm{OPT}=2$. Thus the test decides 3SUM in both cases.

## Why the inequality is strict {#strict}

At $\rho=2/3$, a score of 2 satisfies the guarantee in both cases. It is always attainable: take the thin parallelogram from [1] between the two smallest labels. No other input lies between them. So the score alone need not reveal the answer. This does not give a two-thirds approximation for arbitrary sites.

## Running time and limits

If the solver reports its achieved score and takes time $T(N)$ on *N* sites, the decision procedure takes $T(3n)+O(n)$ arithmetic time. If it returns only a polygon with *h* vertices in cyclic order, allow another $O(h+n\log(h+1))$ operations: remove redundant collinear vertices, then binary-search the fan of triangles from one vertex for each site, including boundary points.

The reduction gives no quadratic time lower bound. It transfers an enclosure algorithm to 3SUM; a faster 3SUM algorithm [2] does not by itself solve enclosure on arbitrary sites.

## References

[1] [From 3SUM to a convex polygon](3sum.html), Note 01. [Explore the construction](../explore.html).

[2] J. Alman and V. Vassilevska Williams, [@triangles] (2026).

## Attribution

AI drafted this account from graduate research notes and checked the threshold against the possible nonnegative integer scores for both optima. This internal check does not establish independent review or novelty.
