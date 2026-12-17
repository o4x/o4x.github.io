---
id: circuits
number: 3
title: A max-plus circuit lower bound for signed convex enclosure
project: signed-convex-enclosure
type: research-note
status: unreviewed
revised: '2026-12-17'
topics:
- computational-geometry
- circuit-complexity
- lower-bounds
techniques:
- max-plus
- exposed-faces
kind: Claim
formula: \Theta(n^3)\ \text{max gates}
summary: Even for a single optimum, the number of binary maximum gates needed in the worst case grows as n³.
  The circuit may add freely and start from arbitrary real affine functions of the weights. The key is a family
  of candidate polygons in which every pair of incidence vectors forms an edge of the same exposed face.
statement: Θ(n³) binary maximum gates in the worst case, with affine inputs and free addition.
questions:
  - id: branching
    title: How much branching can the circuit argument tolerate?
    kind: research
    step: lemma
    technique: exposed-faces
    assumption: Every gate computes a maximum of affine forms. This lets the draft track a fixed set of coefficient vectors through the circuit.
    example: >-
      A comparison can return $x$ when $x < 0$ and zero otherwise. The result
      $\min(x,0)$ is not convex, whereas every maximum of affine forms is convex.
      So even one branch can produce an intermediate function outside the representation.
    conclusion: >-
      Could the argument instead track each branch on its own region and charge for
      the comparisons? The example breaks the representation, not the claimed bound
      in its original model.
    related: [query-cost]
proof:
  edges:
  - triangles:pairs
  - lemma:pairs
  - pairs:statement
  - matching:statement
  group: Computation
  name: Max-plus circuits
  scope: Fix the sites. Allow arbitrary affine inputs in the weights, reuse and free addition. Count binary
    maximum gates. Branching and subtracting computed maxima fall outside the model.
  steps:
  - - target: triangles
      label: Cubic mask family
      explanation: The construction singles out a cubic number of triangle masks on an exposed face.
    - target: lemma
      label: Edge-to-gate lemma
      explanation: For a face whose vertices are pairwise adjacent, the draft claims at least one fewer maximum
        gate than vertices. The contact argument awaits independent review.
  - - target: pairs
      label: Pair exposure and lower bound
      explanation: Exposing each pair as an edge lets the draft apply the lemma to the triangle family, giving
        Ω(n³) gates.
    - target: matching
      label: Upper construction
      explanation: A separate chain computation uses O(n³) maximum gates.
  - - target: statement
      label: Θ(n³) maximum gates
      explanation: Together these would give a tight worst-case gate count even for one optimum value.
---

