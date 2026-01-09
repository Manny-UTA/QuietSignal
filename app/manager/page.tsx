import Link from "next/link";
import { managerMock, msToHuman } from "@/lib/mockData";
import { MetricCard } from "@/components/MetricCard";
import { PrivacyBanner } from "@/components/PrivacyBanner";
import { TrendDonut } from "@/components/charts/TrendDonut";
import { LatencyLineChart } from "@/components/charts/LatencyLineChart";

export default function ManagerPage() {
  const d = managerMock;

  return (
    <main className="mx-auto max-w-5xl p-6">
      <div className="flex items-center justify-between gap-4">
        <div>
          <div className="text-sm text-gray-500">Manager</div>
          <h1 className="text-2xl font-semibold">Team signals (aggregated only)</h1>
          <div className="mt-1 text-sm text-gray-600">
            No individual visibility. No drill-down. Metadata only.
          </div>
        </div>

        <Link className="text-sm text-gray-600 hover:underline" href="/">
          Back to mode select
        </Link>
      </div>

      <div className="mt-6">
        <PrivacyBanner
          title="Privacy guardrails"
          bullets={[
            "No message content is read — metadata only (timestamps, counts).",
            "This view is aggregated + anonymized. No individual drill-down exists.",
            `Aggregation threshold: minimum team size ${d.privacy.minimumAggregationThreshold}+.`,
          ]}
        />
      </div>

      <div className="mt-4 grid gap-4 lg:grid-cols-3">
        <MetricCard label="Team avg latency (7d)" value={msToHuman(d.teamCurrent.avgMs)} />
        <MetricCard label="Team median latency (7d)" value={msToHuman(d.teamCurrent.medianMs)} />
        <MetricCard label="Team p90 latency (7d)" value={msToHuman(d.teamCurrent.p90Ms)} />
      </div>

      <div className="mt-4 grid gap-4 lg:grid-cols-2">
        <div className="rounded-2xl border bg-white p-4 shadow-sm">
          <div className="text-sm text-gray-500">Trend distribution</div>
          <div className="mt-1 text-lg font-semibold">Percent of team by trend</div>
          <TrendDonut
            increasingPct={d.teamCurrent.trendDistribution.increasingPct}
            stablePct={d.teamCurrent.trendDistribution.stablePct}
            decreasingPct={d.teamCurrent.trendDistribution.decreasingPct}
          />
          <div className="mt-2 text-xs text-gray-500">
            Aggregated only. No individual-level breakdown is available.
          </div>
        </div>

        <div className="rounded-2xl border bg-white p-4 shadow-sm">
          <div className="text-sm text-gray-500">Team trend over time</div>
          <div className="mt-1 text-lg font-semibold">Avg response latency (7d)</div>
          <LatencyLineChart data={d.teamSeries as any} />
          <div className="mt-2 text-xs text-gray-500">{d.privacy.notes}</div>
        </div>
      </div>
    </main>
  );
}
