# Minos

Evaluation service for [Polibench](https://github.com/nicoptr/polibench).

Minos polls Polibench for evaluation jobs, rebuilds the train/validation/test split of the
declared pipeline with DataRec, evaluates the uploaded recommendations with Elliot and
sends the resulting metrics back to Polibench.

## Configuration

| Variable | Default | |
|---|---|---|
| `POLIBENCH_API_URL` | | Base URL of the Polibench API, e.g. `http://backend:8000/api/v1` |
| `MINOS_API_TOKEN` | | Token shared with Polibench |
| `POLL_INTERVAL_SECONDS` | `10` | Wait between two claims when the queue is empty |
| `HEARTBEAT_INTERVAL_SECONDS` | `60` | Lease renewal while a job is running |
| `JOB_TIMEOUT_SECONDS` | `3600` | Hard limit for a single evaluation |
| `WORK_DIR` | `/tmp/minos` | Scratch directory for job files |

## Development

```bash
uv sync
uv run pytest
uv run pre-commit install
```
