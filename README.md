# Data Reliability AI

Agentic incident response and reliability engineering
for distributed data pipelines.

## Objectives

- Build and operate real-time and batch data pipelines.
- Monitor infrastructure health and service reliability.
- Automate incident investigation and root cause analysis.
- Validate recovery through controlled fault injection.
- Evaluate performance using reproducible benchmarks.

## Prerequisites

- Python 3.12+
- uv
- Docker and Docker Compose

## Development

    uv sync
    uv run data-reliability-ai

## Event Ingestion

- Validated event contracts using Pydantic.
- Reproducible synthetic workloads using seeded random generation.
- Memory-efficient event generation using Python iterators.
- Automated validation of event schemas and generator behavior.

## Testing

```bash
uv run pytest -v
uv run ruff check .
uv run ruff format --check .
```

## Status

Under active development.