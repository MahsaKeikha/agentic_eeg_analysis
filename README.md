# Agentic EEG Analysis

**F64 | L3 Gold Standard | v1.0**

A standalone governed multi-agent research workflow for EEG data quality review, preprocessing planning, artifact assessment, feature-analysis support, non-diagnostic interpretation support, and qualified human review.

## Authority boundary

This system supports EEG research and engineering workflows only. It does not diagnose epilepsy or other conditions, make treatment decisions, recommend medication, provide clinical clearance, or replace qualified EEG/clinical interpretation.

## Core agents

- [`data_quality_agent.py`](AGENTS/data_quality_agent.py)
- [`preprocessing_agent.py`](AGENTS/preprocessing_agent.py)
- [`artifact_review_agent.py`](AGENTS/artifact_review_agent.py)
- [`feature_analysis_agent.py`](AGENTS/feature_analysis_agent.py)
- [`interpretation_support_agent.py`](AGENTS/interpretation_support_agent.py)
- [`human_review_agent.py`](AGENTS/human_review_agent.py)

## Gold-standard governance gates

The workflow fails closed when EEG data provenance is unverified, channel or sampling metadata is incomplete, preprocessing is undocumented, artifact review is incomplete, feature validation is incomplete, artifact burden is high, a possible seizure pattern lacks expert EEG review, clinical interpretation/treatment authority is requested, or qualified human approval is absent.

Patient-specific use always requires qualified human approval. Autonomous diagnosis and treatment authority are explicitly disabled.

## Architecture

[`AGENTS/`](AGENTS/) | [`TOOLS/`](TOOLS/) | [`SKILLS/`](SKILLS/) | [`orchestration/`](orchestration/) | [`memory/`](memory/) | [`state/`](state/) | [`schemas/`](schemas/) | [`prompts/`](prompts/) | [`config/`](config/) | [`safety/`](safety/) | [`observability/`](observability/) | [`evals/`](evals/) | [`benchmarks/`](benchmarks/) | [`examples/`](examples/) | [`tests/`](tests/) | [`docs/`](docs/)

## Verification

CI runs on Python 3.10, 3.11, and 3.12 and executes correctness linting, pytest, the held-out governance suite, the example, and the smoke run.

```bash
ruff check .
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

## Run

```bash
python run.py
```
