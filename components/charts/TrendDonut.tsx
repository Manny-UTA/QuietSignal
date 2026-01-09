"use client";

import { PieChart, Pie, Tooltip, ResponsiveContainer } from "recharts";

export function TrendDonut({
  increasingPct,
  stablePct,
  decreasingPct,
}: {
  increasingPct: number;
  stablePct: number;
  decreasingPct: number;
}) {
  const data = [
    { name: "Increasing", value: increasingPct },
    { name: "Stable", value: stablePct },
    { name: "Decreasing", value: decreasingPct },
  ];

  return (
    <div className="h-56 w-full">
      <ResponsiveContainer>
        <PieChart>
          <Tooltip formatter={(v: any) => `${v}%`} />
          <Pie data={data} dataKey="value" nameKey="name" innerRadius={55} outerRadius={80} />
        </PieChart>
      </ResponsiveContainer>
    </div>
  );
}
