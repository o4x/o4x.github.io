---
id: geometry
number: 6
title: A geometric query lower bound for signed convex enclosure
project: signed-convex-enclosure
type: research-note
status: unreviewed
revised: '2026-12-17'
topics:
- computational-geometry
- query-complexity
- lower-bounds
techniques:
- perturbations
- indistinguishability
kind: Claim
formula: \Omega(n^2)\ \text{queries}
summary: Even distinguishing an optimum of 2 from one of 3 can require quadratically many geometric tests.
  Here the weights are known, but coordinates are accessible only through polynomial sign tests on up to four
  points or affine sign tests on all points.
statement: Ω(n²) tests with known weights and access through polynomial signs on at most four points or affine
  signs on all points.
questions:
  - id: five-labels
    title: Can the local polynomial argument handle five labels?
    kind: research
    step: local
    technique: perturbations
    assumption: The draft uses four labels both to limit how many triples a test covers and to move four points in general position through a neighborhood by projective transformations.
    example: >-
      The five labels $-2,-1,0,1,2$ contain two zero-sum triples,
      $(-2,0,2)$ and $(-1,0,1)$. Also, fixing the images of four points
      in general position determines a projectivity, leaving no freedom to move
      a fifth point independently.
    conclusion: >-
      Two covered triples alone would change only a constant in the count.
      What could replace the neighborhood argument for a fifth point?
      The example does not give a faster algorithm.
proof:
  group: Queries
  name: Geometry queries
  scope: Weights are known. Hidden coordinates are accessible only through polynomial signs on at most four
    labels or affine signs on all coordinates. Count expected tests in the worst case, with error at most ⅓
    per input.
  steps:
  - - target: family
      label: Hidden alternatives
      explanation: Start with quadratically many candidate triples. Preserving one special triple before the
        final perturbation changes the optimum from 2 to 3.
  - - target: local
      label: Local polynomials
      explanation: Control which alternatives can change the answer to a test on at most four labels.
    - target: affine
      label: Global affine tests
      explanation: A separate argument handles tests that can involve every label but are affine in the coordinates.
  - - target: scales
      label: Ω(n²) expected tests
      explanation: Common perturbation scales and a randomized indistinguishability argument combine the two
        test classes.
---

A convex polygon scores the sum of the weights of all input points inside it or on its boundary. Suppose the labels and weights are known, but coordinates are hidden. How many geometric tests does it take to tell whether the maximum score is 2 or 3?

**Draft theorem.** On *N* real planar points in general position (no three collinear), the worst-case expected cost is $\Omega(N^2)$ queries, even with error probability at most one third on each input. A query returns the sign of either:

- an arbitrary real polynomial in the coordinates of at most four input labels, or
- an affine function of all coordinates.

The tree can choose the query and its coefficients using earlier answers and private randomness. It has no other access to coordinates. The first class includes orientation, slope comparison for ordered pairs with known horizontal order, and incircle determinants.

**Idea.** Start with quadratically many collinear triples. Break all of them for a baseline input, but spare one triple at a time for the alternatives. Tiny negative points turn the spared triple into a score advantage that survives a final perturbation. The difficulty is hiding the change from tests that see only part of the triple. A shared random projective transformation removes accidental polynomial equalities on small groups of points.

## 1. A family of score gaps {#family}

Use centers indexed by the integers from −*h* through *h*. The limiting center with parameter *i* is $p(i)=(i,i^3)$. Subtracting the first row from the other two in the orientation determinant and factoring differences gives

$$
D(p(a),p(b),p(c))=(b-a)(c-a)(c-b)(a+b+c).
$$

Each pair determines at most one third parameter, so no four centers are collinear. There are $\Theta(h^2)$ collinear triples: for a lower bound take $1\le i<j\le h/2$ and −*i* − *j*. Call the family of all zero-sum triples $\mathcal T$.

