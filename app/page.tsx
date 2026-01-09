import Link from "next/link";

export default function Home() {
  return (
    <main className="mx-auto max-w-4xl p-6">
      <div className="rounded-3xl border bg-white p-8 shadow-sm">
        <div className="text-sm text-gray-500">QuietSignal (MVP Demo)</div>
        <h1 className="mt-2 text-3xl font-semibold">
          Privacy-first early burnout signals — from metadata only
        </h1>
        <p className="mt-3 text-gray-700">
          QuietSignal analyzes behavioral metadata (timestamps, counts) to detect early changes.
          It does <span className="font-medium">not</span> read message content.
        </p>

        <div className="mt-6 grid gap-3 sm:grid-cols-2">
          <Link
            className="rounded-2xl border bg-gray-900 p-4 text-white shadow-sm hover:opacity-90"
            href="/individual"
          >
            <div className="text-sm opacity-80">Private</div>
            <div className="text-lg font-semibold">Individual Dashboard</div>
            <div className="mt-1 text-sm opacity-80">
              See your response latency trend + explanation.
            </div>
          </Link>

          <Link
            className="rounded-2xl border bg-white p-4 shadow-sm hover:bg-gray-50"
            href="/manager"
          >
            <div className="text-sm text-gray-500">Aggregated</div>
            <div className="text-lg font-semibold">Manager Dashboard</div>
            <div className="mt-1 text-sm text-gray-600">
              Team-level metrics only. No individual drill-down.
            </div>
          </Link>
        </div>

        <div className="mt-6 text-xs text-gray-500">
          Demo note: data is mocked for Round 1. End-to-end flow is preserved.
        </div>
      </div>
    </main>
  );
}
