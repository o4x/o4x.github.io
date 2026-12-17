for (const el of document.querySelectorAll('[data-tex]')) {
  window.katex?.render(el.dataset.tex, el, { throwOnError: false });
}

const svg = document.querySelector('figure svg');
const penalty = document.querySelector('#penalty');
const start = [[40, 160], [130, 40], [260, 160], [130, 110]];
const rewards = [4, 5, 7];
const pairs = [[0, 1], [1, 2], [2, 0]];
const points = start.slice();
const markers = points.map((_, i) => {
  const marker = document.createElementNS(svg.namespaceURI, 'g');
  marker.setAttribute('tabindex', '0');
  marker.setAttribute('fill', 'currentColor');
  marker.innerHTML = '<circle class="hit" r="5"/>' + (i === 3
    ? '<rect x="-7" y="-2.5" width="14" height="5" rx="1"/>'
    : '<circle r="5"/>') + '<text text-anchor="middle" y="-10"></text>';
  svg.append(marker);
  return marker;
});

function turn([x, y], [u, v], [a, b]) {
  return (u-x)*(b-y) - (v-y)*(a-x);
}

function onSegment(a, b, q) {
  return turn(a, b, q) === 0 && q.every((x, i) => (x-a[i])*(x-b[i]) <= 0);
}

function optimum() {
  const [a, b, c, q] = points;
  const orientation = Math.sign(turn(a, b, c));
  const forcesPenalty = orientation
    ? pairs.every(([i, j]) => orientation * turn(points[i], points[j], q) >= 0)
    : pairs.some(([i, j]) => onSegment(points[i], points[j], q));
  let score = 16 - (forcesPenalty ? penalty.valueAsNumber : 0);
  let hull = [a, b, c];
  // Every single reward is beaten by at least one penalty-free pair.
  for (const [i, j] of pairs) {
    const value = rewards[i] + rewards[j];
    if (value > score && !onSegment(points[i], points[j], q)) {
      score = value;
      hull = [points[i], points[j]];
    }
  }
  return { score, hull };
}

function draw() {
  const { score, hull } = optimum();
  document.querySelector('#outline').setAttribute('points', points.slice(0, 3).join(' '));
  document.querySelector('#region').setAttribute('points', hull.join(' '));
  document.querySelector('output').value = `OPT = ${score}`;
  markers.forEach((marker, i) => {
    const [x, y] = points[i];
    const label = i === 3 ? `−${penalty.value}` : `+${rewards[i]}`;
    marker.setAttribute('transform', `translate(${x} ${y})`);
    marker.setAttribute('aria-label', `Weight ${label} at ${x}, ${y}. Move with arrow keys.`);
    marker.querySelector('text').textContent = label;
    marker.style.color = i === 3 ? 'var(--red)' : 'var(--blue)';
  });
}

function move(i, x, y) {
  x = Math.max(15, Math.min(285, Math.round(x)));
  y = Math.max(25, Math.min(195, Math.round(y)));
  if (points.some(([u, v], j) => i !== j && Math.hypot(u-x, v-y) < 26)) return;
  points[i] = [x, y];
  draw();
}

markers.forEach((marker, i) => {
  marker.addEventListener('pointerdown', event => {
    marker.setPointerCapture(event.pointerId);
  });
  marker.addEventListener('pointermove', event => {
    if (!marker.hasPointerCapture(event.pointerId)) return;
    const cursor = new DOMPoint(event.clientX, event.clientY).matrixTransform(svg.getScreenCTM().inverse());
    move(i, cursor.x, cursor.y);
  });
  marker.addEventListener('keydown', event => {
    const delta = { ArrowUp:[0,-1], ArrowDown:[0,1], ArrowRight:[1,0], ArrowLeft:[-1,0] }[event.key];
    if (!delta) return;
    event.preventDefault();
    const step = event.shiftKey ? 10 : 1;
    move(i, points[i][0] + step*delta[0], points[i][1] + step*delta[1]);
  });
});

penalty.addEventListener('input', draw);
document.querySelector('#reset').addEventListener('click', () => {
  penalty.value = penalty.defaultValue;
  points.splice(0, points.length, ...start);
  draw();
});
draw();
