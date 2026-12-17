<div class="experiment" id="ratio-demo" hidden>
  <div class="demo-control">
    <label for="ratio">Approximation ratio ρ</label>
    <input id="ratio" type="range" min="150" max="300" value="200">
    <output for="ratio" id="ratio-value"></output>
  </div>
  <p class="label">Integer scores allowed by the guarantee</p>
  <div class="score-set"><span>Yes · OPT = 3</span><span>1</span><span>2</span><span>3</span></div>
  <div class="score-set"><span>No · OPT = 2</span><span>1</span><span>2</span><span>3</span></div>
  <p id="ratio-result" aria-live="polite"></p>
</div>
