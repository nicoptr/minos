import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Settings:
    polibench_api_url: str
    api_token: str
    poll_interval_seconds: float
    heartbeat_interval_seconds: float
    job_timeout_seconds: float
    work_dir: Path

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            polibench_api_url=os.environ["POLIBENCH_API_URL"].rstrip("/"),
            api_token=os.environ["MINOS_API_TOKEN"],
            poll_interval_seconds=float(os.environ.get("POLL_INTERVAL_SECONDS", 10)),
            heartbeat_interval_seconds=float(
                os.environ.get("HEARTBEAT_INTERVAL_SECONDS", 60)
            ),
            job_timeout_seconds=float(os.environ.get("JOB_TIMEOUT_SECONDS", 3600)),
            work_dir=Path(os.environ.get("WORK_DIR", "/tmp/minos")),
        )
