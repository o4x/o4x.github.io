# Research notebook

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

The six research editions in `site/notes/` and their bibliography are
published snapshots. Edit those editions in the research workspace and
export by note ID. Keep the public checkout independently buildable: the
generator reads only this repository. Layouts, experiments, technique
descriptions and rendering belong here. Only explicitly exported standalone
checks belong in `verification/`.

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

## Link a question to a proof

Add a `questions` list to the note metadata. For example, in the 3SUM note:

```yaml
questions:
  - id: rational-scaling
    title: What does clearing denominators cost?
    kind: research
    step: gap
    technique: collinearity
    assumption: The reduction counts arithmetic operations.
    example: Rational labels can have pairwise coprime denominators.
    conclusion: How many bits does the common denominator require?
    related: [guard-clearance]
```

`kind` is `research`, `counterexample`, or `resolved`. Research questions
describe notebook interests, not claims about the literature. Use a local
proof target for `step` and a technique from the same note. `related` is
optional and symmetric; list each pair once. The ID is the permanent fragment
on `questions.html`, so keep it when recording a resolution. `questions.py`
generates the directory and cross-links. Optional `site/demo-<id>.inc`
fragments and `questions.js` supply interactive examples; keep the written
argument usable on its own. Add technique descriptions to `site/techniques.yml`.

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
page uses `set` and `triple`; question demos use `spacing` and `ratio` ticks.
