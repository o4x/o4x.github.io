<p class="eyebrow">Research · Computational geometry</p>
    <h1>Signed convex enclosure</h1>
    <p>Given weighted points in the plane, choose a convex polygon that maximizes the total weight inside it or on its boundary.</p>
    <p>If every weight is positive, take the hull of all the points. With negative weights, taking one more reward can force a costly penalty into the hull. <a href="lab.html#enclosure">Try the trap preset</a> and change the penalty from −3 to −5. The triangle now scores 11, while the two largest rewards alone score 12.</p>
    <section>
      <h2 data-n="1">Why 3SUM enters the picture</h2>
      <p>Place each integer <i>x</i> at (<i>x</i>, <i>x</i>³). Three distinct points lie on one line exactly when their labels sum to zero. The <a href="notes/3sum.html">reduction</a> adds penalties just above and below each reward so that this algebraic property determines the optimum.</p>
      <p>On a yes-instance, the optimum is 3. A feasible score strictly above two thirds of 3 must be at least 3 because the scores are integers. On a no-instance the optimum is 2. At exactly two thirds, a score of 2 would fit either case. That is where the <a href="notes/approximation.html">approximation argument</a> stops.</p>
    </section>
    <section id="models">
      <h2 data-n="2">What does the algorithm pay for?</h2>
      <p>Select a setting to see what the algorithm can do. Follow the arrows from prerequisites to conclusions and expand any step to find its proof.</p>
      $proofs
      <h3 id="comparison">Statements by project</h3>
      $comparison
      <h3>Why the bounds can coexist</h3>
      <p>A circuit counts maximum gates. A matrix product routine may branch or subtract computed values, operations outside that circuit model. And a query bound counts questions, leaving the work of choosing the next question uncharged.</p>
    </section>
    <section id="questions">
      <h2 data-n="3">Research questions</h2>
      $questions
      <p class="links"><a href="questions.html">Counterexamples and answers</a></p>
      <p class="label">Questions guiding this notebook; no claim of open status in the literature.</p>
    </section>
    <section id="references">
      <h2>References</h2>
      $references
    </section>
