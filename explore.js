function parseSet(raw) {
  const text = raw.trim().replaceAll('−', '-');
  if (!/^[+-]?\d+(?:(?:\s*,\s*|\s+)[+-]?\d+)*$/.test(text)) {
    throw new Error('Enter whole numbers separated by commas or spaces.');
  }
  const values = text.split(/[\s,]+/).map(Number);
  if (values.length < 3 || values.length > 10) throw new Error('Use 3 to 10 integers.');
  if (values.some(x => Math.abs(x) > 12)) throw new Error('Keep each integer between −12 and 12.');
  if (new Set(values).size !== values.length) throw new Error('Each integer must appear only once.');
  return values.sort((a, b) => a - b);
}

function triplesOf(values) {
  const triples = [];
  for (let i = 0; i < values.length - 2; i++) {
    for (let j = i + 1; j < values.length - 1; j++) {
      for (let k = j + 1; k < values.length; k++) {
        triples.push([values[i], values[j], values[k]]);
      }
    }
  }
  return triples;
}

function gap(a, x, c) {
  return (x - a) * (c - x) * (a + x + c);
}

function inspect(values, [a, b, c]) {
  let rewards = 0, guards = 0;
  for (const x of values) {
    if (x < a || x > c) continue;
    // Both slice endpoints are measured in quarter units relative to x³.
    const chord = 4 * gap(a, x, c);
    const edge = 4 * (x <= b ? gap(a, x, b) : gap(b, x, c));
    const inside = offset => Math.min(chord, edge) <= offset && offset <= Math.max(chord, edge);
    if (inside(0)) rewards++;
    if (inside(-1)) guards++;
    if (inside(1)) guards++;
  }
  return { rewards, guards, distance: gap(a, b, c) };
}

