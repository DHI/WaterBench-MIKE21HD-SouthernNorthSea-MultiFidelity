"""Make README.md ready for rendering to PDF with Quarto.

Quarto/LaTeX drops raw HTML tables, so every <table>...</table> block in the
README is replaced by a Markdown pipe table. Merged cells (rowspan/colspan) are
repeated in every row/column they span, and <a href="..."> links become
Markdown links.

Used by .github/workflows/readme.yml on the runner's copy of README.md, so the
README on GitHub keeps its HTML table:

    python .publish/readme_for_pdf.py README.md            # in place
    python .publish/readme_for_pdf.py README.md out.md     # to another file
"""

import re
import sys
from html.parser import HTMLParser

TABLE_RE = re.compile(r"<table\b.*?</table>", re.DOTALL | re.IGNORECASE)


class _TableParser(HTMLParser):
    """Collect the rows of one HTML table as lists of (text, rowspan, colspan)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self.n_header_rows = 0
        self._in_thead = False
        self._cell = None  # [text, rowspan, colspan] of the open cell
        self._href = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "thead":
            self._in_thead = True
        elif tag == "tr":
            self.rows.append([])
            if self._in_thead:
                self.n_header_rows += 1
        elif tag in ("td", "th"):
            self._cell = ["", int(attrs.get("rowspan", 1)), int(attrs.get("colspan", 1))]
        elif tag == "a" and self._cell is not None:
            self._href = attrs.get("href")
            self._cell[0] += "["
        elif tag == "br" and self._cell is not None:
            self._cell[0] += " "

    def handle_endtag(self, tag):
        if tag == "thead":
            self._in_thead = False
        elif tag in ("td", "th") and self._cell is not None:
            text = " ".join(self._cell[0].split()).replace("|", r"\|")
            self.rows[-1].append((text, self._cell[1], self._cell[2]))
            self._cell = None
        elif tag == "a" and self._cell is not None:
            self._cell[0] += f"]({self._href})" if self._href else "]"
            self._href = None

    def handle_data(self, data):
        if self._cell is not None:
            self._cell[0] += data


def html_table_to_markdown(html):
    parser = _TableParser()
    parser.feed(html)

    # Lay the cells out on a grid, repeating merged cells in every slot they span
    grid = {}
    for r, row in enumerate(parser.rows):
        c = 0
        for text, rowspan, colspan in row:
            while (r, c) in grid:
                c += 1
            for dr in range(rowspan):
                for dc in range(colspan):
                    grid[(r + dr, c + dc)] = text
            c += colspan
    n_rows = len(parser.rows)
    n_cols = max(c for _, c in grid) + 1
    table = [[grid.get((r, c), "") for c in range(n_cols)] for r in range(n_rows)]

    # A pipe table has exactly one header row
    if parser.n_header_rows:
        header, body = table[0], table[parser.n_header_rows:]
    else:
        header, body = [""] * n_cols, table
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * n_cols]
    lines += ["| " + " | ".join(row) + " |" for row in body]
    return "\n".join(lines)


def convert(text):
    return TABLE_RE.sub(lambda m: html_table_to_markdown(m.group(0)), text)


if __name__ == "__main__":
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    with open(src, encoding="utf-8") as f:
        text = f.read()
    with open(dst, "w", encoding="utf-8") as f:
        f.write(convert(text))
