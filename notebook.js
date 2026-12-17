for (const el of document.querySelectorAll('[data-tex]')) {
  window.katex?.render(el.dataset.tex, el, { throwOnError: false });
}

const svg = document.querySelector('#enclosure svg');
const layer = svg.querySelector('#points');
const weight = document.querySelector('#weight');
const weightValue = document.querySelector('#weight-value');
const remove = document.querySelector('#remove');
const byId = id => document.getElementById(id);
const W = 520, H = 320, MAX = 14, GAP = 30;
const presets = {
  start: [[70, 250, 4], [150, 70, 6], [300, 42, 3], [450, 104, 5], [462, 262, 4], [262, 196, 2],
    [120, 168, 1], [228, 124, -4], [400, 190, -5], [300, 248, -7], [110, 110, -6]],
  trap: [[80, 260, 4], [260, 60, 5], [440, 260, 7], [260, 190, -3]],
};
let points = [], selected = null;

const sign = w => w > 0 ? `+${w}` : w < 0 ? `−${-w}` : '0';

function turn(a, b, c) {
  return (b.x-a.x)*(c.y-a.y) - (b.y-a.y)*(c.x-a.x);
}

function hullOf(set) {
  const sorted = set.slice().sort((a, b) => a.x - b.x || a.y - b.y);
  if (sorted.length < 3) return sorted;
  const half = list => {
    const chain = [];
    for (const p of list) {
      while (chain.length >= 2 && turn(chain.at(-2), chain.at(-1), p) <= 0) chain.pop();
      chain.push(p);
    }
    chain.pop();
    return chain;
  };
  return [...half(sorted), ...half(sorted.reverse())];
}

function contains(hull, q) {
  if (hull.length === 1) return hull[0] === q;
  if (hull.length === 2) {
    const [a, b] = hull;
    return turn(a, b, q) === 0 && (q.x-a.x)*(q.x-b.x) <= 0 && (q.y-a.y)*(q.y-b.y) <= 0;
  }
  return hull.every((p, i) => turn(p, hull[(i+1) % hull.length], q) >= 0);
}

function area(hull) {
  return Math.abs(hull.reduce((sum, p, i) => {
    const q = hull[(i+1) % hull.length];
    return sum + p.x*q.y - q.x*p.y;
  }, 0)) / 2;
}

function evaluate(hull) {
  const inside = points.filter(p => hull.length && contains(hull, p));
  return { hull, inside, score: inside.reduce((sum, p) => sum + p.w, 0), area: area(hull) };
}

function solve() {
  const rewards = points.filter(p => p.w > 0);
  let best = evaluate([]);
  for (let mask = 1; mask < 1 << rewards.length; mask++) {
    const option = evaluate(hullOf(rewards.filter((_, i) => mask >> i & 1)));
    if (option.score > best.score || option.score === best.score && best.hull.length && option.area < best.area) {
      best = option;
    }
  }
  return { best, naive: evaluate(hullOf(rewards)), rewards: rewards.length };
}

function pathOf(hull) {
  if (!hull.length) return '';
  const d = hull.map((p, i) => `${i ? 'L' : 'M'}${p.x} ${p.y}`).join(' ');
  return hull.length === 1 ? `${d} h0` : hull.length === 2 ? d : `${d} Z`;
}

function ledger({ inside, score }) {
  if (!inside.length) return 'nothing worth enclosing = 0';
  const terms = inside.map(p => p.w).filter(Boolean).sort((a, b) => b - a).map(sign).join(' ');
  return `${terms} = ${sign(score)}`;
}

function draw() {
  const { best, naive, rewards } = solve();
  const inside = new Set(best.inside);
  byId('region').setAttribute('d', pathOf(best.hull));
  byId('halo').setAttribute('d', pathOf(best.hull));
  byId('naive').setAttribute('d', naive.hull.length > 2 ? pathOf(naive.hull) : '');
  byId('opt').textContent = `OPT = ${ledger(best)}`;
  byId('naive-score').textContent = naive.hull.length
    ? `${ledger(naive)}${naive.score < best.score ? `, ${best.score - naive.score} short` : ''}`
    : '—';
  byId('search').textContent = `2^${rewards} = ${2 ** rewards} reward subsets checked`;

  for (const p of points) {
    const size = 3.5 + Math.abs(p.w) * .55;
    const mark = p.w > 0
      ? `<circle class="mark" r="${size}"/>`
      : `<rect class="mark" x="${-size - 3}" y="-2.5" width="${2*size + 6}" height="5" rx="1"/>`;
    p.el.innerHTML = `<circle class="hit" r="16"/>`
      + (p.w < 0 && inside.has(p) ? '<circle class="caught" r="15"/>' : '')
      + (p === selected ? '<circle class="ring" r="19"/>' : '')
      + mark + `<text text-anchor="middle" y="${-size - 8}">${sign(p.w)}</text>`;
    p.el.setAttribute('transform', `translate(${p.x} ${p.y})`);
    p.el.setAttribute('class', `${p.w > 0 ? 'reward' : p.w < 0 ? 'penalty' : 'neutral'}${inside.has(p) ? ' in' : ' out'}`);
    p.el.setAttribute('aria-label', `Weight ${sign(p.w)} at ${p.x}, ${p.y}, ${inside.has(p) ? 'inside' : 'outside'} the optimal hull.`);
  }

  weight.disabled = remove.disabled = !selected;
  weight.value = selected ? selected.w : 0;
  weightValue.value = selected ? sign(selected.w) : '—';
}

