# Agentic GIS Pipeline

The agent backend used in *Process Over Outcome: A Layered Framework for
Evaluating Agentic LLM Reliability in GIS Task Execution* (ICAART).

An LLM receives a natural-language spatial request and drives a stateful
workflow — database and schema discovery, an explicit plan, SQL validation,
execution, and, when needed, repair or replanning — before returning an answer.
Database access is mediated by a Model Context Protocol (MCP) tool layer, so
every tool call, SQL event, guard rejection, retry, and replan is recorded in a
single trace. The paper scores that trace, not just the final answer.

The companion **dataset** (the 30 benchmark tasks, the ground-truth
specifications, and the 7,800 per-run records) is published separately on the
Hugging Face Hub. This repository is the code that produced those runs.

## Layout

```
config.py                         env-backed configuration (no secrets in the file)
.env.example                      every variable config.py and the backend read
backend/
  evaluation/
    pipeline_runner.py            entry point: runs the benchmark for a model list
    agent_graph.py                the LangGraph agent loop and model routing
    agent_tools_node.py           tool-call execution node
    agent_models.py               ModelParams (per-run caps)
    reporting.py                  per-run result.json / logs.json assembly
    eval_server.py                read-only dashboard over stored results
    ground_truth.json             reference specification for B1-B30
    prompts/
      system_prompt.txt           the single shared system prompt
      agent_helpers.py            prompt loading and helpers
  mcp/
    server/                       discovery tools, step tools, geometry utilities
    client/                       MCP client used by the agent
  database/                       per-database connection routing
  embeddings/                     optional layer retrieval (inactive in the paper's runs)
  storage/                        Azure Blob sink for result.json / logs.json
  tools/                          auxiliary tools (routing via OpenRouteService)
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .            # or: pip install -r requirements from pyproject
cp .env.example .env        # then fill in
```

You need:

- **Ten PostGIS databases** built from the open Norwegian datasets listed in the
  paper's appendix (GeoNorge), one connection string each in `.env`.
- **Model endpoints** for the 13 evaluated models, routed by
  `backend/evaluation/agent_graph.py::get_model`:
  - `gpt-5-mini`, `DeepSeek-V3.2`, `Mistral-Large-3` — Azure AI Foundry
    (`AZURE_FOUNDRY_ENDPOINT`).
  - The nine open models (`gemma-4-31b-vllm`, `qwen2.5-32b-vllm`,
    `mistral-small-24b-vllm`, `qwen3-4b-vllm`, `qwen3-8b-vllm`,
    `qwen3-coder-30b-vllm`, `mistral-nemo-12b-vllm`, `gpt-oss-120b-vllm`,
    `llama-3.3-70b-fp8-vllm`) — a local **vLLM** server behind an
    OpenAI-compatible endpoint (`VLLM_ENDPOINT`). Serve each with
    `--served-model-name` equal to the model id; the Hugging Face checkpoint
    each id corresponds to is in the comment beside it in
    `config.py::AZURE_MODEL_DEPLOYMENT`. Quantisation and revision affect
    results, so pin them to match your run.
  - `functiongemma` — a local **Ollama** server.
- **Azure Blob Storage** for the per-run `result.json` and `logs.json`.

## Running the benchmark

`backend/evaluation/pipeline_runner.py::main` holds the run configuration used
for the paper: the 30 tasks, `no_embed_runs = 20`, `embed_runs = 0`, and

```python
ModelParams(
    temperature=0.0, max_tokens=2000, timeout=300, max_retries=0,
    max_iterations=50, max_plan_steps=10, max_replans=2,
    max_sql_repairs=2, max_step_retries=2,
    use_embeddings=True,          # overridden to False for the no-embedding runs
    tool_choice="auto",
)
```

Set `model_ids` to the models you want, then run the entry point with both the
repository root and `backend/evaluation/` on the path (the module mixes
package-qualified and flat imports):

```bash
PYTHONPATH="$PWD:$PWD/backend/evaluation" python backend/evaluation/pipeline_runner.py
```

Each model–task pair runs 20 times. Results land in Azure Blob under
`$STORAGE_VERSION`.

## Scoring

The three-layer scores, the 14 Layer 2 criteria, and the 10 workflow-stage
indicators are computed from the stored traces by the analysis scripts, which
live with the paper's figure and table code (see the paper's data/code
availability statement). The parsed per-run records are in the Hugging Face
dataset as `runs.parquet`.

## Reproducibility note

A byte-for-byte re-run is not expected: the managed model APIs drift, the
open models depend on the exact served weights and serving configuration, and
even at temperature 0 the runs are not fully deterministic — about 19% of
model–task conditions produced a split outcome across their 20 repeats. This
code is provided so the workflow, the guards, and the tool layer that generated
the published traces can be inspected and rebuilt, not as a fixed-output
harness.

## License

MIT for the code. The ground-truth specification (`ground_truth.json`) is
CC BY 4.0. The underlying Norwegian geodata is not redistributed here; see the
GeoNorge source pages in the paper's appendix.
