from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class LogEvent(BaseModel):
    timestamp: datetime
    level: str
    service: str
    message: str
    latency_ms: Optional[int] = None
