<h1>Verification</h1>
    <p>One step of the 3SUM reduction has a machine-checked proof. The six notes also have finite tests. These can catch mistakes, but passing them does not establish a theorem or replace independent review.</p>
    <p class="links"><a href="#lean">Lean proof</a><a href="#replay">Run an experiment</a><a href="#runs">Finite checks</a></p>
    <section id="lean">
      <h2 data-n="1">The cubic gap</h2>
      <p>For distinct integer labels, a third point lies on the line through two others exactly when the three labels sum to zero. Otherwise the vertical gap is at least one. At most one third label lies on the line.</p>
      <p>Lean checks the endpoint identities, factorization and these consequences for all integer inputs under the stated assumptions. The convexity argument, guard count and attaining polygon remain informal.</p>
      <p class="links"><a href="notes/3sum.html#gap">Read the step</a><a href="verification/CubicGap.lean">Lean source</a></p>
      <pre>lean -DwarningAsError=true verification/CubicGap.lean</pre>
    </section>
    <section id="replay">
      <h2 data-n="2">Run an experiment</h2>
      <p>Run the commands from the <a href="https://github.com/rezadalman/rezadalman.github.io">repository root</a> with Lean 4.37.1 and Python 3.11 or later. Both Python programs use only the standard library.</p>
      <h3>Exhaustive search on a small grid</h3>
      <p>For each set of at least three labels from −4 through 4, compare the best reward hull against direct triple enumeration. This separate <a href="verification/gadget.py">public check</a> covers 466 sets: 282 yes and 184 no.</p>
      <pre>python3 -I verification/gadget.py</pre>
      <h3>Integer score threshold</h3>
      <p>The <a href="verification/approximation.py">threshold check</a> tests seven possible score pairs. Compare <a href="lab.html?ratio=200#ratio-example">exactly ⅔</a> with <a href="lab.html?ratio=201#ratio-example">201/300</a>.</p>
      <pre>python3 -I verification/approximation.py</pre>
      <h3>Two solvers, one input</h3>
      <p><a href="lab.html?points=80,80,3;440,80,3;260,260,3;260,80,-5&amp;step=0#sweep">Replay a boundary penalty.</a> The exhaustive search and slope sweep both give 6. Move the penalty off the top edge toward the outside and the optimum rises to 9.</p>
    </section>
    <section id="runs">
      <h2 data-n="3">Finite checks by note</h2>
      <p>These are summaries of local runs. Each <a href="site/checks.json">record</a> identifies the note edition and the run by SHA-256. Only the public checks above can be rerun from this site’s repository.</p>
      $runs
    </section>
