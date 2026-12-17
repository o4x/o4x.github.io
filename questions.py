from html import escape
import re

from publishing import SLUG, STATUS, md


KINDS = {"research": "Research questions", "counterexample": "Counterexamples",
         "resolved": "Answered here"}


def collect(notes):
    entries = {}
    for slug, note in notes.items():
        steps = {step["target"]: step["label"] for level in note.get("proof", {}).get("steps", [])
                 for step in level}
        for item in note.get("questions", []):
            key = item["id"]
            if not re.fullmatch(SLUG, key) or key in entries or key in KINDS:
                raise ValueError(f"{slug}: invalid or duplicate question {key}")
            if item["kind"] not in KINDS or item["technique"] not in note.get("techniques", []):
                raise ValueError(f"{key}: unknown question kind or technique")
            if item["step"] not in steps or "#" in item["step"]:
                raise ValueError(f"{key}: expected a local proof step")
            entries[key] = dict(item, slug=slug, step_label=steps[item["step"]], links=[])
    for key, entry in entries.items():
        for other in entry.get("related", []):
            if other == key or other not in entries:
                raise ValueError(f"{key}: invalid question link {other}")
            if other not in entry["links"]:
                entry["links"].append(other)
                entries[other]["links"].append(key)
    return entries


def link(entry, page="questions.html"):
    return f'<a href="{page}#{entry["id"]}">{escape(entry["title"])}</a>'


def boundaries(note):
    rows = []
    for item in note.get("questions", []):
        rows.append(f'<p><a href="#{item["step"]}">Assumption</a> · {md.renderInline(item["assumption"])}</p>'
                    f'<p>{link(item, "../questions.html")}</p>')
    if not rows:
        return ""
    return '<section class="entry" id="boundaries"><h2>Proof boundaries</h2>' + "".join(rows) + "</section>"


def render(entries, notes, site):
    contents = []
    sections = []
    for kind, heading in KINDS.items():
        group = [q for q in entries.values() if q["kind"] == kind]
        if not group:
            continue
        contents.append(f'<h3>{heading}</h3><ul>' + "".join(f'<li>{link(q, "")}</li>' for q in group) + "</ul>")
        for q in group:
            key, slug, step = q["id"], q["slug"], q["step"]
            note = notes[slug]
            technique = q["technique"]
            related = "".join(f'<li>{link(entries[k], "")}</li>' for k in q["links"])
            if related:
                related = f'<h3>Related questions</h3><ul>{related}</ul>'
            demo = site / f"demo-{key}.inc"
            example = demo.read_text() if demo.is_file() else ""
            sections.append(f'''<article class="question" id="{key}">
  <p class="label">{heading} · Note {note["number"]:02d} · {STATUS[note["status"]]}</p>
  <h2>{link(q, "")}</h2>
  <p><strong>Assumption.</strong> {md.renderInline(q["assumption"])}</p>
  <p>{md.renderInline(q["example"])}</p>
{example}
  <p><strong>{"Next question" if kind == "research" else "Conclusion"}.</strong> {md.renderInline(q["conclusion"])}</p>
  <p class="links"><a href="notes/{slug}.html#{step}">{escape(q["step_label"])}</a>
    <a href="research.html#step-{slug}-{step}">Proof graph</a>
    <a href="notes.html#techniques-{technique}">{technique.replace("-", " ")}</a></p>
{related}
  <a class="label" href="#directory">All questions ↑</a>
</article>''')
    return "".join(contents), "\n".join(sections)
