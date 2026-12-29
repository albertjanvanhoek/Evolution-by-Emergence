"""MkDocs hook. Use selected repository documents without copying the entire archive."""
from pathlib import Path
import os
import posixpath
import re
import runpy
from urllib.parse import quote, unquote, urlsplit

from mkdocs.structure.files import File
import yaml

ROOT = Path(__file__).resolve().parents[1]
INDEX = runpy.run_path(str(ROOT / "scripts/research_index.py"))
REPO = "https://github.com/albertjanvanhoek/Evolution-by-Emergence"
REF = os.environ.get("GITHUB_SHA", "main")
BLIND = "research/shared-blind-spot/"
POWER = "research/power-and-correction/"
GUIDE_PDF = BLIND + "EbE-Alignment-Guide.pdf"
# The allowlist keeps contributor instructions and reserved experiments out of site search.
PAGES = {
    "RESEARCH_MAP.md": ("research/index.md", "Research by question",
                        "Browse research on AI alignment, human cooperation, network geometry, learning and persistence."),
    "CORE.md": ("research/core.md", "The core theory of Evolution by Emergence",
                "Follow one model of learning through eight steps to conditional implications in Lean."),
    "PREDICTIONS.md": ("research/predictions.md", "Predictions and failure conditions",
                       "Inspect assumptions, proposed tests and evidence that would count against each prediction."),
    BLIND + "ALIGNMENT_RESEARCH.md": ("alignment/index.md", "AI alignment and shared blind spots in multi-agent oversight",
                                      "Fourteen questions about the cost of speaking up, delegation, disputed consent and correlated errors."),
    BLIND + "EbE-Alignment-Guide.md": ("alignment/guide.md", "Who can still correct us?",
                                      "A short guide to human–human, human–AI and AI–AI cooperation."),
    BLIND + "README.md": ("alignment/reviewers.md", "The error nobody in the room can see",
                          "In this model, replacing an outside reviewer makes coverage appear to rise while more errors go undetected."),
    BLIND + "RELATED_WORK.md": ("alignment/related.md", "Related research on oversight",
                                "Work on correlated errors, independent review and estimating the number of errors missed."),
    POWER + "README.md": ("alignment/power.md", "Power and correction",
                          "Models of the costs of raising objections and the value of independent evidence."),
    POWER + "A_CONSTITUTION_FOR_COOPERATION.md": ("alignment/cooperation.md", "A constitution for cooperation under uncertainty",
                                                   "A proposal for correction across differences in power. One decision in three settings."),
}
ROUTES = {src: data[0] for src, data in PAGES.items()}
ROUTES.update({GUIDE_PDF: "alignment/EbE-Alignment-Guide.pdf", "README.md": "index.md",
               "papers/README.md": "papers/index.md", "docs/cite.md": "cite.md",
               "docs/book/index.md": "book/index.md", "Chapters/Chapter_8_5.tex": "Chapters/Chapter_8_5.md",
               "Chapters/Chapter_14.tex": "Chapters/Chapter_14.md"})


def source(path):
    part = "tree" if (ROOT / path).is_dir() else "blob"
    return f"{REPO}/{part}/{REF}/{quote(path)}"


def relative(dest, url):
    return posixpath.relpath(url, posixpath.dirname(dest))


def relink(body, src, dest):
    """Keep local links on the site when possible. Send proof and code links to the built revision."""
    def resolve(match):
        url = urlsplit(match[1])
        if url.scheme or url.netloc or not url.path:
            return match[0]
        path = posixpath.normpath(posixpath.join(posixpath.dirname(src), unquote(url.path)))
        fragment = "#" + url.fragment if url.fragment else ""
        if path.startswith("docs/") and path not in ROUTES:
            return match[0]
        if path == "README.md" and fragment in ("#verify", "#cite", "#license"):
            target = "verify.md" if fragment == "#verify" else "cite.md"
            link = relative(dest, target)
        elif path == "README.md" and fragment:
            link = source(path) + fragment
        elif path.startswith("papers/") and path.endswith("/README.md") and (ROOT / path).with_name("manuscript.md").exists():
            link = relative(dest, str(Path(path).parent) + ".md") + fragment
        elif path in ROUTES:
            link = relative(dest, ROUTES[path]) + fragment
        else:
            link = source(path) + fragment
        return "](" + link + ")"
    return re.sub(r"\]\(([^\s)]+)\)", resolve, body)


def document(content, **meta):
    return "---\n" + yaml.safe_dump(meta, allow_unicode=True) + "---\n\n" + content + "\n"


def paper_sources():
    """Each manuscript has a stable address. Keep uncertain bylines and dates unset."""
    for folder in sorted((ROOT / "papers").iterdir()):
        if (folder / "manuscript.md").exists():
            yield folder / "manuscript.md"
    for path in sorted((ROOT / "papers/coupled-learners").iterdir()):
        if path.suffix in (".pdf", ".md") and path.name != "README.md":
            yield path
    yield from sorted((ROOT / "papers/the-room-learning-constitution").glob("*.tex"))