In the baseline add a small positive $\epsilon$ to every parameter. In alternative $T\in\mathcal T$ shift only those outside *T*. Parameter order is unchanged. Every originally nonzero sum retains its sign, and every zero sum becomes positive except *T* in its own alternative. Thus all other orientations agree strictly with the baseline.

Apply the same projective transformation *H* to all configurations. Choose its matrix from a small open neighborhood of the identity, with positive determinant and positive homogeneous denominators at the centers. This preserves orientation signs, and we can shrink the neighborhood to preserve horizontal order. Write *cᵢ* for the transformed centers. Each has weight +1. Add two guards of weight −1 at

$$
c_i+\delta u_i^+,\qquad c_i+\delta u_i^-,
$$

with directions independently chosen near the upward and downward vertical unit vectors. Use the same choices across inputs.

**Forced guards.** In any noncollinear center triple, the vertical through the horizontally middle center hits the opposite edge in its relative interior. The ray toward that intersection points strictly into the triangle. We may choose uniform open neighborhoods of the vertical directions: for fixed *h* all center chords have uniformly bounded slopes, so near-vertical rays stay on the same side of each incident line as the corresponding vertical ray. With *δ* sufficiently small the guard on the inward ray is strictly inside.

Any convex polygon containing *k* ≥ 2 centers contains the triangle of its two horizontal extremes with each intermediate center. On the baseline this forces *k* − 2 distinct guards. In an alternative at most one intermediate center escapes this argument. The respective upper bounds are 2 and 3. A thin triangle around a baseline pair attains 2; around the exceptional segment containing all three centers it attains 3. Indeed the supporting lines contain no other centers, and the near-vertical offsets move guards of on-line centers off the line. All other guards stay away for small *δ*. Take the desired centers strictly inside these witnesses.

Finally perturb every label independently on a much smaller scale. Strict containments, exclusions and center order survive, so the scores persist even when the exceptional centers cease to be collinear. Choose *h* maximal with $3(2h+1)\le N$. Put the fewer than six spare labels at independent generic locations far outside the witnesses with weight −1. They cannot raise a score.

## 2. What can one local polynomial detect? {#local}

Group each center and its guards under one index. Say a local query *covers* *T* if its labels meet all three groups of *T*. Four groups can cover at most one limiting triple: two distinct triples among four would share a pair. We show that for any fixed query and uncovered *T*, its baseline and alternative signs agree almost surely for all sufficiently small scales. Generic choices below have continuous densities on the indicated open sets.

First ignore the final perturbation. Identify repeated labels and discard identically zero tests, which always agree. Substitute the guard formulas, treating centers, offsets and padding coordinates as independent variables. Expand the polynomial in *δ* and let *Q* be its first formally nonzero coefficient. Such a coefficient exists: for fixed nonzero *δ*, arbitrary label coordinates can be realized by choosing centers and solving for offsets, before restricting to the open neighborhoods.

**No limiting triple among the groups.** Up to four distinct projective points with no three collinear can move through an open set under *H*. Complete them to a frame of four such points. Representatives of the first three form a basis, and all coordinates of the fourth in that basis are nonzero. Rescale the basis so their sum represents the fourth. Mapping this basis to the corresponding basis of any nearby frame gives a projectivity close to the identity. Thus *Q* cannot vanish throughout the available open set. After clearing the nonzero projective denominators, its zero set has measure zero, as for any nonzero polynomial. Almost surely both configurations therefore approach the same nonzero value of *Q*.

**One limiting triple *S*.** Now the available center tuples contain a relative neighborhood in the hypersurface $D_S=0$ of collinearity. To see this, take representatives of the first two points on the line and rescale them so their sum represents the third. Complete the basis with the fourth point off the line, adding one if necessary. The same basis map realizes every nearby tuple satisfying the constraint.

