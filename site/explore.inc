    <header>
      <div class="label">Interactive reduction</div>
      <h1>From 3SUM to convex enclosure</h1>
      <p>Can three distinct integers sum to zero? Put a reward (+1, blue dot) at each
        (<i>x</i>, <i>x</i>³) and a guard (−1, red dash) a quarter unit above and below it.
        Try to enclose three rewards in a convex polygon without taking a guard.</p>
    </header>
    <noscript>Enable JavaScript to explore the triples.</noscript>
    <form>
      <label for="numbers">Integers</label>
      <input id="numbers" value="-3, -1, 0, 1, 2, 4" aria-describedby="hint error" autocomplete="off" spellcheck="false">
      <button class="apply">Apply</button>
      <div id="hint">3–10 distinct integers from −12 to 12, separated by commas or spaces.</div>
      <div id="error" role="alert"></div>
      <div class="examples">Examples:
        <button type="button" id="reset">Zero sum</button>
        <button type="button" id="negative">No zero sum</button>
      </div>
    </form>
    <section aria-label="Explore triples">
      <div class="controls">
        <label for="triple">Triple</label>
        <button id="prev" aria-label="Previous triple">←</button>
        <select id="triple"></select>
        <button id="next" aria-label="Next triple">→</button>
        <button id="find">Find a zero sum</button>
      </div>
      <div class="diagrams">
        <figure>
          <svg id="plot" role="img" aria-label="Cubic curve and convex hull of the selected rewards"></svg>
          <figcaption>Labels give <i>x</i>. Guards can overlap rewards at this scale.</figcaption>
        </figure>
        <figure>
          <svg id="detail" viewBox="0 0 230 240" role="img" aria-label="Vertical slice of the hull at the middle reward"></svg>
          <figcaption>Close-up · blue marks the hull.</figcaption>
        </figure>
      </div>
      <div aria-live="polite" aria-atomic="true">
        <h2 id="sum"></h2>
        <p id="reason"></p>
        <div class="scores"><span id="score"></span><strong id="opt"></strong></div>
      </div>
      <p class="share"><a id="triple-link">Link to this triple</a></p>
    </section>
    <details>
      <summary>Why does the sum decide which guard is caught?</summary>
      <p>Write the triple as <i>a</i> &lt; <i>b</i> &lt; <i>c</i>. At <i>b</i>, the height of the chord from the first reward to the last, minus <i>b</i>³, is</p>
      <p class="formula">(<i>b</i> − <i>a</i>)(<i>c</i> − <i>b</i>)(<i>a</i> + <i>b</i> + <i>c</i>).</p>
      <p>The first two factors are positive integers. A nonzero sum puts the chord at least one unit above or below the middle reward. Convexity forces the whole vertical segment between them into the polygon, including the guard on that side.</p>
      <p>For a zero sum the three rewards lie on one line. At every other input integer between the endpoints, the chord misses the reward by at least one unit, so it misses both guards too. A sufficiently thin polygon around the segment scores 3.</p>
    </details>
    <footer>Why can’t a larger polygon score more? <a href="notes/3sum.html">See the full reduction →</a></footer>