def bibliography(p):
    """Read abstracts from the corresponding source. A dated draft is still a draft."""
    author, date, label = None, None, "Working manuscript"
    if p.suffix == ".pdf":
        title = "When an explanation enables the next act"
        label = "Draft · 24 December 2026 · authorship pending"
        abstract = (ROOT / "scripts/coupled-abstract.txt").read_text(encoding="utf-8").strip()
    elif p.suffix == ".tex":
        tex = p.read_text(encoding="utf-8")
        title = re.search(r"\\title\{\\textbf\{([^}]+)", tex)[1]
        author = re.search(r"\\author\{([^}]+)", tex)[1]
        label = re.search(r"\\date\{([^}]+)", tex)[1]
        date = "2026/09" if label == "September 2026" else None
        abstract = tex.partition(r"\begin{abstract}")[2].partition(r"\end{abstract}")[0].strip()
        abstract = re.sub(r"\\emph\{([^}]+)\}", r"*\1*", abstract.replace("``", "“").replace("''", "”"))
        if p.stem == "the_elephant_and_the_agreement":
            label = "Parable · " + label
            abstract = ("Six observers tell different stories about an elephant. "
                        "Which claims can they check together while protecting each observer’s autonomy?")
    else:
        text = p.read_text(encoding="utf-8")
        title = text.splitlines()[0].removeprefix("# ").strip()
        abstract = re.split(r"(?m)^#|^---", text.split("## Abstract\n", 1)[1])[0].strip()
        if p.parent.name == "perplexity-workbench-clock":
            author = text.splitlines()[4].split(" · ")[0].strip()
            label, date = "Working note · November 2026", "2026/11"
        elif p.parent.name == "coupled-learners":
            label = "Draft · 24 December 2026 · authorship pending"
    if not abstract:
        raise ValueError(f"No abstract or synopsis for {p}")
    return title, author, date, label, abstract


def paper_pages(add, copy):
    questions = {row[2]: row[3] for row in INDEX["entries"]() if row[1] == "papers"}
    landing = ["# Papers and manuscripts", "",
               "Each title opens a separate abstract or synopsis with its own source and available checks. "
               "The dates are those given in the manuscripts. Missing bylines and dates are left open. "
               "These include drafts and proposals. Inclusion does not establish peer review.", ""]
    seen = set()
    for p in paper_sources():
        folder = p.parent.name
        seen.add(folder)
        slug = folder if p.name == "manuscript.md" else p.stem.replace("_", "-")
        dest = f"papers/{slug}.md"
        title, author, date, label, abstract = bibliography(p)
        src = p.relative_to(ROOT).as_posix()
        paper = {"title": title, "author": author, "date": date}
        links = [f"[Source at this revision]({source(src)})"]
        pdf = p.with_suffix(".pdf")
        if pdf.is_file():
            paper["pdf"] = f"papers/files/{pdf.name}"
            copy(paper["pdf"], pdf)
            links.insert(0, f"[Read the PDF](files/{pdf.name})")
        elif p.suffix == ".md":
            add(f"papers/text/{slug}.md", document(
                relink(p.read_text(encoding="utf-8"), src, f"papers/text/{slug}.md"),
                title=title + " — manuscript", search={"exclude": True}))
            links.insert(0, f"[Full manuscript](text/{slug}.md)")
        for name, file in [("Study and limits", "README.md"), ("Formal checks", "FORMAL_VERIFICATION.md"),
                           ("Reproduce", "REPRODUCIBILITY.md"), ("Claims", "CLAIMS.md")]:
            if (p.parent / file).exists():
                links.append(f"[{name}]({source(f'papers/{folder}/{file}')})")
        meta = f"{author} · {label}" if author else label
        heading = "Synopsis" if label.startswith("Parable") else "Abstract"
        description = questions[folder] if p.name == "manuscript.md" else f"{title}. {label}."
        text = (f"# {title}\n\n{meta}\n\n" + " · ".join(links) + f"\n\n## {heading}\n\n{abstract}\n\n"
                "[All manuscripts](index.md) · [Citation and reuse](../cite.md)")
        add(dest, document(text, title=title, description=description, paper=paper))
        landing.extend([f"## [{title}]({slug}.md)", "", f"{label} · {description}" if p.name == "manuscript.md" else label, ""])
    if seen != set(questions):
        raise ValueError("Check manuscript coverage in scripts/research_site.py")
    add("papers/index.md", document("\n".join(landing), title="Papers and manuscripts",
                                   description="Abstracts, full texts, research status and checks for the EbE manuscripts."))