Fix *N* planar sites. Give each a real weight, possibly negative. What is the greatest total weight inside or on a convex polygon with any number of sides? A polygon missing all sites scores zero. {#statement}

**Claim.** In the worst case, computing this one value for every weight vector takes $\Theta(N^3)$ binary maximum gates. The circuit is a finite directed acyclic graph. It may reuse outputs, add for free and start from any real affine functions of the weights chosen for this geometry. The hard sites can be in general position.

Why should one answer cost so much? A polygon selects a binary vector, its *mask*. The construction below singles out a cubic family of masks in which every pair is joined by a polytope edge. That forces the circuit to connect the whole family, at a cost of at most one connection per maximum gate.

## 1. From edges to gates {#lemma}

Let *S* be any finite set of vectors. Its support function is $f(w)=\max_{s\in S}s\cdot w$. For enclosure take all feasible masks. An exposed face consists of all points of the convex hull maximizing a fixed linear functional.

**Lemma.** Suppose an exposed face *P* of $\operatorname{conv}(S)$ has vertex set *V* of size at least two, and every two vertices span an edge of *P*. Any circuit as above for *f* needs at least $|V|-1$ maximum gates.

**Restrict the circuit.** Evaluate at *tw*, divide by positive *t* and let *t* tend to infinity. Addition and maximum commute with this limit, so intercepts disappear and the output remains *f(w)*. Expand each gate as a maximum of linear forms. Their coefficient vectors form a finite set: maximum takes union, addition takes all pairwise sums. The output set has convex hull $\operatorname{conv}(S)$, since a point outside either hull could be strictly separated and would distinguish their support functions.

At each gate retain only vectors maximizing the functional exposing *P*. At addition this keeps all sums of retained vectors; at maximum it keeps the winning input or both on a tie. Thus the retained output set *R* spans *P* by convex combinations, and $V\subseteq R\subseteq P$. Real coefficients can produce nonvertices. We will count only contacts with vertices.

**What can one gate contribute?** Unfold the graph into a tree. A term chooses one surviving input at each visited maximum and both at each addition. Distinguish one visited occurrence of gate *g*. Its vector *x* and the sum *c* from outside that occurrence give the term *x + c*. Let *G* be the retained vectors at *g* and *C* all such outside sums over all occurrences and terms. Substituting any term of *g* into the distinguished position gives

$$
G+C\subseteq R,\qquad V_g=V\cap(G+C).
$$

Here $V_g$ is the contact set. Substitution works even with sharing: in the formal expansion of a sum, repeated occurrences can choose terms independently.

Each contact has a unique decomposition $v=x_g(v)+c_g(v)$. Indeed, if $x+c=x'+c'=v$, then the crossed sums *x + c′* and *x′ + c* lie in *P* and average to the vertex *v*. Both must equal *v*, forcing equality of the two parts.

Now cross the decompositions of distinct contacts *u, v*. The average lies on their edge, so both crossed sums lie on it: a supporting functional attaining its maximum at the average must do so at both points. Subtracting *v* from the first crossed sum gives

$$
x_g(u)-x_g(v)=\lambda(u-v),\quad 0\le\lambda\le1.
$$

If the two contributions agree, the difference between any third contribution and their common value is parallel to both *w − u* and *w − v*, where *w* is the third contact. Three vertices cannot be collinear, so that difference vanishes. Thus a gate whose contribution is nonconstant on its contacts, called *active*, is injective there.

**Count connections.** Make a graph on *V*. For each active maximum gate take the two sets of contacts realizable through its first and second inputs, respectively. If both sets are nonempty, join one representative of each, ignoring loops. This adds at most one edge per original gate.

In circuit order, the contacts of every active gate lie in one connected component:

- A leaf contributes a constant vector.
- At addition, both children have all parent contacts. By uniqueness their contributions sum to the parent's on these contacts. At least one child varies there, so its component contains them all.
- At maximum, on each input's set the child contributes the parent's vector. A set of size at least two therefore makes that child active by injectivity. Each nonempty set is connected within a component, including singletons. The sets overlap or the chosen edge connects them if both occur.

The output contributes *v* at every vertex *v*. It is active, so the graph is connected. Its at least $|V|-1$ edges prove the lemma.

## 2. A cubic family of triangles {#triangles}

Choose an integer $n\ge2$ and put $M=48n^2$. Use triples summing to one as planar coordinates, plotting the first two entries. Near each corner of the coordinate triangle put a row of *n* selectors, indexed from 0 to *n − 1*:

$$
\begin{aligned}A_i&=(1,i/M,-i/M),\\B_j&=(-j/M,1,j/M),\\C_k&=(k/M,-k/M,1).\end{aligned}
$$

Add the center $(1/3,1/3,1/3)$ and a guard midway between each consecutive pair in each row. A selector triangle $A_iB_jC_k$ touches each row only at its selected vertex: the corresponding coordinate of the other two vertices is strictly below one. Thus all guards and unchosen selectors are outside.

To record which selectors occur together, add a row of probes near side *AB*. For integers $1-n\le r\le n-2$ put

$$
Q_r=\left(\frac{1-d}{2},\frac{1-d}{2},d\right),\quad d=\frac{r+1/2}{2M}.
$$

Rotate coordinates cyclically for the other two sides. With $x=i/M,\ y=j/M$, expanding the determinant with rows $A_i,B_j,(u,v,z)$ gives $z+xy+xu-yv$. At the center this and its rotations are positive, so the triangle contains the center strictly. At an *AB* probe the other two determinants are positive too: their leading coordinate exceeds 1/3 and the remaining terms have absolute sum at most $2n/M+(n/M)^2<1/3$. The first determinant times *2M* is

$$
r+\tfrac12+i-j+2ij/M-d(i-j).
$$

The final two terms together have magnitude below $3n^2/M<1/2$. Thus exactly the probes with $r\ge j-i$ are inside. Their count is *n − 1 + i − j*. Summing cyclically cancels the differences, leaving *3(n − 1)* probes for every triangle.

Move each guard slightly toward the center. It now lies strictly inside every triangle formed by the center and two selectors straddling its old position in that row. Choose the moves small enough to preserve all strict exclusions. All required conditions are now finitely many open conditions, so a further small generic perturbation avoids every collinear triple. The site count is $3n+1+3(n-1)+3(2n-2)=12n-8$.

## 3. Exposing every pair {#pairs}

Maximize, in order, center inclusion, negative guard count, selector count and negative probe count. This is one linear objective: multiply the four counts with their indicated signs by descending powers of *N + 1*, from the cube to one. Each priority dominates all later ones.

With the center and no guards, convexity allows at most one selector per row. Every triple attains three and forces the probes of its triangle. Since all triangles attain the same minimum probe count, the surviving masks are exactly those *n³* triangle masks. Each is a vertex: a convex combination equal to a binary vector must agree with it in every coordinate.

Each surviving mask records six labels:

$$
i,\ j,\ k,\ j-i,\ k-j,\ i-k.
$$

Each label has an affine encoding with one entry equal to one and the rest zero. Selector rows already have this form. For a probe row prepend zero, append one and take successive differences. The single jump locates the threshold even for a full or empty row.

Fix two masks. Subtract one for every selected label absent from both in its position. This affine score is at most zero on the face. To tie at zero, a triple must choose each selector from the two given options. If two rows vary, write their paired labels as *(a,c)* and *(b,d)*, with *a ≠ b* and *c ≠ d*. Mixing the choices fails the difference test because

$$
\{c-a,d-b\}\cap\{d-a,c-b\}=\varnothing.
$$

Thus all varying rows must follow the same mask. Only the two chosen vertices tie, exposing their segment as an edge. The lemma gives *n³ − 1* maximum gates. For arbitrary sufficiently large *N*, take $n=\lfloor(N+8)/12\rfloor$ and pad with sites far outside all triangles in general position, penalized as guards.

## 4. Matching upper bound and scope {#matching}

Merge coincident weights and choose a horizontal direction giving distinct abscissas. Replace a polygon by the hull of the sites it collects. This preserves the collected set by convexity. A point or segment can be thickened slightly without reaching any excluded site. Removing intermediate collinear vertices leaves rightward lower and upper chains with strictly increasing and decreasing slopes respectively. Conversely any such chains sharing endpoints bound a convex hull: the lower graph is convex below the chord and the upper graph concave above it.

On each rightward edge *ab* count sites in $x_a<x_q\le x_b$. Charge a lower edge the weight on or above it and an upper edge the negative weight strictly above it. At each abscissa these charges leave exactly the weight between the graphs, boundaries included. Add the left endpoint separately. All edge charges are linear leaves.

For each start, initialize its score to zero and omit unreachable states. Sweep edges in increasing slope for the lower chain. For each reachable tail, offer its current score plus the edge charge to the head, keeping the maximum. Delay all updates of a tied class until its end. By induction the states then maximize over chains using processed classes: a chain using the latest class ends with just one such edge. Reverse the order for the upper chain. Reachability depends only on geometry. Each edge costs at most one maximum per start per sweep. Add the two best scores for each endpoint pair and the start weight, then maximize over pairs, singletons and zero. This uses $O(N^3)$ maximum gates.

The lower bound does not cover branching on comparisons, subtracting computed maxima or general running time. The [matrix product algorithm](algorithm.html) can use operations outside this circuit model.

## Checks and references

AI assisted in developing and checking the proof and drafting this note. Two internal AI reviews addressed the earlier integer-slope argument. The real-slope contact lemma awaits independent review. Internal checks for $2\le n\le13$ tested guard placement, triangle membership and all 5,777,239 mask pairs before generic perturbation. They do not test the circuit lemma.

- [Planar enclosure, Theorem 3.3 and Open Problem 1](cite:enclosure) — the algorithmic setting.
- [@sidon] — the integral Sidon bound.
- [@triangle-polynomial] — a cubic bound with quadratic input dimension.
- [@depth] — depth bounds for polytopes whose vertices are pairwise adjacent.
