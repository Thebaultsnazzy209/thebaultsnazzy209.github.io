"""Render cv/cv.md into docs/assets/tom-quach-cv.pdf, styled like Tom's Word CV.

cv/cv.md is the single source: the portfolio page includes its sections too, so the site and the
PDF always say the same thing. The public PDF leaves the phone number out on purpose.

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
SRC = ROOT / "cv" / "cv.md"
OUT = ROOT / "docs" / "assets" / "tom-quach-cv.pdf"
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "google-chrome",
    "chromium",
]

NAME = "TOM QUÁCH"
TITLE = "SOFTWARE ENGINEER - WEB, MOBILE &amp; DESIGN SYSTEMS"
CONTACT = [
    "Ho Chi Minh City, Vietnam",
    '<a href="mailto:qtthong1997@gmail.com">qtthong1997@gmail.com</a>',
    '<a href="https://www.linkedin.com/in/tomquach1997/">linkedin.com/in/tomquach1997</a>',
    '<a href="https://thongquach.github.io/tech-sharings/">Portfolio</a>',
]

GOLD = "#B8860B"
CSS = f"""
@page {{ size: Letter; margin: 0.5in 0.75in; }}
body {{ font: 10.5pt/1.2 Helvetica, Arial, sans-serif; color: #000; margin: 0; }}
header {{ text-align: center; margin-bottom: 6pt; }}
header h1 {{ font-size: 24pt; font-weight: 700; letter-spacing: 0.02em; margin: 0 0 3pt; }}
header .title {{ font-size: 12pt; letter-spacing: 0.02em; margin: 0 0 3pt; }}
header .contact {{ font-size: 10.5pt; color: #555; margin: 0; }}
header .contact span + span::before {{ content: "  |  "; white-space: pre; }}
h2 {{ color: {GOLD}; font-size: 13pt; font-weight: 700; text-transform: uppercase;
     border-bottom: 1pt solid {GOLD}; padding-bottom: 1pt; margin: 8pt 0 3pt; break-after: avoid; }}
.role {{ margin: 6pt 0 2pt; break-after: avoid; }}
.role .date {{ color: #555; float: right; }}
.org {{ margin: 0 0 2pt; }}
ul {{ margin: 0; padding-left: 14pt; list-style: none; }}
ul > li {{ margin: 0 0 1.2pt; position: relative; }}
ul ul > li {{ break-inside: avoid; }}
ul > li::before {{ content: "•"; position: absolute; left: -10pt; }}
ul ul {{ margin-top: 2pt; padding-left: 16pt; }}
ul ul > li::before {{ content: "○"; left: -12pt; font-size: 8pt; top: 1.5pt; }}
p {{ margin: 0; }}
a {{ color: inherit; text-decoration: none; }}
"""

ORDER = ("about", "skills", "education", "experience")


def section(text: str, name: str) -> str:
    match = re.search(
        rf"<!-- --8<-- \[start:{name}\] -->\n(.*?)<!-- --8<-- \[end:{name}\] -->", text, re.S
    )
    if not match:
        sys.exit(f"cv/cv.md has no '{name}' section")
    return match.group(1)


def main() -> None:
    text = SRC.read_text()
    md = markdown.Markdown(extensions=["md_in_html"], tab_length=4)
    body = "".join(md.reset().convert(section(text, name)) for name in ORDER)
    contact = "".join(f"<span>{c}</span>" for c in CONTACT)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Tom Quách CV</title>
<style>{CSS}</style></head><body>
<header><h1>{NAME}</h1><p class="title">{TITLE}</p><p class="contact">{contact}</p></header>
{body}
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
