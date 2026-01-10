from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass(frozen=True)
class Window:
    start: datetime
    end: datetime


@dataclass
class ResponseLatencySignals:
    avg_latency_min: float
    p90_latency_min: float
    median_latency_min: float
    volume_replies: int
    trend_ratio_vs_prev: Optional[float]  # avg_current / avg_previous
    trend_label: str  # "increasing" | "stable" | "decreasing"


@dataclass
class UserSignalOutput:
    user_id: str
    window: Window
    response_latency: ResponseLatencySignals
