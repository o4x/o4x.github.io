from pathlib import Path
from html import escape
from hashlib import sha256
import argparse
import json
import re
from string import Template
from publishing import (REPO, STATUS, dependencies, load_notes, note_page, notes_index,
                        claim_index, checker_path, references, related_reading, research_index)
from validate import validate

root = Path(__file__).resolve().parent
site = root / "site"
layout = Template((site / "page.tpl").read_text())
base = "https://rezadalman.github.io/"
author = "Reza Dalman"
menu = {"index": ("home", "⌂"), "research": ("research", "∑"),
        "notes": ("notes", "§"), "lab": ("lab", "∇"), "checks": ("checks", "✓"), "about": ("about", "i")}
parser = argparse.ArgumentParser()
parser.add_argument("--check", action="store_true", help="Validate and compare output without writing")
args = parser.parse_args()
notes = load_notes()
graph = dependencies(notes)
bodies = {page: (site / f"{page}.inc").read_text().strip() for page in [*menu, "explore"]}
for page in ("index", "about"):
    bodies[page] = bodies[page].replace("$author", escape(author))
bodies.update({f"notes/{slug}": note_page(note, author) for slug, note in notes.items()})
titles = {page: re.search(r"<h1\b[^>]*>(.*?)</h1>", body)[1] for page, body in bodies.items()}
proofs = {slug: n["proof"] for slug, n in notes.items() if n.get("proof")}


def proof_map():
    groups = {}
    panels = []
    for slug, model in proofs.items():
        name = escape(model["name"])
        groups.setdefault(model["group"], []).append(f'<a href="#proof-{slug}">{name}</a>')
        status = STATUS[notes[slug]["status"]]
        rows = []
        previous = []
        edges = model.get("edges")
        labels = {}
        connections = set()
        for level in model["steps"]:
            nodes = []
            for step in level:
                label, explanation, target = step["label"], step["explanation"], step["target"]
                source, _, anchor = target.rpartition("#")
                source = source or slug
                if not re.fullmatch(r"[a-z0-9-]+", anchor):
                    raise ValueError(f"{slug}: invalid proof anchor {anchor}")
                if f'id="{anchor}"' not in bodies[f"notes/{source}"]:
                    raise ValueError(f"Missing proof target: {source}#{anchor}")
                parents = previous if edges is None else [
                    key for key in previous if f"{key}:{target}" in edges]
                if target in labels:
                    raise ValueError(f"Duplicate proof step: {slug}/{target}")
                labels[target] = label
                connections.update(f"{key}:{target}" for key in parents)
                requires = ""
                if parents:
                    names = ", ".join(labels[key] for key in parents)
                    requires = f'<p class="label">Uses: {escape(names)}</p>'
                cross = f' · <a href="#proof-{source}">Trace prerequisite</a>' if source != slug and source in proofs else ""
                step_id = f'step-{slug}-{target.replace("#", "-")}'
                nodes.append(f'<details id="{step_id}" data-key="{target}" data-from="{" ".join(parents)}">'
                             f'<summary>{escape(label)}</summary>{requires}<p>{escape(explanation)}</p>'
                             f'<p class="label"><a href="notes/{source}.html#{anchor}">Read this step</a>{cross}</p></details>')
            previous = [step["target"] for step in level]
            rows.append('<div class="level">' + "".join(nodes) + '</div>')
        if edges is not None and connections != set(edges):
            raise ValueError(f"Invalid proof edges in {slug}: {set(edges) - connections}")
        panels.append(f'<article id="proof-{slug}"><h3>{name} <span class="tag">{status}</span></h3>'
                      f'<p>{escape(model["scope"])}</p><div class="graph">{"".join(rows)}</div>'
                      f'<p class="links"><a href="notes/{slug}.html">Full argument</a>'
                      f'<a href="#comparison">Compare all bounds</a></p></article>')
    menu = "".join(f'<div><span class="label">{escape(group)}</span>{"".join(links)}</div>'
                   for group, links in groups.items())
    return f'<div id="proofs"><div class="branches">{menu}</div>{"".join(panels)}</div>'


featured = [f'<p><a href="notes/{slug}.html">{escape(n["featured"])}</a> {escape(n["highlight"])}</p>'
            for slug, n in notes.items() if n.get("featured")]
