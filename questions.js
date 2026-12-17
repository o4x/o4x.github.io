function bindDemo(id, update) {
  const demo = document.getElementById(id);
  if (!demo) return;
  const slider = demo.querySelector('input');
  const row = document.createElement('p');
  row.className = 'share';
  const link = document.createElement('a');
  link.textContent = 'Link to this setting';
  row.append(link);
  demo.after(row);
  const saved = new URLSearchParams(location.search).get(slider.id);
  if (saved && /^\d+$/.test(saved) && +saved >= +slider.min && +saved <= +slider.max) slider.value = saved;
  const render = () => {
    const value = update(demo, slider.valueAsNumber);
    slider.setAttribute('aria-valuetext', value);
    demo.querySelector('output').value = value;
    experimentLink(link, { [slider.id]: slider.value }, demo.closest('article').id);
  };
  slider.addEventListener('input', render);
  render();
  demo.hidden = false;
}

bindDemo('clearance-demo', (demo, tick) => {
  const t = tick / 16;
  const gap = 3 * t ** 3;
  const caught = gap >= 1 / 4;
  const points = [...demo.querySelectorAll('.sites g')].map((site, i) => {
    const x = 32 + 178 * i;
    const y = 205 - 150 * (i * t) ** 3;
    site.setAttribute('transform', `translate(${x} ${y})`);
    if (i === 1) demo.querySelector('.gap').setAttribute('d', `M${x} ${y}v${-150 * gap}`);
    return `${x},${y}`;
  });
  demo.querySelector('polygon').setAttribute('points', points.join(' '));
  demo.querySelector('#clearance-result').textContent =
    `Gap 3t³ = ${gap} ${caught ? '≥' : '<'} ¼. ` +
    (caught ? 'The upper middle guard is inside. Score: 2.'
            : 'No guard is inside. Score: 3 despite the positive sum.');
  return String(t);
});

bindDemo('ratio-demo', (demo, tick) => {
  const allowed = [3, 2].map((opt, i) => {
    const row = demo.querySelectorAll('.score-set')[i];
    const scores = [];
    for (let score = 1; score <= 3; score++) {
      const valid = score <= opt && score * 300 >= tick * opt;
      row.children[score].classList.toggle('allowed', valid);
      row.children[score].textContent = valid ? score : '–';
      if (valid) scores.push(score);
    }
    return scores;
  });
  const overlap = allowed[0].filter(score => allowed[1].includes(score));
  demo.querySelector('#ratio-result').textContent = overlap.length
    ? `Score ${overlap.join(', ')} fits both cases. The score alone cannot decide.`
    : 'Only a yes-instance can score 3, and every yes-instance must do so.';
  return tick === 200 ? '⅔' : `${tick}/300`;
});
