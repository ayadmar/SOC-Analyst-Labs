"""Independent checks of the synthetic CSV; no Splunk installation needed."""
import csv
from collections import Counter, defaultdict, deque
from datetime import datetime, timedelta
from pathlib import Path

with (Path(__file__).parent / "data/events.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 139
counts = Counter(r["EventCode"] for r in rows)
assert counts == {"4624": 110, "4625": 29}, counts

failed = Counter((r["src_ip"], r["user"]) for r in rows if r["EventCode"] == "4625")
assert {k: v for k, v in failed.items() if v >= 5} == {("192.0.2.10", "labuser"): 8}

def timestamp(row):
    return datetime.fromisoformat(row["_time"].replace("Z", "+00:00"))

buckets = defaultdict(list)
for row in rows:
    if row["EventCode"] == "4625":
        t = timestamp(row)
        bucket = t.replace(minute=t.minute // 5 * 5, second=0, microsecond=0)
        buckets[(bucket, row["src_ip"])].append(row["user"])
spray = [(t.isoformat(), ip, len(users), len(set(users)))
         for (t, ip), users in buckets.items() if len(set(users)) >= 5]
assert spray == [("2026-12-30T11:00:00+00:00", "192.0.2.20", 10, 10)], spray

history = defaultdict(deque)
correlations = []
for row in sorted(rows, key=timestamp):
    t = timestamp(row)
    key = (row["src_ip"], row["user"])
    failures = history[key]
    while failures and failures[0] < t - timedelta(minutes=10):
        failures.popleft()
    if row["EventCode"] == "4625":
        failures.append(t)
    elif row["EventCode"] == "4624" and len(failures) >= 5:
        correlations.append((t.isoformat(), *key, len(failures)))
assert correlations == [("2026-12-30T10:04:00+00:00", "192.0.2.10", "labuser", 8)], correlations
print("PASS: 139 events | 110 successes | 29 failures")
print("PASS: one repeated-failure candidate, one spray candidate, one correlation")
