# Common tasks. Needs uv (https://docs.astral.sh/uv/); `make setup` installs everything from uv.lock.
.PHONY: setup data test lint gate eval-replay web mcp trace-ui docs check

setup:            ## install the package and all extras from the lockfile
	uv sync --frozen --all-extras

data:             ## download the SEC data (8 filers, about 60 MB)
	uv run secqa setup

test:             ## offline test suite (no network, no model)
	uv run pytest -q

lint:
	uv run ruff check src tests

gate:             ## evaluation replay gate only: frozen plans re-executed by the current engine
	uv run pytest -q tests/test_eval_replay.py

eval-replay:      ## the same gate on the full downloaded data, with a printed report
	uv run python -m secqa.evaluation.replay_gate

docs:             ## regenerate docs/prompts.md and the per-question table
	uv run python -m secqa.prompts_doc
	uv run python -m secqa.evaluation.export_table

web:              ## build the front end and start the web app on :7860
	cd web && npm ci && npm run build
	uv run secqa web

mcp:              ## MCP server on stdio
	uv run secqa mcp

trace-ui:         ## local Phoenix on :6006 (separate environment); then run with SECQA_TRACE=otlp
	uvx --from arize-phoenix phoenix serve

check: lint test  ## what CI runs, minus the front-end build
