# Windows Authentication Threat Investigation

**SOC Analyst Lab | Splunk SPL | Windows Security Events**

> Simulation using synthetic authentication telemetry. CSV findings independently verified; Splunk execution pending.

## Executive summary

This lab investigates suspicious authentication activity using Windows event identifiers 4624 and 4625. The dataset contains 139 events, including 29 failures and 110 successes. Two suspicious patterns are present: repeated failures followed by a successful logon and failures distributed across ten accounts.

## Investigation workflow

1. Establish baseline and event counts.
2. Identify repeated failures by source, account and host.
3. Detect password spraying across multiple accounts.
4. Correlate successful logons with preceding failures.
5. Assess confidence, document limitations and recommend response.

## Findings

| Scenario | Source | Observed result |
|---|---|---|
| Targeted guessing | 192.0.2.10 | 8 failures, then 1 success |
| Password spray | 192.0.2.20 | 10 distinct accounts |
| Baseline | 198.51.100.0/24 | 120 events |

All IP addresses are documentation-only. Findings indicate suspicious patterns, not confirmed compromise.

## Repository guide

- [Dataset](data/events.csv)
- [Individual SPL searches](queries/)
- [Investigation report](incident-report.md)
- [Verified reference results](evidence/reference-results.md)
- [Splunk setup and evidence guide](evidence/README.md)
- [Python validation](validate.py)

## Reproduce

Create index soc_lab, import the CSV with sourcetype csv, verify UTC timestamps and field extraction, and search December 30, 2026 UTC. Run each query separately. Run python3 validate.py to check the dataset.

## MITRE ATT&CK mapping

T1110.001 Password Guessing and T1110.003 Password Spraying are candidate behavioral mappings, not proof of attacker intent.

## Limitations

Synthetic data lacks logon type, failure reason, process and endpoint context. No production telemetry or fabricated Splunk screenshots are included. Fixed spray buckets may miss activity across boundaries. Validate and tune detections before operational use.
