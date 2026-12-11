"""Build the CMPE 259 final-submission ZIP.

The ZIP holds the committed repository (``git archive HEAD``, so untracked and ignored files are left out),
a top-level SUBMISSION.md that maps each item the assignment asks for to its path, and any extra files given
on the command line (slides, the demo video or a text file with its link).

    python scripts/make_submission.py --out ../RuyiYan_CMPE259_Final.zip \
        --extra path/to/RuyiYan_Project_Presentation.pptx --video-link https://...
"""
import argparse
import io
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "sec-grounded-qa/"

# (item the assignment lists, where it is inside the ZIP)
ITEMS = [
    ("Final code", "sec-grounded-qa/src/secqa/ (package), sec-grounded-qa/web/ (web app), sec-grounded-qa/tests/"),
    ("Jupyter notebook", "sec-grounded-qa/notebooks/demo.ipynb"),
    ("PDF of the executed notebook", "sec-grounded-qa/notebooks/demo.pdf"),
    ("Data and files needed to run", "sec-grounded-qa/data/ (test questions, ontology, demo answers); filings and XBRL "
                                     "facts are downloaded from SEC EDGAR by `secqa setup` (public, pinned to 2026-10-16)"),
    ("Links to external data sources or APIs", "SEC EDGAR: https://www.sec.gov/edgar ; XBRL company facts API: "
                                               "https://data.sec.gov/api/xbrl/companyfacts/ ; Ollama: https://ollama.com"),
    ("Prompt templates and system instructions", "sec-grounded-qa/docs/prompts.md"),
    ("20+ test queries", "sec-grounded-qa/data/eval/v0.2/qa_test.json (160), data/eval/gold_test.json (96), "
                         "data/eval/gold_dev.json (28)"),
    ("Evaluation results", "sec-grounded-qa/results/test/per_question_table.csv; method in docs/evaluation.md"),
    ("Safety, security, robustness results", "sec-grounded-qa/docs/safety-tests.md"),
    ("Peer/user testing summary", "sec-grounded-qa/docs/report.md, section 6; protocol in docs/peer-testing.md"),
    ("Setup and execution instructions", "sec-grounded-qa/README.md, section Quick start"),
    ("README / report", "sec-grounded-qa/README.md; sec-grounded-qa/docs/report.md; requirement map in COURSE.md"),
    ("Use of AI tools", "sec-grounded-qa/docs/ai-use.md"),
]


def committed_files():
    """The repository at HEAD as a ZIP in memory, so only committed files are packed."""
    out = subprocess.run(["git", "archive", "--format=zip", f"--prefix={PREFIX}", "HEAD"], cwd=ROOT,
                         check=True, capture_output=True).stdout
    return zipfile.ZipFile(io.BytesIO(out))


def index(extras, video_link):
    lines = ["# CMPE 259 final submission: where each item is", "",
             f"Public repository: https://github.com/RuyiYan7301/sec-grounded-qa (this ZIP is commit "
             f"{subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True, text=True).stdout.strip()}).",
             "Live static demo: https://sec-filings-qa-sec-filings-qa.static.hf.space", "",
             "| Item | Where |", "|---|---|"]
    lines += [f"| {a} | {b} |" for a, b in ITEMS]
    video = video_link or next((f"extras/{p.name}" for p in extras if p.suffix.lower() in {".mp4", ".mov", ".mkv", ".webm"}),
                               "[not added]")
    slides = next((f"extras/{p.name}" for p in extras if p.suffix.lower() in {".pptx", ".pdf"}), "[not added]")
    lines += [f"| Demo video (10-15 min) | {video} |", f"| In-class presentation slides | {slides} |", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--extra", type=Path, action="append", default=[], help="file to add under extras/")
    ap.add_argument("--video-link", default="", help="link to the demo video, if it is not added as a file")
    a = ap.parse_args()
    dirty = subprocess.run(["git", "status", "--porcelain", "--untracked-files=no"], cwd=ROOT,
                           capture_output=True, text=True).stdout.strip()
    if dirty:
        print("warning: uncommitted changes are NOT in the ZIP:\n" + dirty, file=sys.stderr)
    for p in a.extra:
        if not p.is_file():
            sys.exit(f"missing extra file: {p}")
    src = committed_files()
    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        for info in src.infolist():
            z.writestr(info, src.read(info.filename))
        z.writestr("SUBMISSION.md", index(a.extra, a.video_link))
        if a.video_link:
            z.writestr("extras/VIDEO_LINK.txt", a.video_link + "\n")
        for p in a.extra:
            z.write(p, f"extras/{p.name}")
    print(f"{a.out}: {a.out.stat().st_size / 1e6:.1f} MB, {len(src.infolist())} repository entries, "
          f"{len(a.extra)} extra files")


if __name__ == "__main__":
    main()
