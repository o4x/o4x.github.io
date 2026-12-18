<h1>Verification</h1>
    <p>Lean checks the 3SUM reduction in scaled integer coordinates. The notes also have finite tests. These can catch mistakes, but passing them does not establish a theorem or replace independent review.</p>
    <p class="links"><a href="#lean">Lean proof</a><a href="#replay">Run an experiment</a><a href="#runs">Finite checks</a></p>
    <section id="lean">
      <h2 data-n="1">The 3SUM reduction</h2>
      <p>For any list of at least three distinct integers, <code>signed_enclosure</code> proves that the optimum is <strong>3</strong> if three labels sum to zero and <strong>2</strong> otherwise. The construction emits 3n sites using 5n integer arithmetic operations, counting each multiplication, addition or subtraction as one.</p>
      <p>Multiply heights by eight. Rewards now sit at 8x³, guards are two units above and below, and the witness strip has half-width one in the vertical direction.</p>
      <p>Only rewards collected without either guard can increase the score. Between the two extreme such rewards, any other one must lie on their chord. The cubic identity allows at most one, and only for a zero-sum triple.</p>
      <p>Lean proves the upper bound for any region closed under lattice points on segments and exhibits a parallelogram attaining it. It also checks intersections of integer half-planes. The link to the real plane is elementary: a convex polygon contains every point of every segment between its points. The formalization uses this lattice condition directly.</p>
      <p class="links"><a href="notes/3sum.html#gap">Cubic gap</a><a href="notes/3sum.html#upper">Upper bound</a><a href="notes/3sum.html#witness">Witness</a><a href="verification/CubicGap.lean">Lean source</a></p>
      <pre>lean -DwarningAsError=true verification/CubicGap.lean</pre>
    </section>
    <section id="replay">
      <h2 data-n="2">Run an experiment</h2>
      <p>Run the commands from the <a href="https://github.com/rezadalman/rezadalman.github.io">repository root</a> with Lean 4.37.1 and Python 3.11 or later. The Python programs use only the standard library.</p>
      <h3>Exhaustive search on a small grid</h3>
      <p>For each set of at least three labels from −4 through 4, compare the best reward hull against direct triple enumeration. This separate <a href="verification/gadget.py">public check</a> covers 466 sets: 282 yes and 184 no.</p>
      <pre>python3 -I verification/gadget.py</pre>
      <h3>Integer score threshold</h3>
      <p>The <a href="verification/approximation.py">threshold check</a> tests seven possible score pairs. Compare <a href="lab.html?ratio=200#ratio-example">exactly ⅔</a> with <a href="lab.html?ratio=201#ratio-example">201/300</a>.</p>
      <pre>python3 -I verification/approximation.py</pre>
      <h3>Weighted triangles</h3>
      <p>The <a href="verification/empty-triangles.py">triangle check</a> compares split budgets with direct containment tests, counting or ignoring boundary blockers.</p>
      <pre>python3 -I verification/empty-triangles.py</pre>
      <h3>Two solvers, one input</h3>
      <p><a href="lab.html?points=80,80,3;440,80,3;260,260,3;260,80,-5&amp;step=0#sweep">Replay a boundary penalty.</a> The exhaustive search and slope sweep both give 6. Move the penalty off the top edge toward the outside and the optimum rises to 9.</p>
    </section>
    <section id="runs">
      <h2 data-n="3">Claims and evidence</h2>
      <p>Each ID links to a proof step. Python checks cover the examples described. Lean links open the named theorem in the scaled integer model. “Written argument only” means no executable check is linked for that step.</p>
      <p>Each <a href="site/checks.json">record</a> identifies the note edition and the run by SHA-256. Run the linked scripts from the repository root. The public 3SUM script tests a separate set of 466 examples.</p>
      $runs
    </section>
