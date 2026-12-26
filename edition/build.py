"""Rebuild the English coursebook using Pandoc 3 and XeLaTeX (TeX Live)."""

import re
import shutil
import subprocess
import tempfile
from pathlib import Path


EDITION = Path(__file__).resolve().parent
ROOT = EDITION.parent
PDF = EDITION / "Machine_Learning_UBS.pdf"


def book_markdown(sources):
    chapters = []
    for source in sources:
        content = source.read_text(encoding="utf-8")
        if source.parent.name == "lectures":
            number = int(source.name[:2])
            title = re.compile(r"^# (?:\d+[\s.·–—-]+)?(.*?)\s*$", re.MULTILINE)
            content = title.sub(lambda match: f"# {number:02d}. {match[1]}", content, count=1)
        # XeLaTeX runs in the project root, while the Markdown figures are
        # addressed relative to the source chapter on GitHub.
        def figure_path(match):
            target = (source.parent / match[2]).resolve().relative_to(ROOT)
            return match[1] + target.as_posix() + ")"

        content = re.sub(r"(!\[[^\]]*\]\()([^()]+)\)", figure_path, content)
        chapters.append(content)
    return "\n\n".join(chapters)


def typeset(sources, work):
    markdown = work / "book.md"
    tex = work / "book.tex"
    markdown.write_text(book_markdown(sources), encoding="utf-8")
    subprocess.run(
        [
            "pandoc", str(markdown), "--standalone", "--from=markdown",
            "--to=latex", "--top-level-division=chapter", "--no-highlight",
            "--template", str(EDITION / "coursebook.tex"), "--output", str(tex),
        ],
        cwd=ROOT, check=True,
    )
    for _ in range(2):
        result = subprocess.run(
            ["xelatex", "-halt-on-error", "-interaction=nonstopmode", "-no-shell-escape",
             f"-output-directory={work}", str(tex)],
            cwd=ROOT, capture_output=True, text=True,
        )
        if result.returncode:
            raise RuntimeError("\n".join(result.stdout.splitlines()[-30:]))
    return work / "book.pdf"


def main():
    lectures = sorted((ROOT / "lectures").glob("[0-9][0-9]-*.md"))
    if [int(source.name[:2]) for source in lectures] != list(range(9)):
        raise ValueError("The coursebook requires lecture sources numbered 00 through 08.")
    sources = [*lectures, ROOT / "labs" / "README.md", ROOT / "capstone" / "README.md"]
    with tempfile.TemporaryDirectory() as directory:
        built = typeset(sources, Path(directory))
        shutil.copyfile(built, PDF)
    print(PDF)


if __name__ == "__main__":
    main()
