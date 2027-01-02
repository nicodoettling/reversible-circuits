"""Rebuild the manuscript, compare numbering and check the published PDFs.

Run with Python 3.9+ from a checkout containing BASE. Requires Git, latexmk,
pdfLaTeX and Poppler. All LaTeX output goes to a temporary directory.
"""
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
BASE = "099cebe951ad3889e746ccd82e2846e9e7b1fe4b"
DIR = Path("papers/transposition_identity_samplers")
PAPER = ROOT / DIR
INPUT = re.compile(r"^\s*\\input\{([^}]+)\}", re.M)
NUMBER = re.compile(
    r"^\\newlabel{([^}]+)}{{(\{[^}]+\}|[^{}]*)}{(\d+)}{.*}{([^{}]+)}{}}", re.M
)
STATEMENTS = (
    "theorem|proposition|lemma|corollary|assumption|conjecture|definition|remark|question"
)


def run(*args, cwd=ROOT):
    return subprocess.check_output(args, cwd=cwd, text=True)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def inputs(path):
    """Expand the actual input tree, including inputs nested in a section."""
    yield path
    for name in INPUT.findall(path.read_text()):
        root = path.parent if path.parent.name != "sections" else path.parent.parent
        yield from inputs(root / (name + ".tex"))


def source(path):
    """Insert nested inputs at the exact position where TeX reads them."""
    def expand(file):
        return INPUT.sub(lambda m: "\n" + expand(path.parent / (m[1] + ".tex")) + "\n",
                         file.read_text())
    return expand(path)


def build(cwd, name):
    process = subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
         "-outdir=build", name + ".tex"], cwd=cwd, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, text=True,
    )
    check(process.returncode == 0, process.stdout[-3000:])
    return cwd / "build" / name


def numbers(doc):
    aux = doc.with_suffix(".aux").read_text()
    entries = NUMBER.findall(aux)
    data = {k: (n.strip("{}"), int(page), dest) for k, n, page, dest in entries}
    check(len(data) == len(entries) == aux.count(r"\newlabel{"), "label parsing or duplicates")
    return data


def destinations(doc, labels):
    output = run("pdfinfo", "-dests", doc.with_suffix(".pdf"))
    pages = {name: int(p) for p, name in re.findall(
        r'^\s*(\d+)\s*\[.*?\]\s+"([^"]+)"', output, re.M
    )}
    bad = [k for k, (_, p, name) in labels.items() if pages.get(name) != p]
    check(not bad, f"PDF destinations differ from reference pages for {bad}")
    return pages


def check_printed_pages(doc, labels, destinations):
    """Match the PDF text independently of the page numbers in the auxiliary files."""
    text = run("pdftotext", "-layout", doc.with_suffix(".pdf"), "-")
    pages = [""] + text.rstrip("\f").split("\f")
    contents = doc.with_suffix(".toc").read_text()
    entries = re.findall(
        r"^\\contentsline \{(.+?)\}\{(.*)\}\{(\d+)\}\{([^}]+)\}", contents, re.M
    )
    check(len(entries) == contents.count(r"\contentsline "), "unparsed contents line")
    numbered = 0
    for kind, title, page, anchor in entries:
        page = int(page)
        check(destinations.get(anchor) == page, f"misplaced contents entry for {title}")
        if kind in {"section", "subsection"} and anchor.startswith(kind + "."):
            number = anchor.split(".", 1)[1]
            check(re.search(r"^\s*" + re.escape(number) + r"\s+[A-Za-z]", pages[page], re.M),
                  f"section {number} missing on page {page}")
            numbered += 1
        elif kind == "section":
            check(title in pages[page], f"missing {title} on page {page}")

    heading = (r"^\s*(?:Theorem|Proposition|Lemma|Corollary|Assumption|Conjecture|"
               r"Definition|Remark|Open Question)\s+")
    statements = 0
    for anchor, page in destinations.items():
        if anchor.startswith("theorem."):
            number = anchor.split(".", 1)[1]
            check(re.search(heading + re.escape(number) + r"\b", pages[page], re.M),
                  f"statement {number} missing on page {page}")
            statements += 1

    equations = 0
    for name, (number, page, _) in labels.items():
        if name.startswith("eq:"):
            check(f"({number})" in pages[page], f"{name} missing on page {page}")
            equations += 1
    return {
        "contents_destinations_checked": len(entries),
        "printed_section_and_subsection_numbers": numbered,
        "printed_statement_numbers": statements,
        "printed_equation_numbers": equations,
    }


def check_published(doc, name):
    log = doc.with_suffix(".log").read_text()
    issues = [line for line in log.splitlines()
              if re.search(r"Warning|Overfull|Underfull|^!|Missing character:", line)]
    check(not issues, issues)
    text = run("pdftotext", "-layout", doc.with_suffix(".pdf"), "-")
    check(text == run("pdftotext", "-layout", PAPER / (name + ".pdf"), "-"),
          f"published text of {name} differs from a fresh build")
    pages = text.rstrip("\f").split("\f")
    check(all(len(p.split()) > 1 for p in pages), f"blank page in {name}")
    check("??" not in text, f"unresolved reference in {name}")
    return len(pages)


