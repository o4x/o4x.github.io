---
id: weights
number: 5
title: Weight query complexity of signed convex enclosure
project: signed-convex-enclosure
type: research-note
status: unreviewed
revised: '2026-12-17'
topics:
- computational-geometry
- query-complexity
- algorithms
techniques:
- dynamic-programming
- sign-inference
kind: Claim
formula: O(n\log^4 n)\ \text{expected queries}
summary: After O(n² log n) geometric comparisons, the algorithm can recover an optimal hull by asking for the
  signs of linear combinations of the weights. This counts queries, not the time spent deciding what to ask.
statement: O(n log⁴ n) expected linear sign queries after O(n² log n) geometric comparisons.
related:
- geometry
questions:
  - id: query-cost
    title: How much work goes into choosing the next weight query?
    kind: research
    step: batch
    technique: sign-inference
    assumption: The query count charges for signs obtained from the unknown weights. Forming a list of candidates costs no queries.
    example: >-
      On $y=x^2$, every increasing triple $a<b<c$ has successive slopes
      $a+b<b+c$. Each triple therefore supplies a legal join at the split
      separating its slopes. Explicit enumeration visits at least $\binom{n}{3}$ joins.
    conclusion: >-
      Can a batch be sampled and its winners certified without listing all those joins?
      The cubic count applies to explicit enumeration, not to every possible implementation.
    related: [score-scale]
  - id: score-scale
    title: Can weight signs recover the numerical optimum?
    kind: resolved
    step: statement
    technique: sign-inference
    assumption: Only the signs of homogeneous linear combinations of the weights are available.
    example: >-
      One site of weight 1 and the same site of weight 2 give identical signs
      for every query. Even an adaptive strategy sees the same answers if its random
      choices are fixed. The optimum values are 1 and 2.
    conclusion: >-
      No. Multiplication by any positive scalar preserves all signs and all optimal
      hulls, but rescales a positive score. The draft asks for a witness, which
      avoids this obstruction.
    related: [strict-ratio]
proof:
  edges:
  - masks:batch
  - batch:statement
  - sample:statement
  group: Queries
  name: Weight queries
  scope: Locations are known. After O(n² log n) geometric comparisons, ask for signs of linear forms in hidden
    weights. The cost excludes computing which form to ask. The output is a hull, not its numerical score.
  steps:
  - - target: masks
      label: Binary masks
      explanation: Express a hull as a left endpoint plus a lower mask minus an upper mask. Scores become linear
        in the weights.
  - - target: batch
      label: Batch comparisons
      explanation: Collect the contests at each level of the slope tree into one batch of linear forms.
    - target: sample
      label: Sample inference
      explanation: Use a sorted sample to certify many signs without querying every difference individually.
  - - target: statement
      label: O(n log⁴ n) expected queries
      explanation: Combine the cost per batch across levels and keep the winning chains to recover a witness.
---

