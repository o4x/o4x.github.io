import json
from pathlib import Path
import subprocess
from urllib.parse import unquote, urljoin, urlsplit

from bs4 import BeautifulSoup


KATEX_CHECK = r"""
const katex = require('./katex/katex.min.js');
const expressions = JSON.parse(require('node:fs').readFileSync(0, 'utf8'));
for (const [page, tex, displayMode] of expressions) {
  try {
    katex.renderToString(tex, {displayMode, throwOnError: true});
  } catch (error) {
    console.error(`${page}: ${tex}\n${error.message}`);
    process.exitCode = 1;
  }
}
"""


def validate(pages, root, base):
    ids = {}
    links = []
    math = []
    for path, html in pages.items():
        soup = BeautifulSoup(html, "html.parser")
        if len(soup.select("h1")) != 1:
            raise ValueError(f"{path}: expected one h1")
        anchors = [node["id"] for node in soup.select("[id]")]
        if len(set(anchors)) != len(anchors):
            raise ValueError(f"{path}: duplicate anchor")
        ids[path] = set(anchors)
        for node in soup.select("[href], [src]"):
            links.append((path, node.get("href", node.get("src"))))
        for node in soup.select("[data-tex]"):
            display = node.has_attr("data-display") or "display" in node.parent.get("class", [])
            math.append((path, node["data-tex"], display))
    for path, href in links:
        target = urlsplit(urljoin(base + path, href))
        if target.netloc != urlsplit(base).netloc:
            continue
        filename = unquote(target.path).lstrip("/") or "index.html"
        if filename in ids:
            if target.fragment and unquote(target.fragment) not in ids[filename]:
                raise ValueError(f"{path}: missing anchor {href}")
        elif Path(filename).suffix == ".html" or not (root / filename).is_file():
            raise ValueError(f"{path}: broken link {href}")
    subprocess.run(["node", "-e", KATEX_CHECK], input=json.dumps(math), text=True, cwd=root, check=True)
    print(f"Validated {len(pages)} pages and {len(math)} expressions.")
