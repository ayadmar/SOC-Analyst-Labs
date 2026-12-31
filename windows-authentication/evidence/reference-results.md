# Independent CSV reference results

Computed directly from the synthetic CSV, independently of the actual Splunk execution. These results match the six [Splunk evidence screenshots](README.md).

| Metric | Value |
|---|---:|
| Total events | 139 |
| Failed logons | 29 |
| Successful logons | 110 |
| Repeated failures for 192.0.2.10 / labuser | 8 |
| Distinct spray target accounts from 192.0.2.20 | 10 |
| Successful logons following at least five failures within 10 minutes | 1 |

The targeted source has a subsequent successful logon on 30 December 2026 at 10:04 UTC (15:34 in the screenshot). The spray bucket begins at 11:00 UTC (16:30 in the screenshot). These are synthetic events, not a live incident. Run `python3 validate.py` from the project directory to verify the CSV.
