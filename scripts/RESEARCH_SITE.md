# Maintaining the research pages

[Research map](../RESEARCH_MAP.md) · [Research questions](../RESEARCH_AGENDA.md) · [Reader test](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/222)

## Add a study once

1. Add a README in its folder under `research/` or `papers/`. State the question, current status, assumptions, result, limits and a way to challenge or reproduce it.
2. Add one row under a subject in [the research map](../RESEARCH_MAP.md). Use a relative link to the folder README. Run `python3 scripts/research_index.py` and commit both generated indexes if they change. To check for missing entries, duplicates or stale lists, run `python3 scripts/research_index.py --check`.
3. [The site hook](research_site.py) loads selected pages. It keeps links to those pages local and points evidence, scripts and proofs to the GitHub revision being built. Additional studies are discoverable from the map without publishing every working file in the site search. Never stage reserved experiment materials.

## Manuscripts and search

A paper package with a `manuscript.md` file uses its title and abstract. The two multi-document folders have a separate address for each text. Check the source’s byline and date before adding bibliographic fields. Draft dates stay visible as draft dates. The [transcribed abstract](coupled-abstract.txt) is from page one of the [PDF-only draft](../papers/coupled-learners/when-an-explanation-enables-the-next-act.pdf). Check it again if replacing the PDF. The parable has a synopsis. PDF links appear only when that source is available.

The [Pages workflow](../.github/workflows/deploy.yml) converts the LaTeX sources, then runs `mkdocs build --strict`. The hook generates the current pages in memory, verifies the folder indexes and runs [link and search checks](check_research_site.py) before upload. For a local research preview with Python 3.10+, Pandoc and Bash, run from a clean checkout.

```bash
python3 -m pip install 'mkdocs-material>=9.6,<10' 'mkdocs>=1.6,<2'
export BOOK_VERSION="$(cat RELEASE_VERSION)"
while IFS= read -r -d '' tex; do
  out="docs/${tex%.tex}.md"
  mkdir -p "$(dirname "$out")"
  pandoc "$tex" --from=latex --to=markdown+fenced_divs \
    --standalone --mathjax --wrap=none \
    --lua-filter=filters/pdf2svg.lua --lua-filter=filters/add_yaml.lua -o "$out"
done < <(find Chapters Frontmatter Backmatter papers -name '*.tex' -print0)
mkdocs build --strict
python3 -m http.server 8000 --directory site
```

Run this in a disposable checkout. Conversion writes generated files under `docs/`. This short version leaves out the essays and older LaTeX archives. The [pull-request check](../.github/workflows/research-pages.yml) converts them too, with the same file list as the live site. Only the production build renders the figures. Commit the sources only. Existing book addresses are preserved. For equations or theorem labels lost during conversion, the site links to the labelled source lines. The reference to `thm:evolution` in Appendix 36 is unresolved in the original, so its link identifies the source reference without attributing it to a different theorem. The [share image](../docs/images/social.png) uses the [same diagram](../docs/images/one-source.svg) as the home page. GitHub’s repository social preview is configured separately.

## Check the visitor experience

- Search the site for “AI alignment”, “Power and correction”, “multi-agent” and “corrigibility”. A relevant current page should appear among the first three results. Check that the calculation on the first page works on mobile and desktop. At six readers and ten points the two decisions differ. With just one reader the two values coincide.
- Repeat GitHub searches with `user:albertjanvanhoek "AI alignment"` and `user:albertjanvanhoek "AI alignment" in:readme` after indexing. Record whether the repository appears. Topic matches and global rank answer different questions.
- Compare equivalent 14-day windows in [GitHub traffic](https://github.com/albertjanvanhoek/Evolution-by-Emergence/graphs/traffic). Keep visitor counts, referral sources and popular paths private. Record publicity during each window. A click cannot tell us whether someone understood a claim.
- After [independent review](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/221), ask five new readers to find a runnable example in 90 seconds, then identify a premise, a failed comparison and one observation that would count against the claim. Try this without hints. The proposed target is four of five. Record misunderstandings without identifying participants. This is a proposed test, with no reader results yet.

## Make the next release

Merging a change of `RELEASE_VERSION` to `main` publishes a release: once the site has deployed, the [publication workflow](../.github/workflows/publish-release.yml) makes the tag and the GitHub release, and Zenodo archives it. This cannot be undone, so the author decides.

1. Update `RELEASE_VERSION`, `RELEASE_TITLE`, `RELEASE_NOTES.md`, `CITATION.cff` and `.zenodo.json` together. The description in `.zenodo.json` may contain simple HTML, such as links and lists. Use only keywords for subjects that the repository has work on.
2. Add the version and its title to the two workflows that check them: [the integration check](../.github/workflows/v21-integration-check.yml) and the publication workflow.
3. Update `rev` in the [core package guide](../formalization/ebe-core/README.md), the [citation page](../docs/cite.md) and the Cite section of the [README](../README.md).
4. Keep the field guide in the [research map](../RESEARCH_MAP.md#find-your-field) and the one in the release notes the same.
