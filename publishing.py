from collections import defaultdict
from datetime import date
from graphlib import TopologicalSorter
from html import escape
from pathlib import Path
import re

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin
import yaml


SITE = Path(__file__).resolve().parent / "site"
REPO = "https://github.com/rezadalman/rezadalman.github.io"
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
STATUS = {"graduate-research": "Graduate research", "unreviewed": "Unreviewed draft"}


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError(f"Duplicate YAML key at {node.start_mark}")
        return result


def load_notes():
    notes = {}
    numbers = set()
    for path in sorted((SITE / "notes").glob("*.md")):
        raw = path.read_text()
        if not raw.startswith("---\n") or "\n---\n" not in raw[4:]:
            raise ValueError(f"{path}: expected YAML front matter")
        front, body = raw[4:].split("\n---\n", 1)
        note = yaml.load(front, Loader=UniqueLoader)
        if "questions" in note:
            raise ValueError(f"{path}: keep research questions outside public notes")
        for field in ("id", "title", "project", "type", "summary", "status"):
            if not isinstance(note.get(field), str) or not note[field].strip():
                raise ValueError(f"{path}: missing or invalid {field}")
        slug = note["id"]
        if slug != path.stem or slug in notes or not re.fullmatch(SLUG, slug):
            raise ValueError(f"{path}: invalid or duplicate id {slug}")
        number = note.get("number")
        if type(number) is not int or number < 1 or number in numbers:
            raise ValueError(f"{slug}: missing or duplicate note number")
        numbers.add(number)
        for field in ("topics", "techniques", "related", "depends"):
            values = note.get(field, [])
            if not isinstance(values, list) or not all(re.fullmatch(SLUG, v) for v in values):
                raise ValueError(f"{slug}: invalid {field}")
        if not note.get("topics") or not re.fullmatch(SLUG, note["project"]) or not body.strip():
            raise ValueError(f"{slug}: expected topics, project and note body")
        if note["status"] not in STATUS or (note.get("featured") and note["status"] == "unreviewed"):
            raise ValueError(f"{slug}: invalid review status or featured draft")
        if note.get("featured") and not note.get("highlight"):
            raise ValueError(f"{slug}: missing highlight for featured result")
        if "proof" in note:
            proof = note["proof"]
            if not all(proof.get(key) for key in ("scope", "name", "group", "steps")) or not all(proof["steps"]):
                raise ValueError(f"{slug}: incomplete proof map")
        note["revised"] = date.fromisoformat(str(note.get("revised"))).isoformat()
        note["body"] = body
        notes[slug] = note
    return dict(sorted(notes.items(), key=lambda item: item[1]["number"]))


def math_span(tex):
    return f'<span data-tex="{escape(tex)}">{escape(tex)}</span>'


def inline_math(tokens, idx, options, env):
    return math_span(tokens[idx].content.strip())


def display_math(tokens, idx, options, env):
    return f'<p class="display">{inline_math(tokens, idx, options, env)}</p>\n'


md = MarkdownIt("commonmark", {"html": False}).use(dollarmath_plugin, allow_labels=False)
md.renderer.rules.update(math_inline=inline_math, math_block=display_math)
bibliography = yaml.load((SITE / "bibliography.yml").read_text(), Loader=UniqueLoader)


def reference(key, label=None):
    if key not in bibliography:
        raise ValueError(f"Unknown bibliography entry: {key}")
    item = bibliography[key]
    title = escape(label or item["title"])
    return f'<a href="{escape(item["url"])}">{title}</a>' if item.get("url") else title


def render_body(note):
    tokens = md.parse(note["body"])
    cited = set()
    for i, block in enumerate(tokens):
        if block.type != "inline":
            continue
        for token in block.children:
            if token.type == "text" and "$" in token.content:
                raise ValueError(f'{note["id"]}: unmatched math delimiter in {block.content}')
            if token.type == "link_open" and token.attrGet("href").startswith("cite:"):
                key = token.attrGet("href")[5:]
                if not bibliography.get(key, {}).get("url"):
                    raise ValueError(f'{note["id"]}: missing bibliography URL for {key}')
                cited.add(key)
                token.attrSet("href", bibliography[key]["url"])
        last = block.children[-1]
        anchor = re.search(r" \{#(" + SLUG + r")\}$", last.content)
        if last.type == "text" and anchor:
            tokens[i - 1].attrSet("id", anchor[1])
            last.content = last.content[:anchor.start()]
    html = md.renderer.render(tokens, md.options, {})
    soup = BeautifulSoup(html, "html.parser")
    for text in soup.find_all(string=re.compile(r"\[@")):
        if text.parent.name in ("pre", "code") or text.parent.has_attr("data-tex"):
            continue
        parts = re.split(r"\[@([^\]]+)\]", text)
        for i, part in enumerate(parts):
            if i % 2:
                cited.add(part)
                text.insert_before(BeautifulSoup(reference(part), "html.parser"))
            else:
                text.insert_before(part)
        text.extract()
    note["cited"] = cited
    note["links"] = {a["href"] for a in soup.select("a[href]")}
    return str(soup)


