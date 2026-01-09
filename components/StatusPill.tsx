import type { Trend } from "@/lib/mockData";

const map = {
  increasing: {
    label: "Increasing",
    cls: "bg-amber-100 text-amber-900 border-amber-200",
  },
  stable: {
    label: "Stable",
    cls: "bg-emerald-100 text-emerald-900 border-emerald-200",
  },
  decreasing: {
    label: "Decreasing",
    cls: "bg-sky-100 text-sky-900 border-sky-200",
  },
} as const;

export function StatusPill({ trend }: { trend: Trend }) {
  const t = map[trend];
  return (
    <span
      className={`inline-flex items-center gap-2 rounded-full border px-3 py-1 text-sm ${t.cls}`}
    >
      <span className="h-2 w-2 rounded-full bg-current opacity-60" />
      {t.label}
    </span>
  );
}
