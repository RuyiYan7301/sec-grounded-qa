"""Build data/company_guard/common_words.txt: words seen in lowercase in at least 5 local 10-K texts.

    python -m secqa.evaluation.v4.build_common_words

Used by the company guard (v0.5.1) to tell an ordinary word ("consumer", "here") from a company name
("factset", "coinbase"), which filings print capitalized.
"""
import re
from collections import Counter

from ... import config, filings

MIN_FILINGS = 5
OUT = config.REPO_ROOT / "data" / "company_guard" / "common_words.txt"


def run():
    files = sorted(filings.text_dir().rglob("*.txt"))
    df = Counter()
    for f in files:
        df.update(set(re.findall(r"(?<![A-Za-z])[a-z]{2,}(?![A-Za-z])", f.read_text(encoding="utf-8", errors="ignore"))))
    words = sorted(w for w, n in df.items() if n >= MIN_FILINGS)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(f"# lowercase words in >= {MIN_FILINGS} of {len(files)} local 10-K texts\n" + "\n".join(words) + "\n",
                   encoding="utf-8")
    print(len(files), "filings,", len(words), "words ->", OUT)


if __name__ == "__main__":
    run()