def claim_index(notes, base):
    evidence = yaml.load((SITE / "evidence.yml").read_text(), Loader=UniqueLoader)
    index = ["# Claims and evidence", "",
             "Each ID links to the written argument. Python checks cover only the examples described. "
             "Lean links refer to the [scaled integer model](README.md#verification). "
             "Written argument only means no executable evidence is mapped here."]
    sections = {}
    for slug, note in notes.items():
        index.extend(["", f"## {note['title']}", ""])
        items = []
        for level in note.get("proof", {}).get("steps", []):
            for step in level:
                target = step["target"]
                if "#" in target:
                    continue
                key = f"{slug}#{target}"
                url = f"notes/{slug}.html#{target}"
                entry = evidence.pop(key, {})
                if entry.keys() - {"python", "lean", "assumption"}:
                    raise ValueError(f"Unknown evidence type: {key}")
                links = []
                for theorem in entry.get("lean", []):
                    path = "verification/CubicGap.lean"
                    lines = (SITE.parent / path).read_text().splitlines()
                    line = next((i for i, text in enumerate(lines, 1)
                                 if text.startswith(f"theorem {theorem} ")), None)
                    if not line:
                        raise ValueError(f"{key}: missing Lean theorem {theorem}")
                    links.append((f"Lean: {theorem}", f"{path}#L{line}"))
                if "python" in entry:
                    path = checker_path(slug)
                    if not (SITE.parent / path).is_file():
                        raise ValueError(f"{key}: missing {path}")
                    links.append(("Python", path))
                scope = entry.get("python", "")
                md_links = ", ".join(f"[{name}]({path})" for name, path in links)
                html_links = ", ".join(f'<a href="{REPO}/blob/main/{path}">{escape(name)}</a>'
                                       for name, path in links)
                label = step["label"]
                fallback = entry.get("assumption", "Written argument only.")
                index.append(f"- [`{key}`]({base}{url}) {label} — {md_links or fallback} {scope}".rstrip())
                items.append(f'<li><a href="{url}"><code>{key}</code></a> {escape(label)} — '
                             f'{html_links or escape(fallback)} {escape(scope)}</li>')
        sections[slug] = "<ul>" + "".join(items) + "</ul>" if items else ""
    if evidence:
        raise ValueError(f"Unknown proof steps: {sorted(evidence)}")
    return sections, "\n".join(index) + "\n"


def checker_path(slug):
    return f"verification/{'gadget' if slug == '3sum' else slug}.py"


def note_page(note, author):
    slug = note["id"]
    source = f"site/notes/{slug}.md"
    return (f'<p class="eyebrow">Note {note["number"]:02d} · {STATUS[note["status"]]} · '
            f'<time datetime="{note["revised"]}">{note["revised"]}</time> · '
            f'<a href="{REPO}/blob/main/{source}">Proof source</a> · '
            f'<a href="{REPO}/commits/main/{source}">Revision history</a></p>\n'
            f'<h1>{escape(note["title"])}</h1>\n'
            f'<p class="byline"><a href="../about.html" rel="author">{escape(author)}</a> · '
            f'<a href="../about.html#cite">Cite this note</a> · '
            f'<a href="../about.html#contact">Contact</a></p>\n{render_body(note)}')


def dependencies(notes):
    graph = {}
    for slug, note in notes.items():
        required = set(note.get("depends", []))
        for level in note.get("proof", {}).get("steps", []):
            for step in level:
                source = step["target"].rpartition("#")[0]
                if source:
                    required.add(source)
        missing = (required | set(note.get("related", []))) - notes.keys()
        if missing:
            raise ValueError(f"{slug}: unknown notes {missing}")
        if note["status"] == "graduate-research" and any(notes[key]["status"] == "unreviewed" for key in required):
            raise ValueError(f"{slug}: result depends on an unreviewed draft")
        graph[slug] = required
    tuple(TopologicalSorter(graph).static_order())
    return graph


def note_link(note, prefix="notes/"):
    return f'<a href="{prefix}{note["id"]}.html">{escape(note["title"])}</a>'


