# Claims and evidence

Each ID links to the written argument. Python checks cover only the examples described. Lean links refer to the [scaled integer model](README.md#verification). Written argument only means no executable evidence is mapped here.

## A 3SUM reduction for signed convex enclosure

- [`3sum#gap`](https://rezadalman.github.io/notes/3sum.html#gap) Cubic gap — [Lean: factor](verification/CubicGap.lean#L13), [Lean: separation](verification/CubicGap.lean#L26), [Lean: unique_exception](verification/CubicGap.lean#L31)
- [`3sum#upper`](https://rezadalman.github.io/notes/3sum.html#upper) Upper bound — [Lean: count_upper](verification/CubicGap.lean#L88), [Lean: count_free](verification/CubicGap.lean#L100), [Lean: reduction](verification/CubicGap.lean#L234)
- [`3sum#witness`](https://rezadalman.github.io/notes/3sum.html#witness) Matching witness — [Lean: attain_two](verification/CubicGap.lean#L208), [Lean: attain_three](verification/CubicGap.lean#L190), [Lean: walls_strip](verification/CubicGap.lean#L279)
- [`3sum#statement`](https://rezadalman.github.io/notes/3sum.html#statement) OPT ∈ {2, 3} — [Lean: signed_enclosure](verification/CubicGap.lean#L320), [Lean: polygon_optimum](verification/CubicGap.lean#L285), [Python](verification/gadget.py) Compare reward hulls with zero-sum triples on 466 label sets.

## 3SUM hardness of approximating signed convex enclosure

- [`approximation#strict`](https://rezadalman.github.io/notes/approximation.html#strict) Ratio strictly above ⅔ — [Python](verification/approximation.py) Enumerate seven score pairs, including equality at two thirds.
- [`approximation#proof`](https://rezadalman.github.io/notes/approximation.html#proof) Decide by the score — [Python](verification/approximation.py) Check the score decision assuming an optimum of two or three.

## A max-plus circuit lower bound for signed convex enclosure

- [`circuits#triangles`](https://rezadalman.github.io/notes/circuits.html#triangles) Cubic mask family — [Python](verification/circuits.py) Test guards and probe masks before perturbation.
- [`circuits#lemma`](https://rezadalman.github.io/notes/circuits.html#lemma) Edge-to-gate lemma — Written argument only.
- [`circuits#pairs`](https://rezadalman.github.io/notes/circuits.html#pairs) Pair exposure and lower bound — [Python](verification/circuits.py) Test rectangle separation and pair isolation for sizes 2 through 13.
- [`circuits#matching`](https://rezadalman.github.io/notes/circuits.html#matching) Upper construction — Written argument only.
- [`circuits#statement`](https://rezadalman.github.io/notes/circuits.html#statement) Θ(n³) maximum gates — Written argument only.

## Signed convex enclosure via max-plus matrix multiplication

- [`algorithm#chains`](https://rezadalman.github.io/notes/algorithm.html#chains) Two chains — [Python](verification/algorithm.py) Compare chain optima with exhaustive hull scores.
- [`algorithm#split`](https://rezadalman.github.io/notes/algorithm.html#split) Slope split — [Python](verification/algorithm.py) Compare blocked joins with direct joins.
- [`algorithm#count`](https://rezadalman.github.io/notes/algorithm.html#count) Count pairs — [Python](verification/algorithm.py) Test the block counts and tiling on finite inputs.
- [`algorithm#statement`](https://rezadalman.github.io/notes/algorithm.html#statement) Product assumption — Running time assumed for square max-plus products.
- [`algorithm#products`](https://rezadalman.github.io/notes/algorithm.html#products) Transfer the exponent — Written argument only.

## Weight query complexity of signed convex enclosure

- [`weights#masks`](https://rezadalman.github.io/notes/weights.html#masks) Binary masks — [Python](verification/weights.py) Test disjoint joins and binary output masks.
- [`weights#batch`](https://rezadalman.github.io/notes/weights.html#batch) Batch comparisons — [Python](verification/weights.py) Compare direct sign batches with hull enumeration.
- [`weights#sample`](https://rezadalman.github.io/notes/weights.html#sample) Sample inference — [Python](verification/weights.py) Check inference identities, not the sampling procedure.
- [`weights#statement`](https://rezadalman.github.io/notes/weights.html#statement) O(n log⁴ n) expected queries — Written argument only.

## A geometric query lower bound for signed convex enclosure

- [`geometry#family`](https://rezadalman.github.io/notes/geometry.html#family) Hidden alternatives — [Python](verification/geometry.py) Test forced guards in projected configurations.
- [`geometry#local`](https://rezadalman.github.io/notes/geometry.html#local) Local polynomials — [Python](verification/geometry.py) Compare two sample predicates on four labels.
- [`geometry#affine`](https://rezadalman.github.io/notes/geometry.html#affine) Global affine tests — Written argument only.
- [`geometry#scales`](https://rezadalman.github.io/notes/geometry.html#scales) Ω(n²) expected tests — Written argument only.

## Maximum-weight triangles with a blocker budget

- [`empty-triangles#coordinates`](https://rezadalman.github.io/notes/empty-triangles.html#coordinates) Fix a corner — [Python](verification/empty-triangles.py) Compare transformed feasibility with orientation tests.
- [`empty-triangles#split`](https://rezadalman.github.io/notes/empty-triangles.html#split) Split the budget — [Python](verification/empty-triangles.py) Compare feasible triples under both boundary rules.
- [`empty-triangles#search`](https://rezadalman.github.io/notes/empty-triangles.html#search) Find the best pair — [Python](verification/empty-triangles.py) Test the two comparison cases by enumeration, without range trees.
- [`empty-triangles#cost`](https://rezadalman.github.io/notes/empty-triangles.html#cost) Sum the work — Written argument only.
