# Windows Authentication Investigation | SOC Lab

## Objective
Investigate failed Windows logons (4625), successful logons (4624), brute-force candidates and password spraying using Splunk SPL.

## Dataset
139 synthetic events: 120 baseline events, eight targeted failures, one subsequent success, ten spray-like failures. All timestamps UTC; IPs are reserved for documentation. This is a simulation, not exported Windows telemetry.

## Reproduction
1. Create index soc_lab in Splunk.
2. Import data/events.csv as CSV, verify _time parsing and field extraction.
3. Select December 30, 2026 UTC as the search range.
4. Run each query in detections.spl separately (omit headings).
5. Compare results with incident-report.md and capture genuine screenshots.
6. Run python3 validate.py for independent dataset checks.

## Detection logic
Five failures per source/account/host within five minutes; five distinct failed accounts per source/host in a five-minute bucket; successful logon following at least five failures within five minutes. Bucket boundaries and shared IPs can affect results. Tune to local baseline.

## Status
Dataset and reference checks provided; Splunk runtime validation and evidence screenshots pending.
