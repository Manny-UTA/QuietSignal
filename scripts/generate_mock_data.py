from __future__ import annotations

from datetime import datetime, timedelta, timezone
import random
import csv
from pathlib import Path

OUT_PATH = Path("signal_engine/data/mock/messages.csv")

USERS = ["u1", "u2", "u3", "u4", "u5"]

def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    now = datetime.now(timezone.utc).replace(hour=12, minute=0, second=0, microsecond=0)
    start = now - timedelta(days=14)

    rows = []
    for day in range(14):
        day_base = start + timedelta(days=day)

        for user in USERS:
            # 6–14 messages per day per user
            n = random.randint(6, 14)
            for _ in range(n):
                sent = day_base + timedelta(minutes=random.randint(0, 60 * 10))

                # Make u2 gradually “worse” over time for a visible trend
                base_min = 8 if user != "u2" else 8 + (day * 0.8)
                latency_min = max(1, random.gauss(base_min, 2))

                reply = sent + timedelta(minutes=float(latency_min))
                rows.append([user, sent.isoformat(), reply.isoformat()])

    with OUT_PATH.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["user_id", "message_sent_at", "reply_received_at"])
        w.writerows(rows)

    print(f"Wrote {len(rows)} rows -> {OUT_PATH}")

if __name__ == "__main__":
    main()
