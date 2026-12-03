"""Build the offline fixture for the evaluation replay gate (tests/test_eval_replay.py).

Keeps, for the eight benchmark filers, every XBRL concept named in data/metric_ontology.yaml (plus dei) for
periods ending 2021-06-01..2026-12-31, and the 10-K rows of each filing list. The replay gate re-executes the
frozen test run's plans on it, so the deterministic engine is checked without the 60 MB cache or a model.

    SECQA_DATA_DIR=/path/to/full/data python tests/fixtures/make_replay_fixture.py
"""
import json
import re
from pathlib import Path

import yaml

from secqa import config
from secqa.edgar import FILERS

OUT = Path(__file__).parent / "replay" / "raw"
CONCEPT = re.compile(r"(?:us-gaap:|dei:|ifrs-full:)?[A-Z][A-Za-z0-9]{5,}")


def ontology_concepts():
    found = set()

    def walk(x):
        if isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, str) and CONCEPT.fullmatch(x):
            found.add(x.split(":")[-1])
    walk(yaml.safe_load((config.REPO_ROOT / "data" / "metric_ontology.yaml").read_text(encoding="utf-8")))
    return found


def main():
    keep_tags = ontology_concepts()
    OUT.mkdir(parents=True, exist_ok=True)
    for t in FILERS:
        cf = json.loads((config.RAW / f"companyfacts_{t}.json").read_text(encoding="utf-8"))
        facts = {}
        for tax, concepts in cf["facts"].items():
            for tag, c in concepts.items():
                if tag not in keep_tags and tax != "dei":
                    continue
                units = {u: [r for r in rows if "2021-06-01" <= r["end"] <= "2026-12-31"] for u, rows in c["units"].items()}
                facts.setdefault(tax, {})[tag] = {"label": c.get("label"), "description": "", "units": units}
        (OUT / f"companyfacts_{t}.json").write_text(
            json.dumps({"cik": cf.get("cik"), "entityName": cf.get("entityName"), "facts": facts},
                       separators=(",", ":")), encoding="utf-8")
        sub = json.loads((config.RAW / f"submissions_{t}.json").read_text(encoding="utf-8"))
        r = sub["filings"]["recent"]
        keep = [i for i, f in enumerate(r["form"]) if f in ("10-K", "10-K/A")]
        recent = {k: [r[k][i] for i in keep] for k in r if isinstance(r[k], list) and len(r[k]) == len(r["form"])}
        (OUT / f"submissions_{t}.json").write_text(
            json.dumps({"name": sub["name"], "fiscalYearEnd": sub.get("fiscalYearEnd"), "filings": {"recent": recent}},
                       separators=(",", ":")), encoding="utf-8")
    print("replay fixture written:", f"{len(list(OUT.iterdir()))} files ({sum(p.stat().st_size for p in OUT.iterdir()) / 1e3:.0f} kB)")


if __name__ == "__main__":
    main()
