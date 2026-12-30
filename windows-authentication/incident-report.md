# Simulated authentication investigation

## Scope
139 synthetic events, UTC, documentation-only IP addresses. No actual compromise or live Splunk execution is claimed.

## Expected findings
- 09:00–09:59: 120 baseline events, including 11 failures.
- 10:00–10:03:30: eight failures against labuser from 192.0.2.10.
- 10:04: successful authentication for the same account/source/host. Possible credential compromise; not proof.
- 11:00–11:00:45: ten failures against ten distinct accounts from 192.0.2.20. Possible password spraying.

## Triage
Validate logon type, source ownership, account activity and endpoint telemetry. Check approved scanners and user mistakes. Escalate suspicious success; preserve evidence, revoke sessions and reset credentials if unauthorized. Review MFA and monitor recurrence.

## Evidence status
Expected results derived from the generated CSV; Splunk searches and screenshots remain pending. No fabricated screenshots.
