---
id: algorithm
number: 4
title: Signed convex enclosure via max-plus matrix multiplication
project: signed-convex-enclosure
type: research-note
status: unreviewed
revised: '2026-12-19'
topics:
- computational-geometry
- algorithms
- matrix-multiplication
techniques:
- max-plus
- dynamic-programming
kind: Claim
formula: n^{p+o(1)}\ \text{time}
summary: A square max-plus product exponent transfers to signed convex enclosure and largest convex subset,
  including hull recovery. The cited products give exponents 2.99450 for bounded integer weights
  and 2.998 in expectation for real weights.
statement: Time $n^{p+o(1)}$ for signed enclosure and largest convex subset if square max-plus products take that time.
proof:
  edges:
  - chains:split
  - split:count
  - count:products
  - statement:products
  group: Computation
  name: Max-plus products
  scope: Count running time, including recovery of a hull. Use exact geometric comparisons and assume a square
    max-plus product routine with exponent 2 < p < 3. Its operations need not form a max-plus circuit.
  steps:
  - - target: chains
      label: Two chains
      explanation: Split the hull at its extreme sites. Score the two chains separately while counting boundary
        sites correctly.
  - - target: split
      label: Slope split
      explanation: A monotone chain crosses a split in slope order at most once. Group legal joins into blocks.
  - - target: count
      label: Count pairs
      explanation: Bound the total contribution of input and output pairs across blocks.
    - target: statement
      label: Product assumption
      explanation: For side length h, assume square max-plus products take h^(p+o(1)) time. This is a hypothesis,
        not a result of the split.
  - - target: products
      label: Transfer the exponent
      explanation: Pay for blocks using square products. The proposed bound for enclosure is n^(p+o(1)) time.
---

Given *n* planar points with signed weights, find a convex polygon maximizing the weight inside or on its boundary. There is no limit on the number of sides. A negative point on an edge counts, even when it is not a vertex.

The basic operation is to join a chain ending at *a* to one starting there. Maximizing over the join point looks like a max-plus matrix product:

$$
(A\star B)[s,t]=\max_a\{A[s,a]+B[a,t]\}.
$$

The difficulty is that only some joins are legal. We will group them into blocks in which every join works, then pay for each block by counting its input and output pairs.

