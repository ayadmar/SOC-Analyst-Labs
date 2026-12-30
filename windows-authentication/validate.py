import csv
from pathlib import Path
from collections import Counter

with (Path(__file__).parent / 'data/events.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 139
counts = Counter((r['src_ip'], r['EventCode']) for r in rows)
assert counts['192.0.2.10', '4625'] == 8
assert counts['192.0.2.10', '4624'] == 1
assert len({r['user'] for r in rows if r['src_ip'] == '192.0.2.20' and r['EventCode'] == '4625'}) == 10
print('Dataset checks passed:', len(rows), 'events')
