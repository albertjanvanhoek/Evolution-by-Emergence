"""Stage the next archive's five metadata files in a new directory for review. No network or publication."""
import argparse
from datetime import date
import json
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
TITLE = "Evolution by Emergence — Learning, persistence and AI alignment in networks"
VERSION = "v24.3"
KEYWORDS = [
    "network science", "complex systems", "emergence", "cumulative evolution",
    "collective intelligence", "human cooperation", "human-AI interaction",
    "AI alignment", "AI oversight", "multi-agent systems", "correlated errors",
    "corrigibility", "formal verification", "Lean 4",
]
ABSTRACT = (
    "Evolution by Emergence studies how networks persist, learn and correct mistakes. "
    "This software and research collection includes conditional Lean 4 proofs, Python models, "
    "working manuscripts and a searchable map of questions. In one constructed case, six readers "
    "agree about a single photograph. Accounting for the shared source reverses the decision "
    "to buy another observation. A second example shows how estimated reviewer coverage can rise "
    "while a team finds fewer errors. Fourteen questions connect these examples to AI alignment, "
    "human cooperation and multi-agent oversight. The formal results depend on their stated "
    "assumptions. The examples do not establish how real teams behave. The 96 core results "
    "are unchanged. Original material is available under CC BY 4.0 or Apache-2.0 subject to local "
    "notices. The archive uses CC BY 4.0 as its single licence value."
)
SITE = "https://albertjanvanhoek.github.io/Evolution-by-Emergence/"


def stage(folder: Path, day: date):
    if (ROOT / "RELEASE_VERSION").read_text().strip() != "v24.2" or day <= date(2026, 12, 26):
        raise ValueError("This candidate follows the 26 December v24.2 release only.")
    archive = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    archive.update(title=TITLE, version=VERSION, publication_date=day.isoformat(),
                   description=ABSTRACT, keywords=KEYWORDS)
    for route in ["research/", "alignment/", "verify/", "papers/"]:
        archive["related_identifiers"].append({"identifier": SITE + route, "relation": "isSupplementedBy",
                                               "resource_type": "other"})
    header = (ROOT / "CITATION.cff").read_text(encoding="utf-8").split("abstract:")[0]
    changes = {"title": json.dumps(TITLE, ensure_ascii=False), "version": json.dumps(VERSION),
               "date-released": day.isoformat()}
    fields = [line.partition(":")[0] for line in header.splitlines()]
    if any(fields.count(key) != 1 for key in changes):
        raise ValueError("Inspect the citation header before preparing this release.")
    lines = [f"{key}: {changes[key]}" if key in changes else line
             for line, key in zip(header.splitlines(), fields)]
    lines += ["abstract: >-"] + ["  " + s for s in textwrap.wrap(ABSTRACT, width=78)]
    lines += ["keywords:"] + ["  - " + k for k in KEYWORDS]
    _, separator, history = (ROOT / "RELEASE_NOTES.md").read_text(encoding="utf-8").partition("## Since this release")
    if not separator or "D132" not in history:
        raise ValueError("Check the record of work since v24.2.")
    notes = f"""# {TITLE}

**{VERSION} · {day.isoformat()}**

[Research map]({SITE}research/) · [AI alignment]({SITE}alignment/) · [Checks and limits]({SITE}verify/)

{ABSTRACT}

This continues the work published as [Love is not just an emotion, it is a way of life](https://doi.org/10.5281/zenodo.25654144). The earlier release remains available under its original title.

## Changes since v24.2
{history.rstrip()}

## Since this release
"""
    outputs = {"RELEASE_VERSION": VERSION, "RELEASE_TITLE": TITLE, "RELEASE_NOTES.md": notes,
               ".zenodo.json": json.dumps(archive, ensure_ascii=False, indent=2),
               "CITATION.cff": "\n".join(lines)}
    folder.mkdir(exist_ok=False)
    for name, value in outputs.items():
        (folder / name).write_text(value.rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path, help="New directory for review outside the checkout")
    cli.add_argument("--date", type=date.fromisoformat, required=True, help="Approved publication date, YYYY-MM-DD")
    args = cli.parse_args()
    if args.directory.resolve().is_relative_to(ROOT):
        cli.error("Choose a directory outside the checkout.")
    stage(args.directory, args.date)
