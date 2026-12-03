from pathlib import Path

from secqa.prompts_doc import build

ROOT = Path(__file__).resolve().parents[1]


def test_prompts_doc_is_current():
    """docs/prompts.md is generated from the code; regenerate with `python -m secqa.prompts_doc`."""
    assert (ROOT / "docs/prompts.md").read_text(encoding="utf-8") == build()
