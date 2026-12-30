# Authentication investigation — simulated case

Dataset: eight synthetic events, UTC. Six failures (4625) from 192.0.2.10 targeting labuser on WIN-LAB, 10:00–10:05; a success (4624) follows at 10:06. One unrelated failure originates from 198.51.100.20. Expected detection: repeated failures followed by a success, warranting investigation; compromise is not established.

## Response
Validate logon type, account ownership, source context and endpoint activity. If unauthorized, contain the affected account, revoke sessions, reset credentials and review MFA. Preserve evidence and document decisions.

## Limitations
Synthetic data; no live attack or Splunk execution claimed. Documentation-range IPs are not real indicators. No screenshots are supplied.
