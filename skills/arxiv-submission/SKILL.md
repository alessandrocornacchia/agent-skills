---
name: arxiv-submission
description: Prepare and post preprints to arXiv without processing failures or leaks, covering TeX source packaging (.bbl, figures, case-sensitive paths), stripping private comments, choosing categories and license, endorsement, metadata (title, abstract, comments field), versioning and replacements, and linking the journal DOI later. Use when posting a paper to arXiv, when arXiv's TeX compilation fails, before uploading source, or when updating a preprint after acceptance. Includes a zero-dependency preflight checker and a packaging script that handles minted (frozen cache plus vendored minted.sty) and files loaded through macros.
license: MIT
compatibility: Python 3.9+ standard library for the preflight script; a local TeX installation (latexmk, pdftotext) and arxiv-latex-cleaner for the packaging script.
metadata:
  version: "1.1"
  category: journal-formats
  maintainer: Alessandro Cornacchia
  author: Kalaris Labs (Sayan Chowdhury); minted and packaging changes by Alessandro Cornacchia
  tags: arXiv, preprint, LaTeX, submission, open access
---

# Posting to arXiv

**Verify first.** Policies (size limits, accepted formats, license options,
endorsement, moderation rules) change. Read https://info.arxiv.org/help/submit/index.html
and https://info.arxiv.org/help/submit_tex.html before each submission. Also check the
target journal's or conference's preprint policy, especially anonymity periods for
double-blind venues.

## 1. Build clean source

**Preferred: one command.** `scripts/arxiv_package.py` stages a copy, compiles it, keeps exactly
the project files TeX read (from the `.fls`, so `\includegraphics{logos/#1}`-style macro paths
survive), freezes minted, strips comments, rebuilds without `-shell-escape` as arXiv does,
runs the preflight, and writes the tarball. It never modifies the source folder.

```bash
pip install arxiv-latex-cleaner
python scripts/arxiv_package.py paper/ --out /tmp/arxiv-build --main main.tex \
    --delete-commands todo ac reviewer --compare-pdf paper/main.pdf
```

`--delete-commands` lists the inline-note macros to remove together with their argument;
`--compare-pdf` checks that the arXiv build's text matches your current PDF.

Pass every inline-comment macro (`\todo`, per-author note macros) to `--delete-commands`: when
they are defined empty they vanish from the PDF but still sit in the **public** source. If the
text differs from `--compare-pdf`, first check the reference PDF is current, then check what the
cleaner removed. Re-run the script after every source change; do not patch an old bundle.

### minted (and other shell-escape packages)

arXiv never runs `-shell-escape`, so Pygments is unavailable. Two things are both required:

1. **Frozen cache.** Compile once with `\usepackage[finalizecache,cachedir=minted-cache]{minted}`
   and `-shell-escape`, then switch to `[frozencache,cachedir=minted-cache]` and upload
   `minted-cache/`.
2. **Vendored `minted.sty`.** arXiv's TeX Live may ship a different minted major version than
   yours. minted v3 cannot read a v2.x cache (`.pygtex`/`.pygstyle`), and vice versa, so arXiv
   reports `Package minted Error: Missing definition for highlighting style "default" (minted
   executable is unavailable or disabled)` and typesets the code unhighlighted. Copy the
   `minted.sty` that produced the cache (`kpsewhich minted.sty`) into the upload root; a local
   `.sty` takes precedence over arXiv's.

The local test build cannot reproduce a version mismatch, so check the listings are highlighted
in arXiv's preview. The same logic applies to other packages that call external tools
(`svg`, `gnuplottex`, `pythontex`, `tikz` externalization): ship their generated output.

### Manual route

1. Compile locally from scratch (`latexmk -pdf main.tex`) and confirm the PDF is final.
2. Copy only what is needed into a fresh folder, or run Google's `arxiv_latex_cleaner`
   (`pip install arxiv-latex-cleaner; arxiv_latex_cleaner paper/`), which strips comments and unused files.
3. Run the preflight:

```bash
python scripts/arxiv_preflight.py paper_arxiv/
```

It flags: missing `.bbl` (upload the compiled `.bbl` named like the main file; with biblatex the
`.bbl` must match arXiv's biber version, so plain BibTeX `.bbl` files are safer), case-mismatched
or absolute paths, EPS with pdflatex, build artifacts, hidden files, private files (response
letters, reviews, drafts), `TODO`/reviewer comments (**source is public forever**), unicode or
spaces in file names, large uploads, and minted without a frozen cache or vendored `minted.sty`.
Paths built from macro arguments (`figures/logos/#2`) are checked at folder level only.

4. Put `\pdfoutput=1` in the first lines of the main file for pdflatex processing.
5. Compress: photos as JPEG, huge vector plots rasterized at 300 dpi, no unused figures.

## 2. Metadata

| Field | Guidance |
|---|---|
| Title | Same as the paper. Plain text. Use TeX only where needed for math |
| Authors | Full names in order. Match the paper and your other papers (affects author pages) |
| Abstract | Plain text, no citations or `\cite`. Keep math minimal. Lines are rewrapped |
| Comments | "12 pages, 5 figures; accepted at XYZ 2026" and code link if public |
| Primary category | The single best fit (e.g. cs.LG, q-bio.GN, astro-ph.CO); cross-lists sparingly |
| Journal-ref / DOI | Add after publication (you can update metadata without a new version) |
| License | Choose deliberately: it cannot be made more restrictive later. CC BY is common for OA mandates. Check funder and journal requirements |

First submission in a category may require **endorsement** from an established author.

## 3. After submitting

- Check the compiled PDF in the preview. arXiv's TeX Live may differ from yours.
- Announcement follows the daily schedule. Fix problems before the cutoff with "replace" or "unsubmit".
- **Replacements** create v2, v3...: summarize changes in the comments. Old versions stay public.
  While pending, every submission (new or replacement) shows a temporary `submit/NNNNNNN` ID;
  a replacement is announced as the next version of the original ID.
- The arXiv ID stamp is placed at a fixed position in the left margin of page 1 and is not moved
  for narrow-margin classes (e.g. `acmsmall`). It is only cosmetic unless it overlaps text.
- After journal acceptance, update to the accepted manuscript if the publisher's policy allows
  (check the self-archiving policy, e.g. via Sherpa Romeo), and add the DOI.
- Withdrawal does not delete earlier versions. Never post content you may not share
  (patient data, embargoed results, third-party figures without permission).

## Attribution

Based on the `arxiv-submission` skill by Kalaris Labs
(https://github.com/KalarisLabs/research-agent-skills, MIT; see `LICENSE`). Added: the
packaging script, minted handling, and macro-path and minted preflight checks.

## Related skills

`ml-paper-writing` (templates), `venue-templates`, `bibtex-hygiene`, `citation-verification`,
`reproducibility-statement` (code/data links).
