# Splunk evidence

**Status: completed.** Six screenshots from the actual local Splunk Enterprise lab run on 31 December 2026 are included. They depict searches and a saved dashboard using the synthetic dataset, not a real incident.

| Evidence | Result |
|---|---|
| [01-event-overview.png](../screenshots/01-event-overview.png) | 139 events |
| [02-failed-logins.png](../screenshots/02-failed-logins.png) | 29 failed authentication events |
| [03-brute-force-detection.png](../screenshots/03-brute-force-detection.png) | 8 failures: 192.0.2.10 / labuser |
| [04-password-spraying-detection.png](../screenshots/04-password-spraying-detection.png) | 10 failures targeting 10 accounts |
| [05-successful-login-correlation.png](../screenshots/05-successful-login-correlation.png) | 1 success with 8 prior failures |
| [06-security-dashboard.png](../screenshots/06-security-dashboard.png) | Classic dashboard: 29 failed / 110 successful |

The supplied screenshots were converted from WebP to PNG without modifying their decoded pixels. The overview search contains the local ingestion-host filter; the reusable query omits that machine-specific filter. The display time zone is UTC+05:30; CSV timestamps are UTC.

The [reference results](reference-results.md) are independent calculations from the CSV and are kept separate from the screenshots. See the [lab README](../README.md) for reproduction steps and individual SPL searches.
