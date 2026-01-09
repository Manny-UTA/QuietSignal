from typing import Dict, Any
import json
import os

from openai import AzureOpenAI


DISCLAIMER = "This is not a medical diagnosis."


def _fallback_explanation(signal_summary: Dict[str, Any]) -> Dict[str, Any]:
    """Deterministic fallback if Azure OpenAI is unavailable."""
    signals = signal_summary.get("signals", {})
    drivers = []
    recommendations = []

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
        return {
            "risk_level": "low",
            "confidence": 0.30,
            "drivers": [],
            "recommendations": [],
            "disclaimer": DISCLAIMER
        }

    return {
        "risk_level": "moderate" if len(drivers) == 1 else "elevated",
        "confidence": 0.55 if len(drivers) == 1 else 0.75,
        "drivers": drivers,
        "recommendations": list(set(recommendations)),
        "disclaimer": DISCLAIMER
    }


def generate_burnout_explanation(signal_summary: Dict[str, Any]) -> Dict[str, Any]:
    """Azure OpenAI–powered burnout risk explanation with safe fallback."""

    try:
        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        )

        system_prompt = (
            "You are an enterprise AI assistant that analyzes aggregated behavioral "
            "signals to assess burnout risk.\n\n"
            "Rules:\n"
            "- Do NOT diagnose medical or mental health conditions\n"
            "- Use cautious language such as 'may indicate' or 'potentially suggests'\n"
            "- Base conclusions ONLY on the provided signals\n"
            "- Do NOT invent missing data\n"
            "- Output MUST be valid JSON\n"
            "- Always include the disclaimer exactly as provided\n"
        )

        user_prompt = (
            "Given the following aggregated behavioral signals:\n\n"
            f"{json.dumps(signal_summary, indent=2)}\n\n"
            "Return a JSON object with:\n"
            "- risk_level: \"low\", \"moderate\", or \"elevated\"\n"
            "- confidence: number between 0 and 1\n"
            "- drivers: array of short explanations tied to the signals\n"
            "- recommendations: array of workplace-safe suggestions\n"
            "- disclaimer: \"This is not a medical diagnosis.\""
        )

        response = client.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.2
        )

        output = json.loads(response.choices[0].message.content)
        return output

    except Exception as e:
        # Safe, explainable fallback
        return _fallback_explanation(signal_summary)


if __name__ == "__main__":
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

    result = generate_burnout_explanation(example_input)
    print(json.dumps(result, indent=2))
