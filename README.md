# Research notebook and proof archive

[Read the notebook](https://rezadalman.github.io/) · [Proof dependencies](https://rezadalman.github.io/research.html#models) · [Verification scope](https://rezadalman.github.io/checks.html) · [CI runs](https://github.com/rezadalman/rezadalman.github.io/actions/workflows/verify.yml)

See [Claims and evidence](PROOFS.md) for individual proof steps and checks.
Open a title for the typeset argument or **Source** for the editable Markdown.
Python checks test finite examples. A Lean link identifies a machine-checked
statement; see [Verification](#verification) for its scope. Research status
does not imply peer review.

<!-- proofs:start -->
| Proof | Status | Files |
|---|---|---|
| [A 3SUM reduction for signed convex enclosure](https://rezadalman.github.io/notes/3sum.html) | Graduate research | [Source](site/notes/3sum.md) · [Python](verification/gadget.py) · [Lean](verification/CubicGap.lean) |
| [3SUM hardness of approximating signed convex enclosure](https://rezadalman.github.io/notes/approximation.html) | Graduate research | [Source](site/notes/approximation.md) · [Python](verification/approximation.py) |
| [A max-plus circuit lower bound for signed convex enclosure](https://rezadalman.github.io/notes/circuits.html) | Unreviewed draft | [Source](site/notes/circuits.md) · [Python](verification/circuits.py) |
| [Signed convex enclosure via max-plus matrix multiplication](https://rezadalman.github.io/notes/algorithm.html) | Unreviewed draft | [Source](site/notes/algorithm.md) · [Python](verification/algorithm.py) |
| [Weight query complexity of signed convex enclosure](https://rezadalman.github.io/notes/weights.html) | Unreviewed draft | [Source](site/notes/weights.md) · [Python](verification/weights.py) |
| [A geometric query lower bound for signed convex enclosure](https://rezadalman.github.io/notes/geometry.html) | Unreviewed draft | [Source](site/notes/geometry.md) · [Python](verification/geometry.py) |
| [Maximum-weight triangles with a blocker budget](https://rezadalman.github.io/notes/empty-triangles.html) | Unreviewed draft | [Source](site/notes/empty-triangles.md) · [Python](verification/empty-triangles.py) |
<!-- proofs:end -->

The [bibliography](site/bibliography.yml) maps citation keys to papers.
To cite a result, give Reza Dalman, the note title, revision date, status,
and [claim ID](PROOFS.md). Open **Source** and press **y** on GitHub
to get a permanent link to that commit. For the archive use [CITATION.cff](CITATION.cff).

The site publishes static pages from this repository. GitHub Pages also serves
source files. Keep only public material here.

## Build

Use Python 3.11+ with the packages in `requirements.txt` and Node.js 20+.
Node checks formulas with the same vendored KaTeX used in the browser.

```sh
python3 -m pip install -r requirements.txt
python3 build.py
python3 build.py --check
python3 -m http.server --bind 127.0.0.1
```

`build.py` validates pages before writing HTML and `sitemap.xml`. `--check`
validates without writing and fails on stale output. Commit source and
generated files together. The build does not fetch external references.

## Publication boundary

The research editions in `site/notes/` and their bibliography are
published snapshots. Edit those editions in the research workspace and
export by note ID. Keep the public checkout independently buildable: the
generator reads only this repository. Layouts, experiments, technique
descriptions and rendering belong here. The build regenerates the table
above. For each note it links `verification/<id>.py` when present.
The 3SUM note has a separate public check in `verification/gadget.py`.
Keep published `note#step` IDs stable. Map Python checks and Lean theorem
names in `site/evidence.yml`; the build generates `PROOFS.md` and the dashboard.

## Verification

```sh
for check in verification/*.py; do python3 -I "$check" || exit 1; done
lean -DwarningAsError=true verification/CubicGap.lean
```

Elan reads the pinned `lean-toolchain`. The Lean proof uses only `Std`.
`CubicGap.signed_enclosure` proves the output size, arithmetic count and
exact optimum. `CubicGap.polygon_optimum` specializes the upper bound to
finite intersections of closed integer half-planes and gives four attaining
walls. Heights are scaled by eight. The arithmetic count excludes memory
operations and bit complexity.

The gadget check enumerates reward subsets of size at least two: any smaller
hull scores at most one, and two adjacent rewards attain at least two.
Heights are multiplied by four, so all boundary tests use exact integers.

`site/checks.json` records finite runs for particular Markdown editions.
The dashboard suppresses summaries if the edition hash changes. Run hashes
identify records; they do not prove that the private checks passed.

`.github/workflows/verify.yml` checks the site build, Python experiments and
Lean proof on pushes and pull requests.

## Note format

Each `site/notes/<id>.md` uses a stable lowercase slug, unused positive
number and an ISO revision date. Example `site/notes/threshold.md`:

```markdown
---
id: threshold
number: 7
title: An integer threshold
project: signed-convex-enclosure
type: research-note
status: unreviewed
revised: 2026-12-18
topics: [approximation]
techniques: [gap-constructions]
summary: A strict guarantee can separate two adjacent integer scores.
depends: [3sum]
---

## Observation {#rounding}

When the [gap theorem](3sum.html#statement) gives optimum $3$,
an integer score $s$ satisfying

$$
s > 2
$$

is at least $3$.
```

Run `python3 build.py`. The note appears at `/notes/threshold.html`, in the
project table, notes and revision indexes, topics, techniques, backlinks and
sitemap. Update `revised` when editing the argument. Existing URLs use the
filename, not the title.

- Use `graduate-research` for graduate results and `unreviewed` for working
  drafts. Explain checks, limitations and assistance in the note itself.
- `techniques`, `depends` (prerequisites), `related` (comparisons), `kind`,
  `formula` (TeX without delimiters), `statement` (short table summary),
  and `experiment` (site-relative path) are optional. `featured` and
  `highlight` supply the link text and homepage blurb for selected results.
- Use Markdown links to published `.html` paths. Add `{#slug}` at the end of
  a heading or paragraph for a permanent anchor. Raw HTML is disabled.
- For a reference, use `[@enclosure]` or `[Theorem 3.3](cite:enclosure)`.
  New keys in `site/bibliography.yml` need a `title`; `url` is required for
  custom link text. The research bibliography lists citing notes.
- Optional `proof` metadata contains `group`, `name`, `scope` and `steps`.
  See `site/notes/approximation.md`. Each level is a list of steps with
  `target`, `label` and `explanation`. A target is a local anchor or
  `other-note#anchor`, which adds a prerequisite. By default all adjacent
  levels connect. Explicit `edges` list `parent:child` pairs instead.

Shared templates live in `site/*.inc` and `site/page.tpl`. `publishing.py`
handles Markdown, metadata and indexes; `build.py` assembles pages and proof
graphs; `validate.py` checks local links, anchors, assets and math syntax.

Keep research questions in the private workspace. All note metadata is public.

## Lab

`notebook.js` edits up to 14 integer sites and searches all reward subsets.
`chains.js` solves the same instances by two slope sweeps. It uses Cartesian
coordinates `(321*x - y, -y)` on the 520 × 320 screen grid, so equal x values
are ordered consistently and integer cross products stay exact. The trace
stores improving updates for the winning start. It illustrates the direct
sweep, not a subcubic matrix product implementation.

The share links carry experiment inputs in the URL. `points` is a semicolon-
separated list of `x,y,weight` triples; `step` selects a zero-based update
or the result at the trace length. `allow` records model switches. The 3SUM
page uses `set` and `triple`; Lab demos in `demos.js` use `spacing` and `ratio` ticks.
