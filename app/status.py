"""Read-only Icecast status inspection.

The API reports only what it can observe. A reachable Icecast server does not
necessarily mean that a source is actively broadcasting.
"""

import json
from urllib.error import URLError
from urllib.request import urlopen


def _sources_from_payload(payload: dict) -> list[dict]:
    stats = payload.get("icestats", {})
    source = stats.get("source", [])
    if isinstance(source, dict):
        return [source]
    if isinstance(source, list):
        return [item for item in source if isinstance(item, dict)]
    return []


def inspect_icecast(settings) -> dict:
    url = (
        f"http://{settings.icecast_host}:{settings.icecast_port}"
        f"{settings.icecast_status_path}"
    )
    result = {
        "reachable": False,
        "mount_live": False,
        "mount": settings.icecast_mount,
        "listeners": None,
        "title": None,
        "error": None,
    }
    try:
        with urlopen(url, timeout=settings.icecast_timeout_seconds) as response:
            payload = json.loads(response.read().decode("utf-8"))
        result["reachable"] = True
        for source in _sources_from_payload(payload):
            mount = source.get("listenurl") or source.get("mount")
            if mount and mount.rstrip("/").endswith(settings.icecast_mount):
                result["mount_live"] = True
                listeners = source.get("listeners")
                if isinstance(listeners, int) and listeners >= 0:
                    result["listeners"] = listeners
                result["title"] = source.get("title") or source.get("yp_currently_playing")
                break
    except (OSError, URLError, TimeoutError, ValueError, json.JSONDecodeError) as exc:
        result["error"] = str(exc)
    return result
