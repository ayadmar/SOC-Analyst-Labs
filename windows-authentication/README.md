# Windows Authentication Investigation

A reproducible SOC training lab using synthetic Windows authentication events and Splunk SPL.

## Reproduce
1. Create a Splunk index named `soc_lab`.
2. Upload `data/events.csv` as CSV; select `_time` as the timestamp field and verify UTC parsing.
3. Run each search in `detections.spl` separately over the dataset time range (December 30, 2026 UTC).
4. Review the expected findings in `incident-report.md`; capture your own screenshots and record actual results.

## Detection rationale
Event 4625 indicates failed logon; 4624 indicates successful logon. Five failures within five minutes for the same source, user and host trigger review. A subsequent success increases concern but does not prove compromise. Tune thresholds to baseline behavior.

Status: synthetic exercise; SPL not yet validated in Splunk.
