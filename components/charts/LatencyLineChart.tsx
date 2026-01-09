"use client";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts";
import { msToHuman } from "@/lib/mockData";

type Row = { date: string; avgMs: number; p90Ms?: number; medianMs?: number };

export function LatencyLineChart({ data }: { data: Row[] }) {
  const hasP90 = data.some((d) => typeof d.p90Ms === "number");
  const hasMedian = data.some((d) => typeof d.medianMs === "number");

  return (
    <div className="h-64 w-full">
      <ResponsiveContainer>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="date" tick={{ fontSize: 12 }} />
          <YAxis tick={{ fontSize: 12 }} tickFormatter={(v) => msToHuman(Number(v))} />
          <Tooltip formatter={(v: any) => msToHuman(Number(v))} />
          <Line type="monotone" dataKey="avgMs" strokeWidth={2} dot={false} />
          {hasP90 ? <Line type="monotone" dataKey="p90Ms" strokeWidth={2} dot={false} /> : null}
          {hasMedian ? (
            <Line type="monotone" dataKey="medianMs" strokeWidth={2} dot={false} />
          ) : null}
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
