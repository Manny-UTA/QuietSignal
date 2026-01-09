export type Trend = "increasing" | "stable" | "decreasing";

export const individualMock = {
  userId: "demo-user",
  windowDays: 7,
  current: {
    avgMs: 184000,
    medianMs: 92000,
    p90Ms: 420000,
    trend: "increasing" as Trend,
    deltaPctVsPrev: 18,
  },
  series: [
    { date: "2026-01-02", avgMs: 110000, p90Ms: 260000, medianMs: 60000 },
    { date: "2026-01-03", avgMs: 120000, p90Ms: 280000, medianMs: 65000 },
    { date: "2026-01-04", avgMs: 135000, p90Ms: 300000, medianMs: 70000 },
    { date: "2026-01-05", avgMs: 150000, p90Ms: 340000, medianMs: 78000 },
    { date: "2026-01-06", avgMs: 165000, p90Ms: 370000, medianMs: 85000 },
    { date: "2026-01-07", avgMs: 175000, p90Ms: 400000, medianMs: 90000 },
    { date: "2026-01-08", avgMs: 184000, p90Ms: 420000, medianMs: 92000 },
  ],
  aiExplanation: {
    summary:
      "Your response latency has increased over the past week compared to the previous week.",
    details: [
      "Average latency is up 18% vs the prior 7-day window.",
      "The 90th percentile is rising, suggesting occasional long delays.",
      "This can reflect workload, context switching, or reduced recovery time.",
    ],
    suggestedNextStep:
      "Consider a quick personal check-in: are you overloaded, or missing breaks?",
  },
  disclaimer: "QuietSignal is not a medical or diagnostic tool.",
};

export const managerMock = {
  teamId: "demo-team",
  windowDays: 7,
  teamCurrent: {
    avgMs: 142000,
    medianMs: 76000,
    p90Ms: 330000,
    trendDistribution: { increasingPct: 35, stablePct: 55, decreasingPct: 10 },
  },
  teamSeries: [
    { date: "2026-01-02", avgMs: 118000 },
    { date: "2026-01-03", avgMs: 121000 },
    { date: "2026-01-04", avgMs: 130000 },
    { date: "2026-01-05", avgMs: 136000 },
    { date: "2026-01-06", avgMs: 139000 },
    { date: "2026-01-07", avgMs: 141000 },
    { date: "2026-01-08", avgMs: 142000 },
  ],
  privacy: {
    noIndividualVisibility: true,
    minimumAggregationThreshold: 5,
    notes:
      "Manager view is anonymized and aggregated. No individual drill-down is available.",
  },
};

export function msToHuman(ms: number) {
  if (ms < 1000) return `${ms} ms`;
  const mins = ms / 60000;
  if (mins < 60) return `${mins.toFixed(1)} min`;
  const hrs = mins / 60;
  return `${hrs.toFixed(1)} hr`;
}
