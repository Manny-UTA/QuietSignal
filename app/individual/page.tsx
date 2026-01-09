import Link from "next/link";
import { individualMock, msToHuman } from "@/lib/mockData";
import { MetricCard } from "@/components/MetricCard";
import { StatusPill } from "@/components/StatusPill";
import { Disclaimer } from "@/components/Disclaimer";
import { LatencyLineChart } from "@/components/charts/LatencyLineChart";

export default function IndividualPage() {
  const d = individualMock;

  return (
    <main className="mx-auto max-w-5xl p-6">
      <div className="flex items-center justify-between gap-4">
        <div>
          <div className="text-sm text-gray-500">Individual</div>
          <h1 className="text-2xl font-semibold">Your signals (private)</h1>
          <div className="mt-1 text-sm text-gray-600">
            Based on metadata only (timestamps/counts). No message content is read.
          </div>
        </div>

        <Link className="text-sm text-gray-600 hover:underline" href="/">
          Back to mode select
        </Link>
      </div>

      <div className="mt-6 grid gap-4 lg:grid-cols-3">
        <div className="rounded-2xl border bg-white p-4 shadow-sm lg:col-span-1">
          <div className="flex items-center justify-between">
            <div className="text-sm text-gray-500">Current status</div>
            <StatusPill trend={d.current.trend} />
          </div>

          <div className="mt-4 grid gap-3">
            <MetricCard label="Avg latency (7d)" value={msToHuman(d.current.avgMs)} />
            <MetricCard label="Median latency (7d)" value={msToHuman(d.current.medianMs)} />
            <MetricCard label="P90 latency (7d)" value={msToHuman(d.current.p90Ms)} />
            <MetricCard
              label="Change vs prev window"
              value={`${d.current.deltaPctVsPrev}%`}
              sub="Compared to the previous 7 days"
            />
          </div>
        </div>

        <div className="rounded-2xl border bg-white p-4 shadow-sm lg:col-span-2">
          <div className="text-sm text-gray-500">Response latency trend</div>
          <div className="mt-1 text-lg font-semibold">Rolling 7-day window</div>
          <div className="mt-4">
            <LatencyLineChart data={d.series} />
          </div>
          <div className="mt-2 text-xs text-gray-500">
            Lines shown are derived from response timestamps only.
          </div>
        </div>
      </div>

      <div className="mt-4 grid gap-4 lg:grid-cols-3">
        <div className="rounded-2xl border bg-white p-4 shadow-sm lg:col-span-2">
          <div className="text-sm text-gray-500">AI explanation (demo)</div>
          <div className="mt-2 text-lg font-semibold">{d.aiExplanation.summary}</div>

          <ul className="mt-3 list-disc pl-5 text-sm text-gray-700">
            {d.aiExplanation.details.map((x) => (
              <li key={x}>{x}</li>
            ))}
          </ul>

          <div className="mt-3 rounded-xl bg-gray-50 p-3 text-sm text-gray-700">
            <span className="font-medium">Suggested next step:</span>{" "}
            {d.aiExplanation.suggestedNextStep}
          </div>
        </div>

        <Disclaimer text="QuietSignal is not a medical or diagnostic tool. This is not a diagnosis." />
      </div>
    </main>
  );
}
