<h1>Lab</h1>
    <p>Edit one instance, solve it two ways, then change which operations the algorithm may use.</p>
    <p class="links"><a href="#enclosure">Playground</a><a href="#sweep">Slope sweep</a><a href="#models">Model switches</a><a href="explore.html">3SUM</a><a href="#assumptions">Counterexamples</a></p>
    <noscript>Enable JavaScript to run the experiments.</noscript>
    <section id="enclosure" aria-labelledby="enclosure-title">
      <h2 id="enclosure-title" data-n="1">Convex enclosure playground</h2>
      <p><span class="kind">Problem.</span> Choose a convex polygon that maximizes the sum of the weights inside it or on its boundary.</p>
      <div class="controls placement" role="group" aria-label="Point type for empty space">
        <span>Tap to add</span>
        <button type="button" data-place="3" aria-pressed="true">reward</button>
        <button type="button" data-place="-3" aria-pressed="false">penalty</button>
      </div>
      <figure>
        <svg viewBox="0 0 520 320" role="group" aria-label="Weighted points. Blue hatching shows an optimal hull; the dashed outline is the hull of all rewards.">
          <defs>
            <pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
              <path d="M0 0V6" stroke="var(--blue)" stroke-opacity=".3" stroke-width="1.4"/>
            </pattern>
          </defs>
          <rect id="canvas" width="520" height="320" fill="transparent"/>
          <path id="naive" fill="none" stroke="var(--guide)" stroke-dasharray="3 4" stroke-linejoin="round"/>
          <path id="halo" fill="var(--blue)" stroke="var(--blue)" stroke-width="26" stroke-linejoin="round" stroke-linecap="round" opacity=".08"/>
          <path id="region" fill="url(#hatch)" stroke="currentColor" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
          <g id="points"></g>
        </svg>
        <div class="controls">
          <label for="weight">weight</label>
          <input id="weight" type="range" min="-9" max="9" value="0" disabled>
          <output for="weight" id="weight-value">—</output>
          <button type="button" id="remove" disabled>remove</button>
        </div>
        <dl class="ledger" aria-live="polite">
          <div><dt><svg viewBox="0 0 24 10" aria-hidden="true"><rect x="1" y="1" width="22" height="8" fill="url(#hatch)" stroke="var(--blue)" stroke-width="1.5"/></svg>optimum</dt><dd id="opt"></dd></div>
          <div><dt><svg viewBox="0 0 24 10" aria-hidden="true"><rect x="1" y="1" width="22" height="8" fill="none" stroke="var(--guide)" stroke-dasharray="3 3" stroke-width="1.5"/></svg>all rewards</dt><dd id="naive-score"></dd></div>
          <div><dt>search</dt><dd id="search"></dd></div>
        </dl>
        <div class="controls presets">
          <span>instance</span>
          <button type="button" data-preset="start">reset</button>
          <button type="button" data-preset="trap">trap</button>
          <button type="button" data-preset="ties">ties</button>
          <button type="button" data-preset="random">random</button>
        </div>
        <figcaption><span class="kind">Figure 1.</span> Drag a point or select it to change its weight. <span class="desktop-tip">Use the arrow keys to move it, <kbd>+</kbd> and <kbd>−</kbd> to reweight it, or <kbd>Delete</kbd> to remove it. Click empty space to add a reward, shift-click for a penalty.</span> In the trap, drag the penalty onto an edge. What happens exactly on the edge?</figcaption>
      </figure>
      <p class="share"><a id="point-link">Link to this instance</a></p>
      <p id="load-warning" role="status"></p>
      <details>
        <summary>Why is it enough to search subsets of rewards?</summary>
        <p>Replace any convex polygon by the convex hull of the rewards it contains. That hull lies inside the polygon, so it keeps every reward and can only drop penalties. The score does not decrease. Some optimum is therefore the hull of a set of rewards, and checking all <span data-tex="2^k">2<sup>k</sup></span> subsets of the <i>k</i> rewards finds it. The draft algorithm of <a href="notes/algorithm.html">the matrix product note</a> runs in polynomial time instead.</p>
        <p>The boundary is closed, so a penalty on an edge still counts. A segment stands for a polygon thin enough to exclude every point off it, and a lone reward for a tiny polygon around it.</p>
      </details>
    </section>
    <section id="sweep">
      <h2 data-n="2">Two chains, one optimum</h2>
      <p>The <a href="#enclosure">playground</a> tries subsets. This solver uses the same points but builds a lower chain in increasing slope order and an upper chain in decreasing order. It combines the best pair for every choice of endpoints.</p>
      <figure>
        <svg id="chain-plot" viewBox="0 0 520 320" role="img" aria-labelledby="chain-caption"></svg>
        <div class="controls">
          <button id="sweep-prev" aria-label="Previous update">←</button>
          <input type="range" id="sweep-step" min="0" max="0" value="0" aria-label="Chain update">
          <button id="sweep-next" aria-label="Next update">→</button>
          <button id="sweep-end">result</button>
        </div>
        <figcaption id="chain-caption" aria-live="polite"></figcaption>
      </figure>
      <dl class="ledger">
        <div><dt>final score</dt><dd id="chain-score"></dd></div>
        <div><dt>work</dt><dd id="chain-cost"></dd></div>
        <div><dt>cross-check</dt><dd id="agreement"></dd></div>
      </dl>
      <p class="label">Final score = start weight + lower contribution + upper contribution. Dotted rings show sites charged in the current update.</p>
      <p class="share"><a id="sweep-link">Link to this step</a></p>
      <details>
        <summary>What is an update?</summary>
        <p>Each update improves a chain from the winning left endpoint to some site, possibly outside the final hull. Letters follow horizontal order; a small shear breaks vertical ties. Edges of equal slope are processed together, so one cannot extend another.</p>
        <p>Each rightward edge counts only sites after its start through its end. A lower edge adds weights on or above it. An upper edge subtracts weights strictly above it. Adding the left endpoint once then counts both boundaries correctly. Try the ties preset to see a penalty on a straight segment.</p>
        <p>Work counts reachable extensions across both sweeps and all starts, not elapsed time. This implements the direct sweep, not the conditional faster matrix product algorithm.</p>
      </details>
      <p class="links"><a href="notes/circuits.html#matching">Sweep argument</a></p>
    </section>
    <section id="models">
      <h2 data-n="3">Change the computational model</h2>
      <p>Start with a restriction from a draft. Allow one extra operation and see which proof step needs a new argument.</p>
      <div id="model-switches">
        <fieldset>
          <legend>Max-plus circuits</legend>
          <label><input type="checkbox" value="branch"> Branch on a weight comparison</label>
          <label><input type="checkbox" value="subtract"> Subtract a computed maximum</label>
          <p data-base>Affine inputs, addition and maximum preserve convexity. A gate can be represented as a maximum of affine forms.</p>
          <p data-case="branch" hidden>Return x when x &lt; 0 and zero otherwise. The result min(x, 0) is not convex: its value at 0 is 0, above the average −½ at −1 and 1.</p>
          <p data-case="subtract" hidden>Compute 0 − max(x, −x). The result −|x| has a peak at zero. The rule that adds sets of coefficient vectors cannot represent this gate.</p>
          <a href="research.html#step-circuits-lemma">Edge-to-gate lemma</a>
        </fieldset>
        <fieldset>
          <legend>Weight queries</legend>
          <label><input type="checkbox" value="offset"> Compare a weight with a nonzero constant</label>
          <p data-base>Inputs (1) and (2) give the same answer to every homogeneous sign query. Positive rescaling preserves all answers.</p>
          <p data-case="offset" hidden>Ask whether w − 1.5 is positive. For w = 1 the answer is no; for w = 2 it is yes. This separates these inputs without recovering an arbitrary real weight exactly.</p>
        </fieldset>
        <fieldset>
          <legend>Geometry queries</legend>
          <label><input type="checkbox" value="fifth"> Allow a polynomial test on five labels</label>
          <p data-base>Four labels cover at most one limiting triple. The draft also allows affine tests on all coordinates.</p>
          <p data-case="fifth" hidden>Labels −2, −1, 0, 1, 2 cover two zero-sum triples. Four points in general position already determine a projective frame, so the fifth cannot move freely.</p>
          <a href="research.html#step-geometry-local">Local test argument</a>
        </fieldset>
      </div>
      <p id="model-result" role="status"></p>
      <p class="share"><a id="model-link">Link to these settings</a></p>
    </section>
    <section>
      <h2 data-n="4"><a href="explore.html">From 3SUM to convex enclosure</a></h2>
      <p>Choose three integers. When do their points on a cubic lie on a single line? Change the input and see which penalties the triangle picks up.</p>
      <p class="links"><a href="explore.html">Run the experiment</a><a href="notes/3sum.html">Read the proof</a></p>
    </section>
    <section id="assumptions">
      <h2 data-n="5">Test an assumption</h2>
      <article id="spacing-example">
        <h3>Label spacing</h3>
        <p>Place rewards on the cubic at 0, t and 2t. The chord passes 3t³ above the middle reward. The triangle includes its upper guard when that gap reaches ¼.</p>
        $spacing
      </article>
      <article id="ratio-example">
        <h3>Approximation guarantee</h3>
        <p>At ρ = ⅔, a score of 2 fits both optima. Above ⅔, an optimum of 3 forces an integer score of 3.</p>
        $ratio
      </article>
    </section>