Factor $Q=D_S^m R$ with *m* maximal, possibly zero. Then *R* is almost surely nonzero at the limit. Here is why the relative neighborhood suffices. Translate one point to the origin and use the two difference vectors $(a,b),(c,d)$ as coordinates. Then $D_S=ad-bc$. On the chart $a\ne0$, vanishing on a relative open set would make $R(a,b,c,bc/a,\ldots)$ identically zero as a rational function. Over the fraction field this gives the factor $d-bc/a$. Since *a* and *bc* are relatively prime, the primitive polynomial *ad* − *bc* then divides *R* in the polynomial ring by Gauss's lemma, a contradiction. Extra independent variables cause no change. Clearing denominators again gives a measure-zero exceptional set.

For an uncovered alternative, $S\ne T$. So *Dₛ* has the same strict sign on both shifted inputs. The residual factor keeps its common nonzero limiting sign. This proves agreement for the leading coefficient, even if it tends to zero.

## 3. Why an affine test can read every label {#affine}

Group the coordinate coefficients of an affine test by center. Its constant term in *δ* is an affine function of transformed centers and padding. No nonzero such function vanishes identically as the generic parameters vary. Padding coefficients must first vanish by independence. For the centers put $p_i=(i,i^3,1)^\top$ and write *A*, *B*, *C* for the rows of *H*. A putative identity at the limit has the form

$$
b+\sum_i\frac{(a_iA+b_iB)p_i}{Cp_i}=0.
$$

Multiply by all denominators. A polynomial identity on an open set holds everywhere, so we may now specialize *C* to annihilate just *pᵢ*: the other points exclude only finitely many proper subspaces of that plane of rows. Only the *i*th numerator survives, times a nonzero product. Varying *A* and *B* freely forces both coefficients to vanish. Repeat for each index; then *b* vanishes too.

Consequently a nontrivial grouped term has a common nonzero limiting sign almost surely. If it is identically zero, only *δ* times a linear form in the independent guard offsets remains. That form is generically nonzero unless every guard coefficient vanishes, in which case the grouping also forces all center coefficients to vanish. Thus dense affine tests need not be counted as covering any triple.

## 4. Common scales and random choices {#scales}

Use the same bounded random displacement vectors for corresponding labels in every input. Choose the guard scale *δ* and final displacement scale *η* by

$$
\delta=e^{-1/\epsilon},\qquad \eta=e^{-1/\epsilon^2}.
$$

For fixed generic parameters, center coordinates are rational in *ε* with denominators nonzero at zero. Every nonzero rational expression in them has a first nonzero power of *ε*. Hence the leading nonzero power of *δ* in any fixed test dominates all later powers, and the final displacement is smaller than any fixed power of *δ*. This justifies the sign comparisons above.

The same scale choice works for the geometry. Nonzero center altitudes shrink at worst polynomially in *ε* by the determinant formula and bounded chord lengths. The two incident-line margins of an inward guard are bounded below by a positive constant times *δ* by the direction choice. On a witness line the relevant guards are likewise at distance at least a constant times *δ*. Thus displacements of order *η* preserve forced guards and leave room for thin witnesses. Independent continuous displacements give general position almost surely for each fixed *ε*.

**Coupling the trees.** Let *t* be the finite worst-case expected depth. Truncate at $D=\lceil12t\rceil+1$ with a fixed default answer. On each valid input Markov's inequality bounds the lost success probability by 1/12. Thus the probability of answering 3 differs by at least $1/3-2/12=1/6$ between each alternative and the baseline.

Run both inputs with the same random tape. For a fixed tape the truncated ternary tree has finitely many nodes, including all possible adaptive histories. Almost surely over geometric parameters, all its uncovered tests agree eventually. By bounded convergence over parameters and tapes, the probability of any uncovered disagreement tends to zero as *ε* tends to zero. The probability of invalid geometry also tends to zero. This argument needs no single threshold that works for every random tape.

Until a covering test occurs on the baseline path, the two runs therefore follow the same path except on an event of probability $o(1)$. The output gap forces that path to cover each fixed *T* with probability at least $1/6-o(1)$. Sum over the finite family for fixed *h* and take the limit. Each test covers at most one triple, so