def check_links(tex):
    """Check relative paths and requested PDF pages, without fetching URLs."""
    links = re.findall(r"\\href(?:\[page=(\d+)\])?\{([^}]+)\}", tex)
    paths = []
    for page, target in links:
        if target.startswith(("http://", "https://")):
            continue
        path = PAPER / target
        check(path.is_file(), f"missing {target}")
        paths.append(path)
        if page:
            info = run("pdfinfo", path)
            count = int(re.search(r"^Pages:\s*(\d+)", info, re.M).group(1))
            check(1 <= int(page) <= count, f"invalid page {page} of {target}")
    return len(paths)


def check_equations(tex, labels, old, baseline):
    """Check each formula in input order, including nested files in Section 33."""
    check(r"\tag{" not in tex, "manual equation tag in main manuscript")
    previous = ["eq:" + t for t in re.findall(r"\\tag\{([^}]+)\}", baseline)]
    previous += [key for key in old if key.startswith("eq:")]
    extras = ["eq:FR.a", "eq:FR.b", "eq:FR.c", "eq:FR.d"]
    keys = [key for key in labels if key.startswith("eq:")]
    check([k for k in keys if k not in extras] == previous, "formula keys or order changed")
    check([k for k in keys if k in extras] == extras, "tuple proof labels changed")

    sequence = []
    for section, body in enumerate(re.split(r"^\\section\{", tex, flags=re.M)):
        for i, key in enumerate(re.findall(r"\\label\{(eq:[^}]+)\}", body), 1):
            sequence.append(key)
            number, _, dest = labels[key]
            expected = f"{section}.{i}"
            check(number == expected and dest == f"equation.{expected}",
                  f"{key} should be ({expected}), got ({number}) at {dest}")
    check(keys == sequence, "printed equation order differs from source")
    citations = re.findall(r"\\eqref\{(eq:[^}]+)\}", tex)
    check(set(citations) <= set(keys), "unresolved equation citation")
    return {
        "original_equations_preserved_in_order": len(previous),
        "automatically_numbered_equations": len(keys),
        "equation_citations": len(citations),
    }


def review(temp):
    before, after = temp / "base", temp / "current"
    for filename in run("git", "ls-tree", "-r", "--name-only", BASE, "--", DIR).splitlines():
        if filename.endswith(".tex"):
            dest = before / Path(filename).relative_to(DIR)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(run("git", "show", f"{BASE}:{filename}"))
    for f in PAPER.rglob("*.tex"):
        name = f.relative_to(PAPER)
        if "build" not in name.parts:
            (after / name.parent).mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, after / name)

    old_doc = build(before, "main")
    old = numbers(old_doc)
    doc = build(after, "main")
    new = numbers(doc)
    changes = [k for k, (n, _, _) in old.items() if k not in new
               or (not k.startswith("eq:") and n != new[k][0])]
    check(not changes, f"missing or renumbered labels {changes}")
    pages = destinations(doc, new)
    current = source(after / "main.tex")
    baseline = source(before / "main.tex")
    statement = re.compile(r"\\begin\{(" + STATEMENTS + r")\}")
    kinds = statement.findall(current)
    check(kinds == statement.findall(baseline), "statement order or type changed")
    printed = check_printed_pages(doc, new, pages)
    check(printed["printed_statement_numbers"] == len(kinds), "statement count mismatch")
    numbering = check_equations(current, new, old, baseline)
    interval = f"({new['eq:RR.22'][0]})--({new['eq:RR.26'][0]})"
    check(interval in source(after / "experiments.tex"), "supplement equation range is stale")
    cited = set(re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", current))
    cited = {key.strip() for group in cited for key in group.split(",")}
    bib = set(re.findall(r"\\bibitem\{([^}]+)\}", current))
    check(cited == bib, f"unmatched bibliography entries {cited ^ bib}")

    supplement = build(after, "experiments")
    compat = build(after, "identity_transposition_samplers")
    check(numbers(compat) == new, "legacy wrapper changes references")
    check((PAPER / "main.pdf").read_bytes() ==
          (PAPER / "identity_transposition_samplers.pdf").read_bytes(), "PDF copies differ")
    main_pages = check_published(doc, "main")
    check(check_published(compat, "identity_transposition_samplers") == main_pages,
          "legacy wrapper page count changed")
    section_paths = {f for f in after.glob("sections/*.tex")}
    a = section_paths.intersection(inputs(after / "main.tex"))
    b = section_paths.intersection(inputs(after / "experiments.tex"))
    check(a.isdisjoint(b) and a | b == section_paths, "check manuscript and supplement inputs")
    return {
        "base_commit": BASE,
        **printed,
        **numbering,
        "baseline_label_keys_preserved": len(old),
        "bibliography_entries_cited": len(cited),
        "local_links_checked": check_links(current),
        "main_section_files": len(a),
        "numbered_sections": len(re.findall(r"^\\section\{", current, re.M)),
        "numbered_statements": len(kinds),
        "pages": main_pages,
        "pdf_reference_pages_checked": len(new),
        "pdf_destinations": len(pages),
        "supplement_pages": check_published(supplement, "experiments"),
        "supplement_section_files": len(b),
    }


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        print(json.dumps(review(Path(tmp)), indent=2))
