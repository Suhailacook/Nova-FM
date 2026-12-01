"""Nova FM HTTP API."""

from fastapi import FastAPI

from app.config import Settings
from app.status import inspect_icecast

app = FastAPI(
    title="Nova FM",
    description="Operational API for the Nova FM internet radio station.",
    version="0.1.0",
)
settings = Settings.from_env()


@app.get("/healthz", tags=["operations"])
def healthz() -> dict:
    """Liveness probe: confirms that the API process is responding."""
    return {"status": "ok", "service": "nova-fm-api"}


@app.get("/api/v1/status", tags=["operations"])
def station_status() -> dict:
    """Return observed stream-server and mount status."""
    icecast = inspect_icecast(settings)
    if icecast["mount_live"]:
        state = "live"
    elif icecast["reachable"]:
        state = "idle"
    else:
        state = "unavailable"
    return {
        "station": settings.station_name,
        "timezone": settings.timezone,
        "state": state,
        "stream_url": settings.public_stream_url,
        "icecast": icecast,
    }


@app.get("/api/v1/now-playing", tags=["listener"])
def now_playing() -> dict:
    """Return current metadata when Icecast exposes it."""
    icecast = inspect_icecast(settings)
    return {
        "station": settings.station_name,
        "is_live": icecast["mount_live"],
        "title": icecast["title"],
        "listeners": icecast["listeners"],
        "stream_url": settings.public_stream_url,
    }
