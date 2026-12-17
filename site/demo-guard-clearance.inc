<div class="experiment" id="clearance-demo" hidden>
  <div class="demo-control">
    <label for="spacing">Label spacing t</label>
    <input id="spacing" type="range" min="1" max="8" value="4">
    <output for="spacing" id="spacing-value"></output>
  </div>
  <svg viewBox="0 0 420 268" role="img" aria-label="Reward triangle with vertical guards. Horizontal axis rescaled to fit the three labels.">
    <polygon fill="var(--shade)" stroke="var(--blue)" stroke-width="1.5"/>
    <path class="gap" stroke="var(--blue)" stroke-dasharray="3 3"/>
    <g class="sites" fill="var(--blue)">
      <g><circle r="5"/><path d="M-8 -37.5h16 M-8 37.5h16"/></g>
      <g><circle r="5"/><path d="M-8 -37.5h16 M-8 37.5h16"/></g>
      <g><circle r="5"/><path d="M-8 -37.5h16 M-8 37.5h16"/></g>
    </g>
    <g text-anchor="middle" fill="currentColor">
      <text x="32" y="263">0</text><text x="210" y="263">t</text><text x="388" y="263">2t</text>
    </g>
  </svg>
  <p class="label">Dots: rewards · Dashes: guards · Horizontal axis rescaled</p>
  <p id="clearance-result" aria-live="polite"></p>
</div>
