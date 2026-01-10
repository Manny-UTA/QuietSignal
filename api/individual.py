from __future__ import annotations

from dataclasses import asdict
from datetime import datetime, timezone, timedelta
from typing import Any, Dict, Optional, List

import pandas as pd

from signal_engine.config import WINDOW_DAYS
from signal_engine.signals.response_latency import (
    load_messages_csv,
    default_windows,
    compute_response_latency_for_user,
)
# If you already have a list_users() helper, you can import it too.
# from signal_engine.signals.response_latency import list_users


def _minutes_to_ms(x_min: float) -> int:
    """Convert minutes (float) -> milliseconds (int) for frontend contract."""
    return int(round(x_min * 60_000))


def _ratio_to_delta_pct(ratio: Optional[float]) -> float:
    """
    Convert ratio vs previous window (e.g., 1.2) -> delta percent (20.0).
    If ratio is None, return 0.0 for demo stability.
    """
    if ratio is None:
        return 0.0
    return round((ratio - 1.0) * 100.0, 2)


def _daily_series_for_user(
    df: pd.DataFrame,
    user_id: str,
    window_days: int,
    now: Optional[datetime] = None,
) -> List[Dict[str, Any]]:
    """
    Build daily time-series for last N days:
    [{ date: YYYY-MM-DD, avgMs, p90Ms, medianMs }]
    """
    if now is None:
        now = datetime.now(timezone.utc)

    start = now - timedelta(days=window_days)
    user_df = df[(df["user_id"] == user_id) & (df["message_sent_at"] >= start) & (df["message_sent_at"] < now)].copy()

    if user_df.empty:
        # Return empty series instead of fabricated numbers
        return []

    # Group by day (UTC)
    user_df["date"] = user_df["message_sent_at"].dt.strftime("%Y-%m-%d")

    series = []
    for day, g in user_df.groupby("date"):
        lat = g["latency_min"].to_numpy()
        avg = float(lat.mean())
        med = float(pd.Series(lat).median())
        p90 = float(pd.Series(lat).quantile(0.90))
        series.append(
            {
                "date": day,
                "avgMs": _minutes_to_ms(avg),
                "p90Ms": _minutes_to_ms(p90),
                "medianMs": _minutes_to_ms(med),
            }
        )

    # Sort ascending by date
    series.sort(key=lambda x: x["date"])
    return series


def get_individual_payload(
    user_id: str = "demo-user",
    messages_csv_path: str = "data/mock/messages.csv",
    window_days: int = WINDOW_DAYS,
) -> Dict[str, Any]:
    """
    Returns the exact frontend contract for the Individual dashboard.

    Contract:
    {
      "userId": "...",
      "windowDays": 7,
      "current": { avgMs, medianMs, p90Ms, trend, deltaPctVsPrev },
      "series": [...],
      "aiExplanation": { summary, details, suggestedNextStep }
    }
    """
    # 1) Load data (CSV -> dataframe with latency_min)
    df = load_messages_csv(messages_csv_path)

    # 2) Compute current + previous windows (7d rolling)
    prev_w, cur_w = default_windows()

    # 3) Compute response latency signals for this user
    out = compute_response_latency_for_user(df, user_id, cur_w, prev_window=prev_w)
    sig = out.response_latency  # ResponseLatencySignals dataclass

    # 4) Convert to frontend fields (ms + deltaPct)
    current = {
        "avgMs": _minutes_to_ms(sig.avg_latency_min),
        "medianMs": _minutes_to_ms(sig.median_latency_min),
        "p90Ms": _minutes_to_ms(sig.p90_latency_min),
        "trend": sig.trend_label,
        "deltaPctVsPrev": _ratio_to_delta_pct(sig.trend_ratio_vs_prev),
    }

    # 5) Build daily series (last 7 days)
    series = _daily_series_for_user(df, user_id, window_days)

    # 6) Stub AI explanation for now (Member C can replace later)
    ai_explanation = {
        "summary": "Based on recent response patterns, there may be early signs of increased load.",
        "details": [
            "Response times changed compared to the previous week.",
            "This is based on metadata only (timestamps), not message content.",
        ],
        "suggestedNextStep": "Consider a lighter schedule, short breaks, or checking in with yourself this week.",
    }

    return {
        "userId": user_id,
        "windowDays": window_days,
        "current": current,
        "series": series,
        "aiExplanation": ai_explanation,
    }
