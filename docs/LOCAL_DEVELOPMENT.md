# Local Development

## Requirements

- Python 3.11 or newer
- Git
- A computer that can remain powered on during local broadcast testing

Icecast, Liquidsoap, and FFmpeg are introduced in Milestone 1. Their installation instructions will be specific to the selected host operating system.

## Start the API

From the repository root:

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install the project:

```bash
python -m pip install -e ".[dev]"
```

Copy `.env.example` to `.env` and adjust values for the local Icecast server.

Run the API:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8080
```

Open:

- `http://127.0.0.1:8080/healthz`
- `http://127.0.0.1:8080/api/v1/status`
- `http://127.0.0.1:8080/api/v1/now-playing`
- `http://127.0.0.1:8080/docs`

The API may report Icecast as unavailable until the server is installed and running. This is expected and must not be interpreted as a live broadcast.

## Run tests

```bash
pytest
```

## Important

The API currently observes Icecast; it does not yet start or control Liquidsoap, manage a broadcast queue, or generate audio. Those are Milestone 1 and later tasks.
