"""Environment-backed configuration for the Nova FM service."""

from dataclasses import dataclass
import os


def _positive_float(name: str, default: float) -> float:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        value = float(raw)
    except ValueError as exc:
        raise ValueError(f"{name} must be a number") from exc
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")
    return value


def _port(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer") from exc
    if not 1 <= value <= 65535:
        raise ValueError(f"{name} must be between 1 and 65535")
    return value


@dataclass(frozen=True)
class Settings:
    station_name: str
    timezone: str
    icecast_host: str
    icecast_port: int
    icecast_mount: str
    icecast_status_path: str
    icecast_timeout_seconds: float
    public_stream_url: str

    @classmethod
    def from_env(cls) -> "Settings":
        mount = os.getenv("NOVA_FM_MOUNT", "/nova-fm.mp3").strip()
        if not mount.startswith("/"):
            mount = f"/{mount}"
        return cls(
            station_name=os.getenv("NOVA_FM_NAME", "Nova FM").strip() or "Nova FM",
            timezone=os.getenv("NOVA_FM_TIMEZONE", "Asia/Amman").strip(),
            icecast_host=os.getenv("ICECAST_HOST", "127.0.0.1").strip(),
            icecast_port=_port("ICECAST_PORT", 8000),
            icecast_mount=mount,
            icecast_status_path=os.getenv(
                "ICECAST_STATUS_PATH", "/status-json.xsl"
            ).strip(),
            icecast_timeout_seconds=_positive_float(
                "ICECAST_TIMEOUT_SECONDS", 2.0
            ),
            public_stream_url=os.getenv(
                "NOVA_FM_PUBLIC_URL",
                f"http://127.0.0.1:8000{mount}",
            ).strip(),
        )
