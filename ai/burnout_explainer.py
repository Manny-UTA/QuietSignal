from typing import Dict, Any
import json


DISCLAIMER = "This is not a medical diagnosis."


def generate_burnout_explanation(signal_summary: Dict[str, Any]) -> Dict[str, Any]:
    """
    Converts aggregated behavioral signals into an explainable burnout risk assessment.
    This function does NOT diagnose medical conditions.
    """

    signals = signal_summary.get("signals", {})

    drivers = []
    recommendations = []

    # Simple deterministic logic for MVP (LLM will replace this later)
    if signals.get("latency_trend_pct", 0) > 30:
        drivers.append(
            f"Response latency increased {signals['latency_trend_pct']}% compared to the previous period."
        )
        recommendations.append("Consider scheduling focused work time.")

    if signals.get("sentiment_trend") == "downward":
        drivers.append("Negative sentiment trend detected in written communication.")
        recommendations.append("Check in on workload balance and priorities.")

    if signals.get("calendar_load_hours_per_week", 0) > 45:
        drivers.append("Meeting load remains consistently high compared to baseline.")
        recommendations.append("Review and reduce non-essential meetings.")

    if len(drivers) == 0:
        risk_level = "low"
        confidence = 0.30
    elif len(drivers) == 1:
        risk_level = "moderate"
        confidence = 0.55
    else:
        risk_level = "elevated"
        confidence = 0.75

    return {
        "risk_level": risk_level,
        "confidence": confidence,
        "drivers": drivers,
        "recommendations": list(set(recommendations)),
        "disclaimer": DISCLAIMER
    }


if __name__ == "__main__":
    # Simple local test
    example_input = {
        "user_id": "u123",
        "window_days": 14,
        "signals": {
            "avg_response_latency_sec": 320,
            "p90_response_latency_sec": 680,
            "latency_trend_pct": 38,
            "calendar_load_hours_per_week": 48,
            "calendar_trend_pct": 20,
            "sentiment_avg": -0.22,
            "sentiment_trend": "downward"
        }
    }

    output = generate_burnout_explanation(example_input)
    print(json.dumps(output, indent=2))
