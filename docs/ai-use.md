# Use of AI tools

## Tools used

| Tool | What it was used for | Why |
|---|---|---|
| Claude Code (Anthropic Claude, coding assistant) | Writing and refactoring most of the code under `src/`, `web/` and `tests/`; running the evaluation scripts; drafting documentation (README, `docs/`, this report) and the demo narration from the author's instructions; checking reported numbers against the saved runs; cutting the model's waiting time out of the demo recording | Speed of implementation for a one-person project; the author reviewed the changes and decided what to keep |
| qwen3 4B / 8B / 14B on Ollama | The assistant's own model (planner, renderer, retrieval agent, routing); the self-verification judge in the v0.1 study | Part of the system being evaluated, run locally |
| Claude, ChatGPT, Gemini, DeepSeek | Reference labels for the Item 1A change benchmark (Claude and Gemini label, DeepSeek decides disagreements blind; ChatGPT labels in an earlier protocol); a blind audit of 80 scored outputs; review of 150 sampled values in v0.5 (Claude sub-agents) | No human annotators were available; this is stated as a limitation, and these results are reported as automated |

Some benchmark questions (the hand-written paraphrases and the adversarial layer) were written with AI help; the
generated layer comes from fixed templates and a fixed seed.

## Prompts and inputs given

- To the coding assistant: the goal and constraints of each step in plain language (for example: the model
  only plans and code computes; freeze the benchmark and scorer before the single test run; refuse rather than
  estimate), followed by review of the resulting changes and results.
- To the system's own model: the prompts in [prompts.md](prompts.md).
- To the labelling models: the protocol and prompt in `data/eval/v0.2/item1a/` (for example
  `labels_external/prompt.md`).

## The author's own work

- Choice of use case, target user and scope (eight companies, fiscal 2023-2025, refusal policy).
- System design decisions: the model only plans and code computes; refuse rather than estimate; show the source
  of every figure.
- Evaluation design: held-out split, freezing benchmark and scorer before one test run, paired comparison,
  which failures count.
- Reading and interpreting the results, deciding what to fix and what to report as a limitation.
- Peer testing: recruiting the testers and collecting their feedback (the written summary was drafted with Claude
  Code from their messages).
- Giving the in-class presentation and recording the demo.

## How AI output was checked

- Code: the offline test suite and CI (which re-executes the frozen test run's 160 plans); the author ran the
  app and the evaluation.
- Numbers in the documentation come from saved result files in `results/`, not from a model's memory.
- Model-built references and audits are labelled as such and listed under Limitations, because they were not
  checked by people.
