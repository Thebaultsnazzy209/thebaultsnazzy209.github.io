"""Render docs/index.md into a print-ready CV and save it as docs/assets/tom-quach-cv.pdf.

The portfolio page is the single source of truth: this script keeps its hero, Experience,
Skills and Education sections and drops the impact cards and buttons, which only make sense
on the web.

    pip install -r requirements.txt
    python scripts/build_cv.py
"""

import pathlib
import re
import subprocess
import sys
import tempfile

import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "index.md"
OUT = ROOT / "docs" / "assets" / "tom-quach-cv.pdf"
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
]

CSS = """
@page { size: A4; margin: 13mm 14mm; }
body { font: 9.6pt/1.42 -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; color: #18212c; }
h1 { font-size: 24pt; margin: 0; letter-spacing: -0.02em; }
.headline { font-size: 11.5pt; font-weight: 600; margin: 2pt 0 4pt; }
.summary { margin: 0 0 4pt; color: #3a4552; }
.contact { color: #3a4552; margin-bottom: 8pt; }
.contact span + span::before { content: " · "; }
h2 { font-size: 12pt; border-bottom: 1.5pt solid #3f51b5; padding-bottom: 2pt; margin: 10pt 0 4pt; }
h3 { font-size: 10.5pt; margin: 7pt 0 0; break-after: avoid; }
.job-meta { color: #5a6573; margin: 0 0 2pt; font-size: 8.8pt; }
ul { margin: 2pt 0 2pt; padding-left: 13pt; }
li { margin: 0 0 1.6pt; break-inside: avoid; }
p { margin: 2pt 0; }
a { color: inherit; text-decoration: none; }
"""


def section(md_text: str, heading: str) -> str:
    match = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", md_text, re.S | re.M)
    return match.group(1).strip() if match else ""


def strip_icons(text: str) -> str:
    return re.sub(r":[a-z0-9]+(-[a-z0-9]+)+:\s*", "", text)


def main() -> None:
    text = SRC.read_text()
    body = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)

    headline = re.search(r'<p class="headline">(.*?)</p>', body).group(1)
    summary = re.search(r'<p class="summary">(.*?)</p>', body).group(1)
    contact_block = re.search(r'<div class="contact" markdown>\n(.*?)\n</div>', body, re.S).group(1)
    contacts = [
        markdown.markdown(strip_icons(line)).removeprefix("<p>").removesuffix("</p>")
        for line in contact_block.splitlines()
        if line.strip()
    ]
    contacts.append("Portfolio and writing: thongquach.github.io/tech-sharings")

    md = markdown.Markdown(extensions=["md_in_html"])
    parts = []
    for heading in ("Experience", "Skills", "Education"):
        parts.append(f"<h2>{heading}</h2>" + md.reset().convert(section(body, heading)))

    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Tom Quách CV</title>
<style>{CSS}</style></head><body>
<h1>Tom Quách</h1>
<p class="headline">{headline}</p>
<p class="summary">{summary}</p>
<p class="contact">{''.join(f'<span>{c}</span>' for c in contacts)}</p>
{''.join(parts)}
</body></html>"""

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as handle:
        handle.write(html)
        page = handle.name

    OUT.parent.mkdir(parents=True, exist_ok=True)
    for chrome in CHROME_CANDIDATES:
        try:
            subprocess.run(
                [chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                 f"--print-to-pdf={OUT}", f"file://{page}"],
                check=True, capture_output=True,
            )
            print(f"wrote {OUT}")
            return
        except (FileNotFoundError, subprocess.CalledProcessError):
            continue
    sys.exit("Chrome or Chromium is needed to print the PDF")


if __name__ == "__main__":
    main()
