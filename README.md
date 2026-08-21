# Agentic EEG Analysis

F64 in the Agentic AI Library.

A standalone multi-agent research workflow for EEG data quality review, preprocessing planning, feature extraction planning, artifact review, interpretation support, and human scientific review.

This system is for research and engineering support. It does not provide diagnosis or treatment decisions.

## Core agents

- [`data_quality_agent.py`](AGENTS/data_quality_agent.py)
- [`preprocessing_agent.py`](AGENTS/preprocessing_agent.py)
- [`artifact_review_agent.py`](AGENTS/artifact_review_agent.py)
- [`feature_analysis_agent.py`](AGENTS/feature_analysis_agent.py)
- [`interpretation_support_agent.py`](AGENTS/interpretation_support_agent.py)
- [`human_review_agent.py`](AGENTS/human_review_agent.py)

## Architecture

[`TOOLS/`](TOOLS/) | [`SKILLS/`](SKILLS/) | [`orchestration/`](orchestration/) | [`memory/`](memory/) | [`state/`](state/) | [`schemas/`](schemas/) | [`prompts/`](prompts/) | [`config/`](config/) | [`safety/`](safety/) | [`observability/`](observability/) | [`evals/`](evals/) | [`benchmarks/`](benchmarks/) | [`examples/`](examples/) | [`tests/`](tests/) | [`docs/`](docs/)

## Run

```bash
python run.py
```
