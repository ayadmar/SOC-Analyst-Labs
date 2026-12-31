# Incident Investigation Report — Windows Authentication

**Case:** SOC-LAB-001  
**Analyst:** Ayad Marwan (Yudi)  
**Status:** Lab investigation completed; real-world incident response not applicable  
**Environment:** Splunk Enterprise, synthetic Windows authentication CSV  
**Evidence collection:** 31 December 2026

## Executive assessment

139 events were reviewed in Splunk. There were 29 failed logons and 110 successful logons. One source/account pair exhibited repeated failures followed by a success; a second source exhibited failures across ten distinct accounts. The simulated first pattern warrants a higher triage priority because a successful session followed eight failures. Neither pattern proves actual compromise.

## Timeline (UTC, 30 December 2026)

| Time | Source | Evidence |
|---|---|---|
| 09:00–09:59:30 | 198.51.100.0/24 | 120 baseline events, 11 failures |
| 10:00–10:03:30 | 192.0.2.10 | 8 failures for labuser |
| 10:04 | 192.0.2.10 | 1 subsequent success for labuser |
| 11:00–11:00:45 | 192.0.2.20 | 10 failures targeting 10 distinct accounts |

## Detection and triage

| Finding | Triage priority in this lab | Rationale | Evidence |
|---|---|---|---|
| Repeated failures | Medium | At least five failures for the same source/account | [Screenshot 03](screenshots/03-brute-force-detection.png) |
| Password spray candidate | Medium | Five or more distinct target accounts per fixed five-minute bucket; observed ten | [Screenshot 04](screenshots/04-password-spraying-detection.png) |
| Successful logon after failures | High | Successful authentication with eight prior failures in a ten-minute window | [Screenshot 05](screenshots/05-successful-login-correlation.png) |

Priorities are illustrative lab triage labels, not a production severity determination.

## Recommended response (not executed)

Verify account and source context, logon type, failure reason, endpoint activity and signs of session misuse. Check approved scanners and legitimate user mistakes. If unauthorized activity is confirmed, escalate through the incident response process, preserve evidence, revoke affected sessions and reset credentials. Review MFA and monitor recurrence.

## Evidence and validation

- [Initial event count](screenshots/01-event-overview.png)
- [Failed logon count](screenshots/02-failed-logins.png)
- [Dashboard](screenshots/06-security-dashboard.png)
- [Independent CSV checks](evidence/reference-results.md)

Screenshots are from the actual local Splunk run; their on-screen time zone is UTC+05:30. Data and source addresses are synthetic/documentation-only. The successful correlation query and all other searches are documented in the main [lab README](README.md). No production data, actual attack, or live remediation is claimed.
