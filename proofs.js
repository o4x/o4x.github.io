const map = document.querySelector('#proofs');
const choices = [...map.querySelectorAll('.branches a')];
const panels = [...map.querySelectorAll('article')];
const ns = 'http://www.w3.org/2000/svg';
const arrows = document.createElementNS(ns, 'svg');
arrows.setAttribute('aria-hidden', 'true');
arrows.innerHTML = `<defs><marker id="tip" markerWidth="7" markerHeight="7"
  refX="7" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="currentColor"/></marker></defs>`;
const paths = document.createElementNS(ns, 'g');
arrows.append(paths);

function draw() {
  const graph = arrows.parentElement;
  const bounds = graph.getBoundingClientRect();
  const boxes = new Map();
  paths.replaceChildren();
  for (const step of graph.querySelectorAll('details')) {
    const box = step.getBoundingClientRect();
    const x = box.left + box.width / 2 - bounds.left;
    const y = box.top - bounds.top - 3;
    boxes.set(step.dataset.key, [x, box.bottom - bounds.top]);
    for (const parent of step.dataset.from.split(' ').filter(Boolean)) {
      const [start, top] = boxes.get(parent);
      const middle = top + (y - top) * .4;
      const radius = Math.min(7, Math.abs(x - start) / 2);
      const dx = Math.sign(x - start) * radius;
      const path = document.createElementNS(ns, 'path');
      const bend = radius ? `V${middle - radius} q0,${radius} ${dx},${radius}
        H${x - dx} q${dx},0 ${dx},${radius}` : '';
      path.setAttribute('d', `M${start},${top} ${bend} V${y}`);
      path.setAttribute('marker-end', 'url(#tip)');
      paths.append(path);
    }
  }
}

const observer = new ResizeObserver(draw);
function select(choice) {
  observer.disconnect();
  for (const link of choices) {
    if (link === choice) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
  for (const panel of panels) panel.hidden = '#' + panel.id !== choice.hash;
  const graph = map.querySelector('article:not([hidden]) .graph');
  graph.prepend(arrows);
  observer.observe(graph);
  for (const node of graph.querySelectorAll('details')) observer.observe(node);
  draw();
}

function current() {
  const target = document.getElementById(location.hash.slice(1));
  const article = target?.closest('#proofs article');
  return choices.find(link => link.hash === '#' + article?.id);
}

function restore() {
  select(current() || choices[0]);
  const step = document.getElementById(location.hash.slice(1));
  if (step?.matches('.graph details')) {
    step.open = true;
    step.scrollIntoView({ block: 'center' });
  }
}

map.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#proof-"]');
  if (!link || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  if (location.hash !== link.hash) history.pushState(null, '', link.hash);
  const choice = current();
  select(choice);
  if (link !== choice) {
    choice.focus({ preventScroll: true });
    map.scrollIntoView();
  }
});
window.addEventListener('hashchange', () => {
  if (current() || !location.hash || location.hash === '#models') restore();
});
restore();
