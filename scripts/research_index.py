"""Generate the two GitHub folder READMEs from the question tables in RESEARCH_MAP.md."""
import argparse
from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(
    r"^\| ([^|]+) \| \[([^\]]+)\]\(((research|papers)/([^/]+)/README\.md)\) \| ([^|]+) \|$"
)


def entries():
    section = None
    for line in (ROOT / "RESEARCH_MAP.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:]
        if match := ROW.fullmatch(line):
            question, label, path, group, folder, kind = match.groups()
            yield section, group, folder, question, label, path, kind


def generate(check=True):
    rows = list(entries())
    counts = Counter(row[5] for row in rows)
    expected = {p.relative_to(ROOT).as_posix() + "/README.md"
                for group in ("papers", "research")
                for p in (ROOT / group).iterdir() if p.is_dir() and not p.name.startswith((".", "__"))}
    missing = expected - counts.keys()
    invalid = [p for p, n in counts.items() if n != 1 or p not in expected or not (ROOT / p).is_file()]
    if missing or invalid:
        raise ValueError(f"Check RESEARCH_MAP.md. Missing {sorted(missing)}, invalid or repeated {invalid}")
    for group, title, lead in [
        ("research", "Research notes", "Each question opens a study, a proposal or a research note. "
         "Check the status and limits in the entry before reusing a result."),
        ("papers", "Papers and manuscripts", "These folders include drafts, working notes and formal models. "
         "Each entry links to its manuscripts and records the available checks. Inclusion here does not imply peer review."),
    ]:
        out = ["# " + title, "", "[All questions](../RESEARCH_MAP.md) · [Core](../CORE.md) · "
               "[Predictions](../PREDICTIONS.md) · [Open questions](../RESEARCH_AGENDA.md)", "", lead]
        previous = None
        for section, target, folder, question, name, _, kind in rows:
            if target != group:
                continue
            if previous != section:
                out.extend(["", "## " + section, ""])
                previous = section
            out.append(f"- [{name}]({folder}/README.md) · {kind}. {question}")
        out.extend(["", "<!-- Generated from RESEARCH_MAP.md with python3 scripts/research_index.py -->", ""])
        result = "\n".join(out)
        dest = ROOT / group / "README.md"
        if not check:
            dest.write_text(result, encoding="utf-8")
        elif not dest.is_file() or dest.read_text(encoding="utf-8") != result:
            raise ValueError(f"Run python3 scripts/research_index.py to update {group}/README.md")
    return len(rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="Validate without writing files")
    print(f"Checked {generate(cli.parse_args().check)} entries.")
