function solveChains(points) {
  // Shear Cartesian x by y/321 to break vertical ties on the integer pixel grid.
  const sites = points.map(p => ({ p, x: 321 * p.x - p.y, y: -p.y }))
    .sort((a, b) => a.x - b.x);
  const edges = [];
  for (let a = 0; a < sites.length; a++) {
    for (let b = a + 1; b < sites.length; b++) {
      const dx = sites[b].x - sites[a].x, dy = sites[b].y - sites[a].y;
      const charges = { lower: [], upper: [] };
      for (let k = a + 1; k <= b; k++) {
        const side = dx * (sites[k].y - sites[a].y) - dy * (sites[k].x - sites[a].x);
        if (side >= 0) charges.lower.push(k);
        if (side > 0) charges.upper.push(k);
      }
      const sum = indices => indices.reduce((total, k) => total + sites[k].p.w, 0);
      edges.push({ a, b, dx, dy, charges, lower: sum(charges.lower), upper: -sum(charges.upper) });
    }
  }
  const compare = (e, f) => e.dy * f.dx - f.dy * e.dx;
  const groups = [];
  for (const edge of edges.sort(compare)) {
    if (!groups.length || compare(groups.at(-1)[0], edge)) groups.push([]);
    groups.at(-1).push(edge);
  }
  const reverse = groups.slice().reverse();
  let offers = 0;
  function sweep(start, order, side, trace) {
    const best = [];
    best[start] = { score: 0, end: start };
    for (const group of order) {
      const pending = new Map();
      for (const edge of group) {
        const { a, b } = edge;
        if (!best[a]) continue;
        offers++;
        const score = best[a].score + edge[side];
        const old = pending.get(b) || best[b];
        if (!old || score > old.score) {
          pending.set(b, { score, end: b, prev: best[a], edge, side });
        }
      }
      // Commit a slope class together so equal slopes cannot extend each other.
      for (const [b, chain] of pending) {
        best[b] = chain;
        trace.push(chain);
      }
    }
    return best;
  }

  let winner = { score: 0, trace: [] };
  for (let s = 0; s < sites.length; s++) {
    const trace = [];
    const low = sweep(s, groups, 'lower', trace);
    const high = sweep(s, reverse, 'upper', trace);
    for (let t = s; t < sites.length; t++) {
      const score = sites[s].p.w + low[t].score + high[t].score;
      if (score > winner.score) {
        winner = { score, s, t, low: low[t], high: high[t], trace };
      }
    }
  }
  return { ...winner, sites, offers, slopes: groups.length };
}