Each of *n* labelled points in the plane has a real weight, possibly negative. Find a convex polygon maximizing the weight inside it or on its boundary. The locations are known. The only way to learn about the weights is to ask whether a specified linear combination is negative, zero or positive. {#statement}

**Draft theorem.** After $O(n^2\log n)$ geometric comparisons, a Las Vegas algorithm recovers an optimal hull using $O(n\log^4 n)$ expected weight queries. Every coefficient belongs to $\{-2,-1,0,1,2\}$. The output is a witness; signs alone cannot give its numerical score.

**Idea.** Two partial hulls with different starting points can depend on almost the same weights. Instead of settling each contest separately, collect all comparisons at one level of a balanced tree. Sorting a small sample of these differences can certify signs throughout the batch.

## Proof: turn hulls into binary vectors {#masks}

Replace any feasible polygon by the hull of the sites it collects. This loses no sites and gains none, by convexity. A segment or singleton can be thickened slightly without reaching any other site, and a polygon far away collects nothing. Thus it suffices to search hulls of subsets, including the empty set. Keep coincident labels together at one site, repeating its bit in every vector for all its labels.

Make horizontal coordinates distinct by the shear $(x,y)\mapsto(x+\tau y,y)$ for sufficiently small positive *τ*. It preserves convexity and incidence. No numerical choice is needed: use lexicographic horizontal order, and compare slopes of rightward edges by cross multiplication. The terms involving *τ* cancel.

For a rightward edge *ab*, consider only sites *q* with $x_a<x_q\le x_b$. Its lower mask marks those on or above the line through *ab*; its upper mask marks those *strictly* above it. Sorting all rightward edges by slope takes $O(n^2\log n)$ comparisons. The horizontal ranks and the slope ranks of *aq* and *ab*, retaining ties, decide every bit.

From a left endpoint *s* to a right endpoint *t*, take a lower chain of strictly increasing slopes and an upper chain of strictly decreasing slopes. Each chain sums its edge masks to a binary vector because the half-open ranges are disjoint. Call the sums *L* and *U*. The lower graph is convex and lies below or on the chord; the upper graph is concave and lies above or on it. The region between them is convex. Its incidence vector is

$$
\mathbf 1_s+L-U.
$$

Indeed, to the right of *s* through *t* this counts exactly the sites above or on the lower graph but not strictly above the upper graph. The first term restores all labels at *s*. Even two copies of the same straight edge give the correct closed segment. Conversely every nonsingleton hull has these chains after redundant collinear vertices are removed.

## One batch per level {#batch}

Build a balanced binary tree on the distinct slopes in increasing order for the lower chain and another in decreasing order for the upper chain. In a node, keep the best nonempty chain for each endpoint pair using slopes in that node. Maximize $L\cdot w$ below and $-U\cdot w$ above, where *w* is the weight vector. Retain the winning edges as well as the mask.

A leaf allows only direct edges. At an internal node either copy a child chain or join a first-child chain from *s* to *a* to a second-child chain from *a* to *t*. This exhausts the possibilities: a monotone slope sequence crosses the split at most once. Every such join is legal, and scores add. Hence replacing each piece by its child winner cannot hurt. Induction proves the recurrence.

At a given level, a pair belongs to at most one node per tree: the slope of its chord is the average of the edge slopes weighted by positive horizontal lengths, hence lies in the node's interval. Pad the trees with empty leaves if needed. There are $O(n^2)$ entries per level, each with at most *n* joins and two copies. Once the children are settled, list all pairwise score differences within each entry. This gives at most $O(n^4)$ forms in a single batch, all with coefficients in $\{-1,0,1\}$ because masks are binary and the overall sign is common within a contest. Their signs select the winners, with ties broken by fixed index.

At the roots the two chains optimize independently for fixed endpoints. Compare the resulting closed hulls, all singletons and the empty set in one final batch. The incidence identity gives the same coefficient bound. There are only $O(\log n)$ successive batches.

## How a sample certifies unseen signs {#sample}

Here is the bounded-integer inference argument from the reference below. Identify a form with its coefficient vector and discard duplicates. A sign is *inferred* if every weight vector consistent with the observed signs and comparisons gives that sign.

**Lemma.** For $d=\lceil Cn\log(2n)\rceil$ with a sufficiently large absolute constant, every set of *d* forms contains one whose sign follows from the signs and weak ordering of the others.

At least a third have the same sign. If these are zeros, more than *n* vectors vanish on *w*; by linear dependence one is a linear combination of the others. Otherwise negate the common class if necessary and arrange its *r* members in nondecreasing evaluation order, all positive. Set $g_i=h_{i+1}-h_i$. Each coordinate of a subset sum of these gaps is an integer between −2*r* and 2*r*. For large enough *C*,

$$
2^{r-1}>(4r+1)^n,
$$

since $r\ge d/3$ and $\log(4d+1)=O(\log(2n)+\log C)$. Two different subsets therefore have equal vector sums. Isolate the last gap where they differ:

$$
g_j=\sum_{i<j}\epsilon_i g_i,\qquad \epsilon_i\in\{-1,0,1\}.
$$

Telescoping now gives

$$
h_{j+1}=h_1+\sum_{i<j}(1+\epsilon_i)g_i.
$$

Only earlier forms occur on the right. Their ordering makes each gap nonnegative, even with ties, and the first form is strictly positive. This proves the lemma.

**Sampling.** In any set of 2*d* forms at least *d* are individually inferred by the others. Remove one inferable form at a time until *d* remain, applying the lemma to any *d* remaining forms at each step. Restoring information preserves each inference.

While at least 2*d* forms remain, take a uniform sample of size $2d-1$ without replacement. Query its signs and comparison-sort it, recording ties (compare neighbors afterward if necessary). Comparing two forms uses coefficients of magnitude at most two. Remove the sample and every sign it infers. To see the progress, choose one uniform nonsampled form. Equivalently, choose a uniform set of 2*d* and hold out a random member. Its probability of inference is at least half. Thus the expected number left is at most half the previous count.

Finish fewer than 2*d* forms directly. Starting with *M* forms, the probability of still having work after *k* rounds is at most $\min(1,M2^{-k})$ by the expected remaining count. Summing gives $O(\log n)$ expected rounds for polynomial *M*. Each costs $O(d\log d)$ queries. This holds conditionally on every earlier batch, so the total is $O(n\log^4 n)$ in expectation. Randomness affects cost only: every discarded sign is certified.

## What the query count leaves out

To implement inference, try each possible sign against the sample constraints by linear feasibility in a hypothetical weight vector. Homogeneity lets us scale finitely many strict positive inequalities to margin at least one, reversing negative ones first. A unique feasible sign is forced. This uses no further access to the actual weights, but may require quartically many tests in a batch.

Even listing joins can cost cubic time. On a parabola $y=x^2$, every increasing triple has increasing successive slopes. At the lowest common ancestor of those slopes the two endpoint pairs have entries, so the algorithm lists a join for that triple.

## Checks and attribution

AI assisted with proof development, checking and exposition. This draft awaits independent review. An internal run on 250 signed instances matched exhaustive search over 6,784 subset hulls, covering 19,663 joins and 208,561 forms across batches. It evaluated the batches directly. A separate check verified 100 gap identities; neither check ran the full sampling and inference algorithm.

**Primary reference.** [@inference] (JACM, 2019). The inference lemma and sampling method above specialize its argument to differences of enclosure masks.