function start() {
  const byId = id => document.getElementById(id);
  const input = byId('numbers'), select = byId('triple'), find = byId('find');
  const plot = byId('plot'), detail = byId('detail');
  const format = x => String(x).replace('-', '−');
  let values, triples, witness;

  function drawPlot() {
    if (!triples || !plot.clientWidth) return;
    const triple = triples[select.selectedIndex];
    const [a, b, c] = triple;
    const w = plot.clientWidth, h = plot.clientHeight;
    const left = values[0], right = values.at(-1), span = right - left;
    const X = x => 21 + (x - left) * (w - 42) / span;
    const Y = y => 18 + (right ** 3 - y) * (h - 68) / (right ** 3 - left ** 3);
    const point = x => `${X(x)},${Y(x ** 3)}`;
    plot.setAttribute('viewBox', `0 0 ${w} ${h}`);
    // A cubic Bézier with the endpoint derivatives traces y = x³ exactly.
    const curve = `M${point(left)} C${X(left + span/3)},${Y(left ** 3 + span * left ** 2)}
      ${X(right - span/3)},${Y(right ** 3 - span * right ** 2)} ${point(right)}`;
    let drawing = `<path d="${curve}" fill="none" stroke="var(--guide)" stroke-width="1.6"/>
      <path d="M${point(a)} L${point(b)} L${point(c)} Z" fill="var(--shade)"
        stroke="var(--blue)" stroke-width="2" stroke-linejoin="round"/>
      <path d="M${X(b)} 4 V${h-40}" stroke="var(--blue)" stroke-dasharray="3 4" opacity=".55"/>
      <path d="M12 ${h-38} H${w-12}" stroke="var(--rule)"/>`;
    const crowded = (w - 42) / span < 16;
    let lastLabel = -Infinity;
    for (const x of values) {
      const selected = triple.includes(x);
      const px = X(x), py = Y(x ** 3);
      const label = px - lastLabel >= 31 ? h - 20 : h - 3;
      const showLabel = selected || !crowded;
      if (showLabel && label === h - 20) lastLabel = px;
      drawing += `<g opacity="${selected ? 1 : .55}">
        <title>(${x}, ${x ** 3}); guards at ${x ** 3 - .25} and ${x ** 3 + .25}</title>
        <path d="M${px} ${py} V${h-38}" stroke="var(--rule)" stroke-dasharray="2 4"/>
        <path d="M${px - 8} ${Y(x ** 3 + .25)} h16 M${px - 8} ${Y(x ** 3 - .25)} h16" stroke="var(--red)" stroke-width="2.5"/>
        <circle cx="${px}" cy="${py}" r="${selected ? 5 : 3.5}" fill="var(--blue)"/>
        ${showLabel ? `<text x="${px}" y="${label}" text-anchor="middle" style="fill:${selected ? 'var(--blue)' : 'var(--ink)'}">${format(x)}</text>` : ''}
      </g>`;
    }
    plot.innerHTML = drawing;
  }

  function drawDetail(b, distance) {
    const direction = Math.sign(distance);
    const tip = 130 - 94 * direction;
    detail.innerHTML = `<text x="115" y="19" text-anchor="middle">Vertical slice at x = ${format(b)}</text>
      <path d="M48 36 V224" stroke="var(--guide)"/>
      ${direction ? `<path d="M48 130 V${tip}" stroke="var(--blue)" stroke-width="5"/>
        <path d="M40 ${tip + 10 * direction} L48 ${tip} L56 ${tip + 10 * direction}" stroke="var(--blue)" stroke-width="3" fill="none"/>` : ''}
      ${[1, 0, -1].map(offset => {
        const y = 130 - offset * 54;
        const caught = offset && direction === offset;
        const label = offset ? `${offset > 0 ? 'Upper' : 'Lower'} guard` : 'Reward';
        return `<g transform="translate(48 ${y})">
          ${caught ? '<circle r="12" fill="none" stroke="var(--blue)" stroke-width="2"/>' : ''}
          ${offset
            ? '<rect x="-8" y="-3" width="16" height="6" rx="1" fill="var(--red)" stroke="var(--paper)" stroke-width="1.5"/>'
            : '<circle r="6" fill="var(--blue)" stroke="var(--paper)" stroke-width="1.5"/>'}
          <text x="24" y="-2">${label}${caught ? ' · caught' : ''}</text>
          <text x="24" y="17" style="fill:var(--muted)">y = ${format(b ** 3 + offset / 4)}</text>
        </g>`;
      }).join('')}`;
  }

  function render() {
    const triple = triples[select.selectedIndex];
    const [a, b, c] = triple;
    const { rewards, guards, distance } = inspect(values, triple);
    const sum = triple.map((x, i) => i ? `${x < 0 ? '−' : '+'} ${Math.abs(x)}` : format(x)).join(' ');
    byId('sum').textContent = `${sum} = ${format(a + b + c)} · ${distance ? 'Not collinear' : 'Collinear'}`;
    byId('reason').textContent = distance
      ? `At x = ${format(b)}, the chord is ${Math.abs(distance)} ${Math.abs(distance) === 1 ? 'unit' : 'units'} ${distance > 0 ? 'above' : 'below'} the reward. The triangle catches the ${distance > 0 ? 'upper' : 'lower'} guard, just ¼ unit away.`
      : 'The chord passes through the middle reward. A thin polygon around this segment collects all three rewards and misses every guard.';
    byId('score').textContent = `Hull: ${rewards} rewards − ${guards} guard${guards === 1 ? '' : 's'} = ${format(rewards - guards)}`;
    byId('opt').textContent = `Whole set: OPT = ${witness < 0 ? 2 : 3}`;
    experimentLink(byId('triple-link'), { set: values.join(','), triple: select.selectedIndex }, 'triple');
    drawPlot();
    drawDetail(b, distance);
  }

  function apply() {
    try {
      values = parseSet(input.value);
    } catch (error) {
      select.closest('section').hidden = true;
      byId('error').textContent = error.message;
      input.setAttribute('aria-invalid', 'true');
      input.focus();
      return;
    }
    byId('error').textContent = '';
    select.closest('section').hidden = false;
    input.removeAttribute('aria-invalid');
    input.value = values.join(', ');
    triples = triplesOf(values);
    witness = triples.findIndex(([a, b, c]) => a + b + c === 0);
    find.disabled = witness < 0;
    find.textContent = witness < 0 ? 'No zero sum' : 'Find a zero sum';
    select.replaceChildren(...triples.map(t => new Option(t.map(format).join(', '))));
    select.selectedIndex = Math.max(0, witness);
    byId('prev').disabled = byId('next').disabled = triples.length === 1;
    render();
  }

  input.form.addEventListener('submit', event => {
    event.preventDefault();
    apply();
  });
  for (const id of ['reset', 'negative']) {
    byId(id).addEventListener('click', () => {
      input.value = id === 'reset' ? input.defaultValue : '-6, -2, 1, 3, 7';
      apply();
    });
  }
  select.addEventListener('change', render);
  for (const [id, delta] of [['prev', -1], ['next', 1], ['find', 0]]) {
    byId(id).addEventListener('click', () => {
      select.selectedIndex = delta ? (select.selectedIndex + delta + triples.length) % triples.length : witness;
      render();
    });
  }
  const params = new URLSearchParams(location.search);
  if (params.has('set')) input.value = params.get('set');
  apply();
  const index = Number(params.get('triple'));
  if (triples && params.has('triple') && Number.isInteger(index) && index >= 0 && index < triples.length) {
    select.selectedIndex = index;
    render();
  }
  new ResizeObserver(drawPlot).observe(plot);
}

if (typeof document !== 'undefined') start();
