# Evidence collection

## Current status
CSV analysis completed independently. Splunk execution and screenshots are pending.

## Capture genuine evidence
1. Import data/events.csv into index soc_lab with CSV field extraction and UTC timestamps.
2. Select the full UTC date December 30, 2026.
3. Run queries/01-overview.spl; capture query and counts.
4. Run queries/02-brute-force.spl; capture source, account and peak failures.
5. Run queries/03-password-spray.spl; capture distinct accounts.
6. Run queries/04-success-correlation.spl; capture successful logon and prior failures.
7. Record actual results, timestamp, search range and any discrepancy.
8. Save screenshots in this directory and link them from the main README. Redact private information.

Expected values are documented in reference-results.md. Do not label expected results as observed Splunk evidence.