function free(x, y, except) {
  return points.every(p => p === except || Math.hypot(p.x - x, p.y - y) >= GAP);
}

function add(x, y, w) {
  const el = document.createElementNS(svg.namespaceURI, 'g');
  el.setAttribute('tabindex', '0');
  const p = { x, y, w, el };
  el.addEventListener('pointerdown', event => {
    event.stopPropagation();
    el.setPointerCapture(event.pointerId);
    select(p);
  });
  el.addEventListener('pointermove', event => {
    if (!el.hasPointerCapture(event.pointerId)) return;
    const cursor = toSvg(event);
    move(p, cursor.x, cursor.y);
  });
  el.addEventListener('focus', () => selected !== p && select(p));
  el.addEventListener('keydown', event => {
    const delta = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowRight: [1, 0], ArrowLeft: [-1, 0] }[event.key];
    if (delta) {
      const step = event.shiftKey ? 10 : 1;
      move(p, p.x + step*delta[0], p.y + step*delta[1]);
    } else if (['+', '=', '-', '−'].includes(event.key)) {
      reweight(p, p.w + (['+', '='].includes(event.key) ? 1 : -1));
    } else if (['Delete', 'Backspace'].includes(event.key)) {
      drop(p);
    } else if (event.key === 'Escape') {
      el.blur();
      select(null);
    } else return;
    event.preventDefault();
  });
  layer.append(el);
  points.push(p);
  return p;
}

function select(p) {
  selected = p;
  draw();
}

function move(p, x, y) {
  x = Math.max(18, Math.min(W - 18, Math.round(x)));
  y = Math.max(30, Math.min(H - 14, Math.round(y)));
  if (!free(x, y, p)) return;
  p.x = x;
  p.y = y;
  draw();
}

function reweight(p, w) {
  p.w = Math.max(-9, Math.min(9, w));
  draw();
}

function drop(p) {
  p.el.remove();
  points = points.filter(q => q !== p);
  selected = null;
  draw();
}

function toSvg(event) {
  return new DOMPoint(event.clientX, event.clientY).matrixTransform(svg.getScreenCTM().inverse());
}

function load(list) {
  layer.replaceChildren();
  points = [];
  selected = null;
  for (const [x, y, w] of list) add(x, y, w);
  draw();
}

function random() {
  const list = [];
  for (let tries = 0; list.length < 11 && tries < 1000; tries++) {
    const x = 40 + Math.round(Math.random() * (W - 80));
    const y = 45 + Math.round(Math.random() * (H - 75));
    if (list.some(([u, v]) => Math.hypot(u - x, v - y) < GAP + 14)) continue;
    const w = 1 + Math.floor(Math.random() * 7);
    list.push([x, y, list.length < 7 ? w : -w]);
  }
  load(list);
}

svg.addEventListener('pointerdown', event => {
  if (points.length >= MAX) return;
  const cursor = toSvg(event);
  const x = Math.max(18, Math.min(W - 18, Math.round(cursor.x)));
  const y = Math.max(30, Math.min(H - 14, Math.round(cursor.y)));
  if (!free(x, y)) return;
  const p = add(x, y, event.shiftKey ? -3 : 3);
  p.el.focus({ preventScroll: true });
  select(p);
});
weight.addEventListener('input', () => selected && reweight(selected, weight.valueAsNumber));
remove.addEventListener('click', () => selected && drop(selected));
for (const button of document.querySelectorAll('[data-preset]')) {
  button.addEventListener('click', () => {
    const name = button.dataset.preset;
    name === 'random' ? random() : load(presets[name]);
  });
}
load(presets.start);