records = json.loads((site / "checks.json").read_text())
claims, proof_index = claim_index(notes, base)
rows = []
archive = ["| Proof | Status | Files |", "|---|---|---|"]
for slug, note in notes.items():
    files = {"Source": f"site/notes/{slug}.md"}
    checker = checker_path(slug)
    if (root / checker).is_file():
        files["Python"] = checker
    if slug == "3sum":
        files["Lean"] = "verification/CubicGap.lean"
    links = " · ".join(f"[{label}]({path})" for label, path in files.items())
    title = note["title"].replace("|", r"\|")
    archive.append(f'| [{title}]({base}notes/{slug}.html) | {STATUS[note["status"]]} | {links} |')
    assets = [f'<a href="{REPO}/blob/main/{path}">{label} {desc}</a>'
              for label, desc in (("Python", "check"), ("Lean", "proof"))
              if (path := files.get(label))]
    bodies[f"notes/{slug}"] += '<p class="links">' + " · ".join(
        [f'<a href="../checks.html#check-{slug}">Verification record</a>', *assets]) + '</p>'
    record = records.get(slug)
    edition = sha256((site / "notes" / f"{slug}.md").read_bytes()).hexdigest()
    result = "<p>No run recorded for this edition.</p>"
    if record and record["edition"] == edition:
        result = (f'<p><strong>{escape(record["sample"])}</strong> · {escape(record["scope"])}</p>'
                  f'<p class="label">Edition {edition[:12]} · Run {escape(record["run"][:12])}</p>')
    if "Python" in files:
        result += f'<p><a href="{checker}">Python source</a></p><pre>python3 -I {checker}</pre>'
    rows.append(f'<article id="check-{slug}"><h3><a href="notes/{slug}.html">{escape(note["title"])}</a></h3>'
                f'{claims[slug]}{result}</article>')
bodies["checks"] = bodies["checks"].replace("$runs", "\n".join(rows))
bodies["index"] = bodies["index"].replace("$featured", "\n".join(featured))
bodies["notes"] = bodies["notes"].replace("$notes", notes_index(notes))
bodies["lab"] = Template(bodies["lab"]).substitute(
    spacing=(site / "demo-spacing.inc").read_text(), ratio=(site / "demo-ratio.inc").read_text())
bodies["research"] = Template(bodies["research"]).substitute(
    proofs=proof_map(), comparison=research_index(notes), references=references(notes))


def navigation(page, prefix):
    active = "lab" if page == "explore" else page.split("/")[0]
    links = []
    for key, (label, symbol) in menu.items():
        current = ' aria-current="page"' if key == page else ' aria-current="location"' if key == active else ""
        links.append(f'<a href="{prefix}{key}.html" data-sym="{symbol}"{current}>{label}</a>')
    return "".join(links)


def header(page, prefix, css):
    lines = [(site / "head.inc").read_text()]
    if page == "index":
        lines += [(site / "verification.inc").read_text(),
                  '<meta name="description" content="Research notes, proofs and interactive examples in algorithms, 3SUM hardness and computational models for signed convex enclosure.">']
    if 'data-tex=' in bodies[page]:
        lines += ['<link rel="stylesheet" href="katex/katex.min.css">',
                  '<script defer src="katex/katex.min.js"></script>']
    if page == "notes" or 'data-tex=' in bodies[page]:
        lines.append('<script defer src="notes.js"></script>')
    lines.append(f'<link rel="stylesheet" href="{css}.css">')
    if page == "research" and proofs:
        lines.append('<script defer src="proofs.js"></script>')
    if page in ("lab", "explore"):
        lines.append('<script defer src="share.js"></script>')
    if page == "lab":
        lines.append('<script defer src="chains.js"></script>')
        lines.append('<script defer src="demos.js"></script>')
    if page in ("lab", "explore"):
        script = "notebook" if page == "lab" else "explore"
        lines.append(f'<script defer src="{script}.js"></script>')
    def asset(match):
        attr, name = match.groups()
        version = sha256((root / name).read_bytes()).hexdigest()[:12]
        return f'{attr}="{prefix}{name}?v={version}"'

    return re.sub(r'(src|href)="([^"]+)"', asset, "\n  ".join(lines))


urls = []
output = {}
for page, body in bodies.items():
    path = root / f"{page}.html"
    note = page.startswith("notes/")
    prefix = "../" if note else ""
    css = "notes" if note else "explore" if page == "explore" else "home"
    canonical = base if page == "index" else base + page + ".html"
    urls.append(f"  <url><loc>{canonical}</loc></url>")
    if note:
        body += related_reading(path.stem, notes, graph)
    html = layout.substitute(title=titles[page], author=escape(author), canonical=canonical, head=header(page, prefix, css), prefix=prefix,
                             links=navigation(page, prefix), github=(site / "github.inc").read_text(), body=body)
    output[f"{page}.html"] = html

validate(output, root, base)
output["PROOFS.md"] = proof_index
readme = (root / "README.md").read_text()
start, end = "<!-- proofs:start -->", "<!-- proofs:end -->"
if readme.count(start) != 1 or readme.count(end) != 1 or readme.index(start) >= readme.index(end):
    raise ValueError("Missing or invalid README proof index markers")
output["README.md"] = "\n".join([readme.split(start)[0] + start, *archive, end + readme.split(end)[1]])
output["sitemap.xml"] = ('<?xml version="1.0" encoding="UTF-8"?>\n'
                         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                         + "\n".join(urls) + "\n</urlset>\n")
stale = [name for name, text in output.items() if not (root / name).exists() or (root / name).read_text() != text]
if args.check and stale:
    raise SystemExit("Outdated generated files: " + ", ".join(stale))
for name in stale:
    (root / name).write_text(output[name])
