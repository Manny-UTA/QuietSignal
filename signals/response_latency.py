from __future__ import annotations

from datetime import datetime, timezone, timedelta
from typing import Optional, Tuple

import numpy as np
import pandas as pd

from signal_engine.config import WINDOW_DAYS
from signal_engine.schemas import Window, ResponseLatencySignals, UserSignalOutput

REQUIRED_COLUMNS = {"user_id", "message_sent_at", "reply_received_at"}


def load_messages_csv(path: str) -> pd.DataFrame:
    """
    Load message metadata CSV and compute latency in minutes.

    Expected columns:
      - user_id
      - message_sent_at (ISO timestamp)
      - reply_received_at (ISO timestamp)
    """
    df = pd.read_csv(path)

    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns in CSV: {sorted(missing)}")

    df["message_sent_at"] = pd.to_datetime(df["message_sent_at"], utc=True, errors="coerce")
    df["reply_received_at"] = pd.to_datetime(df["reply_received_at"], utc=True, errors="coerce")
    df = df.dropna(subset=["user_id", "message_sent_at", "reply_received_at"]).copy()

    df["latency_min"] = (df["reply_received_at"] - df["message_sent_at"]).dt.total_seconds() / 60.0
    return df


def default_windows(now: Optional[datetime] = None) -> Tuple[Window, Window]:
    """
    Returns (previous_window, current_window), each WINDOW_DAYS long.
    """
    if now is None:
        now = datetime.now(timezone.utc)

    cur_end = now
    cur_start = cur_end - timedelta(days=WINDOW_DAYS)

    prev_end = cur_start
    prev_start = prev_end - timedelta(days=WINDOW_DAYS)

    return Window(prev_start, prev_end), Window(cur_start, cur_end)


def compute_response_latency_for_user(
    df: pd.DataFrame,
    user_id: str,
    window: Window,
    prev_window: Optional[Window] = None,
) -> UserSignalOutput:
    """
    Compute response latency stats for a user within a window,
    plus trend vs previous window.
    """
    cur = df[
        (df["user_id"] == user_id)
        & (df["message_sent_at"] >= window.start)
        & (df["message_sent_at"] < window.end)
    ].copy()

    if cur.empty:
        signals = ResponseLatencySignals(
            avg_latency_min=0.0,
            p90_latency_min=0.0,
            median_latency_min=0.0,
            volume_replies=0,
            trend_ratio_vs_prev=None,
            trend_label="stable",
        )
        return UserSignalOutput(user_id=user_id, window=window, response_latency=signals)

    lat = cur["latency_min"].to_numpy()
    avg = float(np.mean(lat))
    med = float(np.median(lat))
    p90 = float(np.percentile(lat, 90))

    ratio = None
    if prev_window is not None:
        prev = df[
            (df["user_id"] == user_id)
            & (df["message_sent_at"] >= prev_window.start)
            & (df["message_sent_at"] < prev_window.end)
        ].copy()
        if not prev.empty:
            prev_avg = float(np.mean(prev["latency_min"].to_numpy()))
            if prev_avg > 0:
                ratio = avg / prev_avg

    # Simple trend label
    if ratio is None:
        label = "stable"
    elif ratio >= 1.10:
        label = "increasing"
    elif ratio <= 0.90:
        label = "decreasing"
    else:
        label = "stable"

    signals = ResponseLatencySignals(
        avg_latency_min=avg,
        p90_latency_min=p90,
        median_latency_min=med,
        volume_replies=int(cur.shape[0]),
        trend_ratio_vs_prev=ratio,
        trend_label=label,
    )

    return UserSignalOutput(user_id=user_id, window=window, response_latency=signals)
