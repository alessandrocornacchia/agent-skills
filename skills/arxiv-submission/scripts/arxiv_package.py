#!/usr/bin/env python3
"""Build an arXiv-ready source tarball from a LaTeX project.

Pipeline:
  1. Copy the project to a staging folder and compile it there with -recorder.
     If minted is used, compile once with `finalizecache` (needs -shell-escape).
  2. Keep exactly the project files TeX read (from the .fls), so files loaded
     through macros (e.g. \\includegraphics{logos/#1}) are not lost.
  3. Switch minted to `frozencache` and vendor the minted.sty that wrote the
     cache. arXiv's TeX Live may ship another minted major version whose cache
     format differs (v2 .pygtex vs v3); without the vendored copy arXiv fails
     with "minted executable is unavailable or disabled".
  4. Strip comments and private comment macros with arxiv_latex_cleaner, then
     restore any needed file the cleaner dropped.
  5. Compile the result without -shell-escape (as arXiv does), check for errors,
     optionally diff its text against a reference PDF, run the preflight, and
     write the tarball.

Usage:
  arxiv_package.py SRC_DIR --out OUT_DIR [--main main.tex]
      [--delete-commands ac todo ...] [--compare-pdf SRC_DIR/main.pdf]

Requires: latexmk, pdftotext (for --compare-pdf), arxiv_latex_cleaner
(pip install arxiv-latex-cleaner; pass --cleaner PATH if not on PATH).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

SKIP_DIRS = {".git", ".worktrees", ".letta", "__pycache__", "node_modules"}
AUX_EXT = {".aux", ".log", ".fls", ".fdb_latexmk", ".out", ".toc", ".lof", ".lot",
           ".synctex.gz", ".blg", ".nav", ".snm", ".vrb", ".bcf", ".run.xml", ".pdf"}
MINTED_RE = re.compile(r"\\usepackage(\[[^\]]*\])?\{minted\}")
CACHE = "minted-cache"


def sh(cmd, cwd, check=True):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace")
    if check and r.returncode != 0:
        sys.exit(f"command failed in {cwd}: {' '.join(cmd)}\n{r.stdout[-3000:]}")
    return r


def latex_errors(log: Path):
    if not log.exists():
        return ["no log produced"]
    txt = log.read_text(errors="replace")
    errs = [l for l in txt.splitlines() if l.startswith("! ")]
    errs += [l for l in txt.splitlines() if "Package minted Error" in l]
    return errs


def compile_tex(d: Path, main: str, shell_escape: bool):
    cmd = ["latexmk", "-pdf", "-recorder", "-interaction=nonstopmode", "-halt-on-error"]
    if shell_escape:
        cmd.append("-shell-escape")
    sh(cmd + [main], d, check=False)
    errs = latex_errors(d / (Path(main).stem + ".log"))
    if errs:
        sys.exit(f"LaTeX errors in {d}:\n" + "\n".join(errs[:15]))


def copy_project(src: Path, dst: Path):
    def ignore(dirpath, names):
        out = set()
        for n in names:
            p = Path(dirpath) / n
            if n in SKIP_DIRS or n.startswith("_minted") or n == ".DS_Store":
                out.add(n)
            elif p.is_file() and any(n.endswith(e) for e in AUX_EXT) and Path(dirpath) == src:
                out.add(n)  # drop root build output; keep figure PDFs in subfolders
        return out
    shutil.copytree(src, dst, ignore=ignore)


def project_inputs(stage: Path, main: str):
    """Files under `stage` that TeX opened for reading, per the .fls."""
    fls = stage / (Path(main).stem + ".fls")
    pwd, files = stage, set()
    for line in fls.read_text(errors="replace").splitlines():
        if line.startswith("PWD "):
            pwd = Path(line[4:])
        elif line.startswith("INPUT "):
            p = Path(line[6:])
            p = (pwd / p) if not p.is_absolute() else p
            try:
                rel = p.resolve().relative_to(stage.resolve())
            except ValueError:
                continue  # system file from TeX Live
            if rel.suffix in {".aux", ".out", ".toc", ".fls", ".lof", ".lot", ".nav", ".snm", ".vrb"}:
                continue
            files.add(rel)
    return files


def set_minted_option(tex: Path, opts: str):
    t = tex.read_text()
    t2 = MINTED_RE.sub(lambda m: "\\usepackage[" + opts + "]{minted}", t, count=1)
    tex.write_text(t2)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src")
    ap.add_argument("--out", required=True)
    ap.add_argument("--main", default="main.tex")
    ap.add_argument("--delete-commands", nargs="*", default=[],
                    help="comment macros to delete with their argument, e.g. ac todo")
    ap.add_argument("--compare-pdf", help="reference PDF; its text must match the arXiv build")
    ap.add_argument("--cleaner", default=shutil.which("arxiv_latex_cleaner"))
    ap.add_argument("--name", default="arxiv.tar.gz")
    a = ap.parse_args()

    src, out = Path(a.src).resolve(), Path(a.out).resolve()
    stage, minimal, test = out / "stage", out / "minimal", out / "test"
    cleaned = out / "minimal_arXiv"
    for d in (stage, minimal, cleaned, test):
        shutil.rmtree(d, ignore_errors=True)
    out.mkdir(parents=True, exist_ok=True)

    # 1. stage + compile
    copy_project(src, stage)
    main_tex = stage / a.main
    uses_minted = bool(MINTED_RE.search(main_tex.read_text()))
    if uses_minted:
        set_minted_option(main_tex, f"finalizecache,cachedir={CACHE}")
    compile_tex(stage, a.main, shell_escape=uses_minted)

    # 2. minimal file set
    needed = project_inputs(stage, a.main)
    for rel in needed:
        if not (stage / rel).is_file():
            continue  # temporary file deleted after the run (e.g. minted's .pyg)
        (minimal / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(stage / rel, minimal / rel)
    bbl = Path(a.main).with_suffix(".bbl")
    if (stage / bbl).exists():
        shutil.copy2(stage / bbl, minimal / bbl)

    # 3. minted: frozen cache + vendored package
    if uses_minted:
        shutil.copytree(stage / CACHE, minimal / CACHE, dirs_exist_ok=True)
        set_minted_option(minimal / a.main, f"frozencache,cachedir={CACHE}")
        sty = sh(["kpsewhich", "minted.sty"], stage).stdout.strip()
        if not sty:
            sys.exit("minted is used but kpsewhich cannot find minted.sty")
        shutil.copy2(sty, minimal / "minted.sty")
        m = re.search(r"\\ProvidesPackage\{minted\}\s*\[([^\]]*)\]", Path(sty).read_text(errors="replace"))
        print(f"minted: vendored {sty} ({m.group(1) if m else 'unknown version'})")

    t = (minimal / a.main).read_text()
    if "\\pdfoutput=1" not in "\n".join(t.splitlines()[:5]):
        (minimal / a.main).write_text("\\pdfoutput=1\n" + t)

    # 4. clean comments
    if not a.cleaner:
        sys.exit("arxiv_latex_cleaner not found: pip install arxiv-latex-cleaner, or pass --cleaner")
    cmd = [a.cleaner, str(minimal), "--keep_bib", "--images_allowlist", "{}"]
    if a.delete_commands:
        cmd += ["--commands_to_delete", *a.delete_commands]
    sh(cmd, out)
    final = cleaned
    for p in minimal.rglob("*"):  # restore anything the cleaner judged unused
        if p.is_file() and p.suffix != ".tex":
            q = final / p.relative_to(minimal)
            if not q.exists():
                q.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(p, q)
    for p in final.rglob("*.bib"):
        p.unlink()  # the .bbl is what arXiv uses

    # 5. verify as arXiv would: no shell escape
    shutil.copytree(final, test)
    compile_tex(test, a.main, shell_escape=False)
    pdf = test / Path(a.main).with_suffix(".pdf")
    pages = re.search(r"Pages:\s+(\d+)", sh(["pdfinfo", str(pdf)], test, check=False).stdout or "")
    print("arXiv-style build OK, pages:", pages.group(1) if pages else "?")
    if a.compare_pdf:
        ref = sh(["pdftotext", a.compare_pdf, "-"], out).stdout
        new = sh(["pdftotext", str(pdf), "-"], out).stdout
        print("text identical to reference PDF" if ref == new
              else "WARNING: text differs from reference PDF (stale reference, or cleaner removed visible text)")

    preflight = Path(__file__).with_name("arxiv_preflight.py")
    if preflight.exists():
        print(sh([sys.executable, str(preflight), str(final)], out, check=False).stdout)

    tar = out / a.name
    with tarfile.open(tar, "w:gz") as tf:
        for p in sorted(final.rglob("*")):
            if p.is_file() and not p.name.startswith("."):
                tf.add(p, arcname=str(p.relative_to(final)))
    print(f"tarball: {tar} ({tar.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
