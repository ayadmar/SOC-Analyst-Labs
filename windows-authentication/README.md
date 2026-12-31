# Windows Authentication Threat Investigation

**SOC Analyst Lab · Splunk Enterprise · Windows Authentication · SPL**

Performed by **Ayad Marwan (Yudi)** | Lab date: 31 December 2026

> Hands-on simulation: synthetic Windows-style authentication records were imported into Splunk Enterprise, analyzed using SPL, and documented with six genuine screenshots from the local lab. The records are not production logs and no real compromise is claimed.

## Executive summary

The objective was to identify suspicious authentication patterns, distinguish repeated guessing from password spraying, and correlate failures with a subsequent success to support SOC triage.

| Metric | Observed |
|---|---:|
| Total authentication events | 139 |
| Successful logons (4624) | 110 |
| Failed logons (4625) | 29 |
| Failure rate | 20.86% |
| Repeated-failure candidates | 1 |
| Password-spraying candidates | 1 |
| Success-after-failure candidates | 1 |

The repeated-failure and success-correlation results describe the same source/account pair, not two separate incidents.

## Lab setup and reproduction

- Splunk Enterprise, Search & Reporting app; CSV sourcetype.
- [Synthetic dataset](data/events.csv) containing timestamp, EventCode, source IP, user and host. The data covers 30 December 2026 (UTC).
- Upload the CSV via **Add Data → Upload**. Use sourcetype `csv`, ensure headers and event timestamps are recognized, and choose an index you can search.
- Select **All time** for this isolated lab; run each individual search below. If multiple files share the same source name, add the correct index or ingestion-host filter to avoid duplicate data.
- The screenshots display local time (UTC+05:30); the incident timeline below uses UTC.
- Run `python3 validate.py` to reproduce the independent CSV checks without Splunk.

## Investigation and evidence

### 01 · Event overview

139 events imported and returned in Splunk. The original capture also filters on the local ingestion host; omit that filter on another machine.

**SPL** ([query file](queries/01-overview.spl)):

```spl
source="events.csv" sourcetype="csv"
```

![01 · Event overview — actual Splunk Enterprise screenshot](screenshots/01-event-overview.png)

---

### 02 · Failed logon analysis

29 failed authentications (4625). The raw CSV string match was used for the initial inspection; later detections use the extracted EventCode field.

**SPL** ([query file](queries/05-failed-logins.spl)):

```spl
source="events.csv" sourcetype="csv" ",4625,"
```

![02 · Failed logon analysis — actual Splunk Enterprise screenshot](screenshots/02-failed-logins.png)

---

### 03 · Brute-force detection

One source/account pair passed the threshold: `192.0.2.10` / `labuser`, eight failed attempts. This search aggregates across the selected search range, rather than a rolling time window.

**SPL** ([query file](queries/02-brute-force.spl)):

```spl
source="events.csv" sourcetype="csv" EventCode=4625
| rex field=_raw "^[^,]+,[^,]+,(?<src_ip>[^,]+),(?<account>[^,]+),"
| stats count AS failed_attempts by src_ip account
| where failed_attempts >= 5
| sort - failed_attempts
```

![03 · Brute-force detection — actual Splunk Enterprise screenshot](screenshots/03-brute-force-detection.png)

---

### 04 · Password spraying detection

One source crossed the threshold in a fixed five-minute bucket: `192.0.2.20`, ten failures against ten distinct accounts.

**SPL** ([query file](queries/03-password-spray.spl)):

```spl
source="events.csv" sourcetype="csv" EventCode=4625
| rex field=_raw "^[^,]+,[^,]+,(?<src_ip>[^,]+),(?<account>[^,]+),"
| bin _time span=5m
| stats count AS failed_attempts dc(account) AS targeted_accounts by _time src_ip
| where targeted_accounts >= 5
| sort - targeted_accounts
```

![04 · Password spraying detection — actual Splunk Enterprise screenshot](screenshots/04-password-spraying-detection.png)

---

### 05 · Successful logon correlation

One successful authentication for `labuser` from `192.0.2.10` followed eight failures within ten minutes. The current successful event contributes zero to the conditional failure count. This is a high-priority investigation candidate, not proof of account compromise.

**SPL** ([query file](queries/04-success-correlation.spl)):

```spl
source="events.csv" sourcetype="csv" (EventCode=4624 OR EventCode=4625)
| rex field=_raw "^[^,]+,[^,]+,(?<src_ip>[^,]+),(?<account>[^,]+),"
| sort 0 _time
| streamstats time_window=10m count(eval(EventCode=4625)) AS prior_failures by src_ip account
| where EventCode=4624 AND prior_failures>=5
| table _time src_ip account prior_failures
```

![05 · Successful logon correlation — actual Splunk Enterprise screenshot](screenshots/05-successful-login-correlation.png)

---

### 06 · Authentication dashboard

A Classic dashboard titled **Windows Authentication SOC Lab.** displays 29 failed and 110 successful logons. The dashboard was created in the local Splunk instance; the screenshot is the public evidence, not a publicly hosted dashboard.

**SPL** ([query file](queries/06-dashboard.spl)):

```spl
source="events.csv" sourcetype="csv"
| eval Status=case(EventCode=4624,"Successful Login",EventCode=4625,"Failed Login")
| stats count AS Total by Status
```

![06 · Authentication dashboard — actual Splunk Enterprise screenshot](screenshots/06-security-dashboard.png)

## Incident assessment

| Time (UTC, 30 Dec) | Source | Activity | Assessment |
|---|---|---|---|
| 09:00–09:59:30 | 198.51.100.0/24 | 120 baseline events, 11 failures | Normal lab baseline |
| 10:00–10:03:30 | 192.0.2.10 | 8 failed attempts against labuser | Possible password guessing |
| 10:04 | 192.0.2.10 | Successful authentication for labuser | Prioritize verification |
| 11:00–11:00:45 | 192.0.2.20 | 10 failed attempts across 10 accounts | Possible password spraying |

Candidate ATT&CK mappings: T1110.001 (Password Guessing) and T1110.003 (Password Spraying). The IP addresses belong to documentation ranges. These are behavioral matches, not evidence of attacker intent.

## SOC response recommendations

1. Validate source ownership, logon type, account context, failure reason, and endpoint activity.
2. Investigate the success following repeated failures first. Check whether the user recognizes the successful session.
3. If the activity is unauthorized, escalate according to the response plan, revoke affected sessions, reset credentials, and preserve relevant evidence.
4. Review MFA, account protection, rate limits, and monitoring; tune thresholds to baseline traffic.

## Limitations

- The dataset is synthetic and lacks actual Windows event XML, logon types, failure reasons, process and endpoint context.
- The repeated-failure query uses the selected search range; fixed spray buckets may miss activity across time boundaries. The ten-minute correlation is time-window based.
- The searches rely on the lab CSV layout and single simulated destination host; production detections need normalized fields, destination context, time bounds, tuning and validation.
- The dashboard contains one aggregate chart. Alert scheduling and automated response were not configured.

## Repository resources

- [Full investigation report](incident-report.md)
- [Screenshots and evidence guide](evidence/README.md)
- [Independent CSV reference results](evidence/reference-results.md)
- [Individual SPL searches](queries/)
- [Combined SPL reference](detections.spl)
- [Python validation](validate.py)