$$
D\ge |\mathcal T|/6=\Omega(h^2).
$$

Since *N* grows linearly with *h*, the claimed expected lower bound follows.

## 5. If the algorithm can compute with coordinates

The preceding proof does not give a quadratic RAM bound or a bounded-bit construction. Five points already have ten coordinates but the projective group has only eight degrees of freedom. The open-set argument therefore fails for unrestricted five-label tests.

**Separate draft proposition.** In deterministic algebraic computation trees on unrestricted real inputs, computing either the exact signed enclosure optimum or the largest size of a subset in strictly convex position takes $\Omega(N\log N)$ worst-case time. In the second problem every selected point must be a vertex of the selected hull. Neither reduction assumes general position.

Use the connected-component theorem for algebraic computation trees cited below: deciding a set with *K* connected components in *m* real variables takes depth at least $\Omega(\log K)-O(m)$. Each reduction uses linear construction cost and separates *m*! accepted inputs, giving the result since $\log(m!)=\Theta(m\log m)$.

### Signed enclosure: boxes of slopes

Fix disjoint closed intervals $I_j=[s_j-w,s_j+w]$ of positive width for *j* from 1 to *m*. Use the origin, variable centers $(a_i,a_i z_i)$, and one fixed center on each of the 2*m* boundary rays of slopes $s_j\pm w$. All nonorigin abscissae are distinct and positive, with the variable ones smaller than the fixed ones.

At each permutation $z_i=s_{\pi(i)}$ the rays are distinct. A triple through the origin is noncollinear. For any other triple, varying one abscissa along its ray avoids the line through the other two, which cannot equal that ray. Generic constants thus avoid all finitely many forbidden equalities simultaneously. Give every center +1 and add guards of weight −1 a common small vertical distance above and below each, including the origin. As in section 1, every permutation has optimum 2: choose the distance small enough for all these finitely many configurations.

On the boundary of the product box $\prod_i I_{\pi(i)}$, some variable center shares its ray with a fixed center. The line through them and the origin misses their vertical guards. Every other nonorigin center has slope separated from this boundary slope by at least the smaller of 2*w* and the minimum inter-interval gap. Choose the guard distance smaller than this bound times the least positive abscissa. Then the line misses every guard, and a thin triangle scores at least 3.

Thus the test $\mathrm{OPT}\le2$ accepts an interior point of each disjoint box and rejects its entire boundary. A connected accepting set meeting the interior cannot reach the exterior without meeting the boundary. This gives the required components using $9m+3$ labels. For intervening sizes add a bounded number of negative points outside a disk containing all box configurations and witnesses.

### Strict convex position: collisions

First require $0<x_i<m+1$ for every *i*, rejecting if any check fails. Place points $(x_i,x_i^2+\eta_i)$ with small distinct fixed offsets and two points at abscissae 0 and *m* + 1 at the same height above every possible variable point. Accept exactly when all *m* + 2 points are vertices.

At permutations of 1 through *m* the parabola gives strict lower vertices: each tangent lies strictly below the other variable points and the high endpoints. Small offsets preserve these finitely many strict separations, and the endpoints are horizontally extreme. But if two variables coincide in abscissa, the higher point lies strictly between the lower point and the interior of the high horizontal segment, hence inside their triangle. Every collision is rejected. Each difference $x_i-x_j$ therefore has constant sign on a connected accepting component, separating all permutations.

## Checks and attribution

AI assisted with proof development, checking and exposition. Both arguments await independent review. An internal exact-arithmetic run checked 29,925 support comparisons for two predicates (an incircle determinant and a difference of orientations), 162 box samples and 10,800 collisions. These finite examples do not verify arbitrary polynomials, genericity or the random-tree argument.

## Primary references

- [@degeneracies] (1995). Background on geometric decision-tree adversaries.
- [@trees] (1983). The connected-component bound used in section 5.