def on_files(files, config):
    INDEX["generate"]()
    def add(dest, content):
        files.append(File.generated(config, dest, content=content))

    def copy(dest, path):
        files.append(File.generated(config, dest, abs_src_path=str(path)))

    copy(ROUTES[GUIDE_PDF], ROOT / GUIDE_PDF)
    for src, (dest, title, description) in PAGES.items():
        text = relink((ROOT / src).read_text(encoding="utf-8"), src, dest)
        if dest == "alignment/index.md":
            text = text.replace("[Research map]", "[Try the photograph calculation](photograph.md) · [Research map]", 1)
        text += f"\n\n---\n\n[Source at this revision]({source(src)})\n"
        boost = 3 if dest == "alignment/index.md" else 1.3
        add(dest, document(text, title=title, description=description, search={"boost": boost}))
    paper_pages(add, copy)
    return files


def historical_refs(uri, markdown):
    """Preserve chapter links. Route labels lost in LaTeX conversion to the exact source lines."""
    tex = str(Path(uri).with_suffix(".tex"))
    if not (ROOT / tex).is_file():
        return markdown
    if uri == "Chapters/Chapter_14.md":
        markdown = markdown.replace(r"[\[ch:GameTheory\]](#ch:GameTheory)", "[6](Chapter_6.md#ch:GameTheory)")
    if uri == "Backmatter/Epilogue.md":
        markdown = markdown.replace(r"[\[app:SCAP\]](#app:SCAP)", "[SCAP](Appendix.md#app:SCAP)")
    # Pandoc emits references to divs and equations whose identifiers do not survive Markdown.
    headings = set(re.findall(r"(?m)^#.*?\{#([^\s}]+)", markdown))
    lines = (ROOT / tex).read_text(encoding="utf-8").splitlines()
    labels = {key: n for n, line in enumerate(lines, 1)
              for key in re.findall(r"\\label\{([^}]+)\}", line)}

    def route(match):
        key = match[1]
        if key in headings:
            return match[0]
        if uri == "Backmatter/appendix36.md" and key == "thm:evolution":
            # The source references this theorem but never declares that label.
            at = next((i for i, line in enumerate(lines, 1)
                       if r"\ref{thm:evolution}" in line and "Evolutionary Game Theory" in line), 1)
            return "](" + source(tex) + f'#L{at} "Unresolved reference in the original source")'
        targets = key.split(",")
        if not all(name in labels for name in targets):
            return match[0]
        numbers = sorted(labels[name] for name in targets)
        span = f"#L{numbers[0]}" + (f"-L{numbers[-1]}" if len(numbers) > 1 else "")
        return "](" + source(tex) + span + ' "See the labelled source")'

    return re.sub(r"\]\(#([^\s)]+)\)(?=\{reference-type=)", route, markdown)


def on_page_markdown(markdown, page, **kwargs):
    if page.file.src_uri.startswith(("Original linkedIN posts/", "Individual_essays/", "Paper/")):
        page.meta["search"] = {"boost": 0.2}
    if page.file.src_uri in {"index.md", "alignment/photograph.md", "verify.md", "book/index.md"}:
        markdown = relink(markdown, "docs/" + page.file.src_uri, page.file.src_uri)
    if page.file.src_uri == "Instructions_to_complile_the_book.md":
        # The combined 2025 edition has raw HTML cross-references but lost the six TeX label IDs.
        # Add aliases alongside its existing heading slugs without modifying the original book.
        page.meta["search"] = {"boost": 0.2}
        for alias, heading in {
            "app:SCAP": "# Sustainable Collaborative Alignment Protocol",
            "sec:introduction": "## Introduction: Defining the Paradigm",
            "sec:networks": "## Networks and Emergence: The Foundation for Iterative Change",
            "sec:game_theory": "## Game Theory and the Evolution of Cooperation",
            "sec:social_norms": "## Emergence of Social Norms and Ethical Values",
            "sec:cosmic_ethics": "## Cosmic Ethics and Responsibility: Emergence at the Largest Scale",
        }.items():
            markdown = markdown.replace("\n" + heading + "\n", f'\n<span id="{alias}"></span>\n\n{heading}\n', 1)
    if page.file.src_uri == "Chapters/Chapter_6.md":
        markdown = markdown.replace("![image](docs/figures/layers)",
                                    "![Four layers of interdependence](../figures/layers.svg)")
    if "{reference-type=" in markdown:
        markdown = historical_refs(page.file.src_uri, markdown)
    if REF != "main":
        markdown = markdown.replace(REPO + "/blob/main/", REPO + "/blob/" + REF + "/")
        markdown = markdown.replace(REPO + "/tree/main/", REPO + "/tree/" + REF + "/")
    return markdown


def on_post_build(config):
    # Runs after the search plugin writes the index, before Pages uploads the site.
    runpy.run_path(str(ROOT / "scripts/check_research_site.py"))["check"](config.site_dir)