def related_reading(slug, notes, graph):
    note = notes[slug]
    links = []
    for key, other in notes.items():
        if key == slug:
            continue
        if key in graph[slug]:
            label = "Requires"
        elif slug in graph[key]:
            label = "Used by"
        elif any(url.split("#")[0] == slug + ".html" for url in other["links"]):
            label = "Linked from"
        elif key in note.get("related", []) or slug in other.get("related", []):
            label = "Related"
        else:
            continue
        links.append(f'<p>{label}: {note_link(other, "")}</p>')
    if note.get("proof"):
        links.append(f'<p><a href="../research.html#proof-{slug}">Trace the proof dependencies</a></p>')
    tags = [f'<a href="../notes.html#{field}-{key}">{key.replace("-", " ")}</a>'
            for field in ("topics", "techniques") for key in note.get(field, [])]
    links.append(f'<p class="label">{" · ".join(tags)}</p>')
    return '<section class="entry"><h2>Related reading</h2>' + "".join(links) + "</section>"


def notes_index(notes):
    techniques = yaml.load((SITE / "techniques.yml").read_text(), Loader=UniqueLoader)
    sections = []
    for status, anchor, title in [("graduate-research", "research", "Results"), ("unreviewed", "drafts", "Working drafts")]:
        rows = []
        for note in notes.values():
            if note["status"] != status:
                continue
            formula = math_span(note["formula"]) if note.get("formula") else ""
            lab = f'<a href="{escape(note["experiment"])}">lab</a>' if note.get("experiment") else ""
            rows.append(f'<details class="row"><summary><span class="num">{note["number"]:02d}</span>'
                        f'<span class="name">{escape(note["title"])}</span><span class="formula">{formula}</span></summary>'
                        f'<p><span class="kind">{escape(note.get("kind", "Note"))}.</span> {md.renderInline(note["summary"])}</p>'
                        f'<p class="links">{note_link(note)}{lab}</p></details>')
        intro = '<p>These drafts await independent review. Each note describes its checks and AI assistance.</p>' if status == "unreviewed" else ""
        sections.append(f'<section id="{anchor}"><h2 data-n="{len(sections)+1}">{title}</h2>{intro}{"".join(rows)}</section>')
    for field in ("topics", "techniques"):
        tags = defaultdict(list)
        for note in notes.values():
            for tag in note.get(field, []):
                tags[tag].append(note_link(note))
        items = []
        for tag, links in sorted(tags.items()):
            description = ""
            if field == "techniques" and tag in techniques:
                description = f'<p>{escape(techniques[tag])}</p>'
            items.append(f'<details class="row" id="{field}-{tag}"><summary><span class="name">{tag.replace("-", " ")}</span>'
                         f'<span class="num">{len(links)}</span></summary>{description}<p>{"<br>".join(links)}</p></details>')
        sections.append(f'<section id="{field}"><h2 data-n="{len(sections)+1}">{field.title()}</h2>{"".join(items)}</section>')
    history = sorted(notes.values(), key=lambda n: (n["revised"], n["number"]), reverse=True)
    revisions = "".join(f'<p><time class="label">{n["revised"]}</time> · {note_link(n)}</p>' for n in history)
    sections.append(f'<section id="revisions"><h2 data-n="5">Last revised</h2>{revisions}</section>')
    return "\n".join(sections)


def research_index(notes):
    projects = defaultdict(list)
    for note in notes.values():
        name = note.get("proof", {}).get("name", note["title"])
        statement = md.renderInline(note.get("statement", note["summary"]))
        projects[note["project"]].append(
            f'<tr><th scope="row"><a href="notes/{note["id"]}.html">{escape(name)}</a></th>'
            f'<td>{statement}</td><td>{STATUS[note["status"]]}</td></tr>')
    return "\n".join(
        f'<table class="comparison" id="project-{key}"><caption>{key.replace("-", " ").capitalize()}</caption>'
        '<thead><tr><th scope="col">Setting</th><th scope="col">Statement and scope</th><th scope="col">Status</th></tr></thead>'
        f'<tbody>{"".join(rows)}</tbody></table>' for key, rows in projects.items())


def references(notes):
    items = []
    for key in sorted(set().union(*(n["cited"] for n in notes.values()))):
        links = [f'<a href="notes/{n["id"]}.html">Note {n["number"]:02d}</a>' for n in notes.values() if key in n["cited"]]
        authors = bibliography[key].get("authors")
        prefix = escape(authors) + ", " if authors else ""
        items.append(f'<li>{prefix}{reference(key)} · {", ".join(links)}</li>')
    return '<ol class="refs">' + "".join(items) + '</ol>'
