from pathlib import Path
from datetime import datetime
from typing import List

from incidentpulse.models import LogEvent


def parse_log_line(line: str) -> LogEvent:
    parts = line.strip().split()

    timestamp = datetime.fromisoformat(parts[0].replace("Z", "+00:00"))
    level = parts[1]
    service = parts[2]

    latency = None
    for part in parts:
        if part.startswith("latency_ms="):
            latency = int(part.split("=")[1])

    message = " ".join(parts[3:])

    return LogEvent(
        timestamp=timestamp,
        level=level,
        service=service,
        message=message,
        latency_ms=latency,
    )


def ingest_logs(path: Path) -> List[LogEvent]:
    events: List[LogEvent] = []

    for file in path.glob("*.log"):
        with file.open() as f:
            for line in f:
                events.append(parse_log_line(line))

    return events
