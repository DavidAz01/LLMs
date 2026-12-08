"""Export the executed notebook to a self-contained HTML file."""

from pathlib import Path
import re

from bs4 import BeautifulSoup
from latex2mathml.converter import convert
import nbformat
from nbconvert import HTMLExporter


def export(root):
    notebook = nbformat.read(root / "Ex1.ipynb", as_version=4)
    nbformat.validate(notebook)
    for cell in notebook.cells:
        if cell.cell_type == "markdown":
            cell.source = cell.source.replace(
                "[Hebrew mini paper](mini_paper_q3.md)",
                "[Hebrew mini paper (PDF)](mini_paper_q3.pdf)",
            )
        elif cell.cell_type == "code":
            assert cell.execution_count is not None, cell.id
            assert not any(out.output_type == "error" for out in cell.outputs), cell.id

    exporter = HTMLExporter(template_name="lab", embed_images=True)
    html, _ = exporter.from_notebook_node(notebook, resources={"metadata": {"name": "Ex1 - Homework 1"}})
    soup = BeautifulSoup(html, "html.parser")

    # Some Markdown renderers close a raw div at a blank line.
    reflection = soup.find(id="Discussion-4g").parent
    rtl = reflection.find("div", dir="rtl", recursive=False)
    references = reflection.find("div", dir="ltr", recursive=False)
    if references.parent is not rtl:
        destination = rtl
        for node in list(rtl.next_siblings):
            if node is references:
                rtl.append(references.extract())
                destination = references
            else:
                destination.append(node.extract())
    assert "רפלקציה" in rtl.get_text() and "Devlin" in references.get_text()
    for marker in soup.select(".jp-MarkdownOutput div[dir=rtl]"):
        if not marker.get_text(strip=True):
            following = marker.find_next_sibling("p")
            if following and following.get_text().startswith("בבוקר סבתא"):
                marker.append(following.extract())

    # MathML renders locally without a CDN or a JavaScript dependency.
    pattern = re.compile(r"\$\$(.+?)\$\$|(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)", re.S)
    for markdown in soup.select(".jp-MarkdownOutput"):
        for node in list(markdown.find_all(string=True)):
            if node.find_parent(["code", "pre", "script", "style", "math"]):
                continue
            cursor = 0
            for match in pattern.finditer(str(node)):
                if match.start() > cursor:
                    node.insert_before(node[cursor:match.start()])
                expression = (match[1] or match[2]).strip()
                math = BeautifulSoup(
                    convert(expression, display="block" if match[1] else "inline"),
                    "html.parser",
                ).math
                math["dir"] = "ltr"
                node.insert_before(math)
                cursor = match.end()
            if cursor:
                if cursor < len(node):
                    node.insert_before(node[cursor:])
                node.extract()

    for script in soup.find_all("script"):
        script.decompose()
    style = soup.new_tag("style")
    style.string = (
        "math[display=block]{margin:.8em auto;text-align:center}"
        ".jp-MarkdownOutput [dir=rtl],.jp-MarkdownOutput [dir=rtl]>p{text-align:right}"
        ".jp-MarkdownOutput [dir=ltr]{text-align:left}"
    )
    soup.head.append(style)
    labels = [re.match(r"Answer ([1-4][a-g])", tag.get_text()) for tag in soup.select("h3")]
    assert [match[1] for match in labels if match] == [
        "1a", "1b", "2a", "2b", "3a", "3b", "3c", "3d", "3e",
        "4a", "4b", "4c", "4d", "4e", "4f", "4g",
    ]
    assert len(soup.select('img[src^="data:image/"]')) == 3
    assert len(soup.select(".jp-MarkdownOutput math")) > 70
    assert all(soup.find("a", href=name) for name in ["mini_paper_q3.pdf", "reflection_q4.pdf"])
    (root / "Ex1.html").write_text(str(soup), encoding="utf-8")


if __name__ == "__main__":
    export(Path(__file__).resolve().parent)