> **Conditional bound.** Fix $2<p<3$. Suppose square max-plus products of side *h* take $h^{p+o(1)}$ time. Then signed convex enclosure, including recovery of an optimal hull, takes $n^{p+o(1)}$ time. The same holds for finding a largest subset in strictly convex position. {#statement}

Using [Majdoddin, Corollary D](cite:integer-product) gives deterministic time $n^{2.99450+o(1)}$ for polynomially bounded integer weights, including the unit scores used for largest convex subset. For real weights, [Alman and Vassilevska Williams, Theorem 35](cite:triangles) gives Las Vegas expected time $n^{2.998+o(1)}$ with the geometric predicates below. In each case, negate both inputs and the output to exchange min-plus and max-plus.

**Model.** For polynomially bounded integer weights, assume the product bound for entries of magnitude at most $h^c$ for every fixed positive *c*, with logarithmic words. For finite real weights, assume the bound on finite reals and exact unit-cost score addition, subtraction and comparison. Both models require unit-cost exact coordinate order, orientation and slope comparisons. Polynomially bounded integer coordinates need only a constant number of logarithmic words per predicate. Deterministic time transfers directly; a Las Vegas product gives an always-correct algorithm with the stated expected time. Only product values are needed.

## 1. Turn a hull into two independent chains {#chains}

Combine weights at coincident locations, keeping *n* as the original input size. For vertex counts keep one copy. Zero or one location is immediate. Order the rest lexicographically by *(x,y)*. This is horizontal order after a sufficiently small positive shear $x\gets x+\lambda y$. No numerical choice is needed: the shear has determinant one, so it preserves cross products comparing rightward directions, including ties. Below, *x* refers to the sheared coordinate.

For a rightward edge *ab* restrict attention to $x_a<x_q\le x_b$. Let $A_{\ge}(a,b)$ sum the weights of these points on or above the edge, and $A_{>}(a,b)$ sum those strictly above it.

- For the lower chain, maximize the sum of $A_{\ge}$ along rightward edges of strictly increasing slope. Call the best score from *s* to *t* $L[s,t]$.
- For the upper chain, maximize the sum of $-A_{>}$ along rightward edges of strictly decreasing slope. Call this $H[s,t]$.

For each endpoint pair the best enclosed weight is

$$
w(s)+L[s,t]+H[s,t].
$$

Take the maximum over rightward pairs, all singleton weights and zero.

**Proof.** The hull of all collected points lies inside the original polygon and collects exactly the same points. Delete collinear intermediate vertices without dropping their weights. The lower and upper hull chains now have the required strict turns. Conversely, two such chains with common endpoints bound a convex region: the lower graph is convex and below the endpoint chord, the upper graph concave and above it. Hence the chains can be optimized independently.

At every input abscissa after *s* through *t*, exactly one edge per chain owns that abscissa. Subtracting the weight strictly above the upper graph from the weight on or above the lower graph counts both boundaries correctly. Only *s* remains to add. Two direct edges give a segment. A point or segment can be thickened by a small square without reaching any other input, since the excluded set is finite. The empty solution is realized away from all points.

**Preprocessing.** For each start *a*, sort its rightward edges by slope and give tied slopes one rank. Insert the endpoints *b* in horizontal order into a balanced tree storing weight sums by rank. Just after inserting *b*, the inclusive and strict suffix sums at its rank are exactly the two charges: a point is above the line precisely when its slope from *a* is larger. This costs $O(n^2\log n)$ time in total.

**Vertex-count variant.** Give every edge on both chains score one and omit the start weight. A bent chain lies strictly to one side of the chord in its interior, and its first and last slopes strictly bracket the chord slope, a weighted average. Thus whenever either chain bends, the endpoint turns are strict too. The two edge counts sum to the number of vertices. Two direct edges count two points. Other input points inside or on this hull need not be selected.

## 2. Split the slope order {#split}

Run the following computation separately for each chain direction. Sort all rightward edges into equal-slope classes and build a balanced binary tree on the classes in chain order. At a node spanning interval *C*, write $E_C$ for its edges and $D_C[s,t]$ for the best nonempty chain score using only these classes. A leaf allows just direct edges, since turns are strict.

**Which entries exist?** Precisely the pairs in $E_C$. The direct edge suffices in one direction. For the other, let a chain have edge slopes $m_i$ and positive horizontal increments $\Delta_i$. Its chord has slope

$$
\frac{y_t-y_s}{x_t-x_s}=\frac{\sum_i\Delta_i m_i}{\sum_i\Delta_i}.
$$

This lies between the extreme slopes, so the chord belongs to the same interval. In particular every output pair of a join already has a slot in one child.

Let *I,J* be consecutive children in chain order. Copy their entries into the parent to cover chains staying in one child. For each triple with $sa\in E_I,\ at\in E_J$, offer the parent entry for *st* the value

$$
D_I[s,a]+D_J[a,t].
$$

Keep the largest offer or copied value. Every chain using both children crosses the split exactly once. Every such concatenation is legal because all slopes of the first child precede all slopes of the second. This proves the recurrence. The two root tables give *L* and *H*.

## 3. Group compatible pairs by two orders

At a split let $m=|E_I|+|E_J|$. The next construction uses $\widetilde O(m)$ time, where the tilde suppresses factors polynomial in $\log n$.

For either child *C*, let $\ell,u$ be its numerical minimum and maximum slopes, even when processing decreasing slopes. Sort just the incident points by each of

$$
y-\ell x,\qquad ux-y,
$$

breaking ties by increasing *x*. An edge *st* belongs to the child exactly when *s* precedes *t* in both orders. Indeed, the keys sum to $(u-\ell)x$, so simultaneous precedence implies rightward order when the bounds differ. For equal bounds the keys are opposites and both must tie, leaving the horizontal tie-break. For a rightward pair the two comparisons say exactly that its slope is between the bounds inclusively. Thus the orders can be implemented by comparing slopes with the boundaries, without computing sheared coordinates.

In each order place the ranks at the leaves of a complete binary tree, padding at the end. Label each edge by the pair of lowest common ancestors of its endpoints, one per tree. For a fixed label all sources lie in the two left subtrees and all targets in the two right subtrees. Every source can therefore be paired with every target, with exactly the same label. The labels partition the edges into complete bipartite graphs.

A point has only $O(\log n)$ ancestors per tree, hence participates in $O(\log^2 n)$ labels per side. Sort actual edges by label and deduplicate endpoint lists. Walking ancestor paths even separately per edge costs only logarithmic overhead. No empty graph is built.

## 4. Count three kinds of pairs {#count}

Write the two partitions as $X_i\times U_i$ and $V_j\times Z_j$. For each nonempty intersection build one block

$$
X_i\times Y_{ij}\times Z_j,\qquad Y_{ij}=U_i\cap V_j.
$$

At a middle point *a*, pair its incoming and outgoing label lists and emit a record *(i,j,a)* for each pair. There are $O(\log^4 n)$ records per incident point. Sort by label pair to form the intersections. Each legal triple occurs exactly once because its two edges have unique labels. Within a block all triples are legal.

For example, a block of sizes *3, 2, 3* has eighteen triples but only nine output pairs. Other blocks may improve those same outputs. To bound that repetition, write *x,y,z* for the three sizes in each block. Then at this split

$$
\sum_{\text{blocks}}(xy+yz+xz)=\widetilde O(m).
$$

- **First inputs, xy.** An edge *sa* fixes *i*. Its middle point belongs to only $O(\log^2 n)$ source lists of the second child, bounding the choices for *j*.
- **Second inputs, yz.** An edge *at* fixes *j*, and the same bound applies to the first child's target lists containing *a*.
- **Outputs, xz.** The chord argument puts each *st* in the parent's *m* edges. The source *s* allows only $O(\log^2 n)$ first labels, and the target *t* as many second labels. Each label pair contributes one block, regardless of how many middle points it contains.

This proves the sum bound. It pays for copying lists, extracting submatrices and looking up outputs in balanced dictionaries, even when many blocks reuse a list.

## 5. Pay for square products {#products}

For a block $X\times Y\times Z$ we need the entries of $D_I[X,Y]\star D_J[Y,Z]$, maximized into the parent. Let $h=\min(x,y,z)$. Fix a rational $0<\epsilon<p-2$.

**Short side at most $n^\epsilon$.** Enumerate the triples. Since $xyz/h=\max(xy,yz,xz)$, the time is at most $O((xy+yz+xz)n^{p-2})$ before dictionary overhead.

**Longer short side.** Split each axis into groups of at most *h* elements. Pad each triple of groups to a square product of side *h* and maximize over middle groups. The shortest axis uses one group, and each of the other two uses at most twice its length divided by *h*. There are at most $4xyz/h^3$ products. Initialization and output scans take $O(h^2)$ per product, apart from logarithmic lookup overhead. The total cost is bounded by

$$
\begin{aligned}O(xyz/h^3)\,h^{p+o(1)}&=O(xyz/h)\,h^{p-2+o(1)}\\&\le (xy+yz+xz)\,n^{p-2+o(1)}.\end{aligned}
$$

**Finite padding.** Put $M=1+n+\sum_q|w(q)|$. A chain's half-open horizontal ranges are disjoint, so every legal chain score has magnitude below *M*, also for unit edge scores. Use *−5M* for padding. Any sum involving it falls below *−M* and can be discarded. For integer inputs *M* is polynomial in *n*. The cutoff matters: whenever we call a product, $n<h^{1/\epsilon}$, so even padded entries are polynomial in the actual product dimension.

**Total.** At any depth the slope intervals are disjoint, so the sum of *m* is at most $\binom n2$. The three pair counts therefore cost only $\widetilde O(n^2)$ per depth before the factor $n^{p-2+o(1)}$. Both orders, all logarithmically many depths, preprocessing and the root scan fit in $n^{p+o(1)}$ time. Expected costs add by linearity.

**Recover the hull.** Keep completed sparse tables, totaling $O(n^2\log n)$ entries besides product workspace. From the winning pair in each root, first test whether a copied child value attains the optimum. Otherwise scan all middle points for a sum equal to the stored value. Recurse on the nonempty parts until reaching direct edges. At each depth the visited parts contain disjoint nonempty portions of the recovered chain, so at most *n − 1* scans per chain suffice. This adds $\widetilde O(n^2)$ time and requires no maximizing indices from the product routine.

## Scope and checks

The reduction transfers an assumed exponent; it gives no lower bound for a single enclosure optimum. In particular, faster product routines may use operations beyond the [max-plus circuit model](circuits.html). Exact predicates are essential to the argument about slope ties.

The two-chain decomposition comes from the cubic [planar enclosure algorithm](cite:enclosure). [Jabal Ameli and Zarrabi-Zadeh](cite:maximum-triangle) previously used min-plus to maximize the point count inside a triangle. Here the number of hull vertices is unrestricted. A targeted literature check on December 19, 2026 found no matching transfer for either objective; priority remains open.

AI assisted in developing and checking the argument and drafting this note. Internal tests on 410 inputs checked 39,372 joins, 445,502 crossing triples and 796 hull objectives, including tests of uneven tilings. They used ordinary loops for products, so they check the decomposition rather than the running time of a fast product routine. Independent review is pending.

## References

- [Planar enclosure, Theorem 3.3 and Open Problem 1](cite:enclosure) — the two-chain approach and cubic baseline.
- [@integer-product] — the deterministic product hypothesis with $p=2.99450$ for polynomially bounded integers.
- [Real min-plus product, Theorem 35](cite:triangles) — the Las Vegas hypothesis with $p=2.998$ in expectation.
- [@maximum-triangle] — min-plus reduction for three vertices.
