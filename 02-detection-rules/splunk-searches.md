# My First Splunk Searches

## Tool
Splunk SIEM

## Learning Objective
Learn how to search security events using Search Processing Language (SPL).

## Search 1 – Failed Logins
```spl
index=windows EventCode=4625
```
Purpose: Find failed login attempts.

## Search 2 – Count Failed Logins by Account
```spl
index=windows EventCode=4625
| stats count by TargetUserName
```
Purpose: Identify accounts experiencing repeated failed logins.

## Search 3 – Successful Logins
```spl
index=windows EventCode=4624
```
Purpose: Find successful login events.

## What I Learned
- How SIEM tools help analysts investigate security events.
- How SPL searches for specific Windows Event IDs.
- How repeated failed logins may indicate suspicious activity.

## Detection 2: Repeated Failed Login Attempts

### Objective
Identify accounts with three or more failed login attempts from the same IP address.

### Splunk SPL
index=main sourcetype=csv EventCode=4625
| stats count as failed_attempts by TargetUserName SourceIp
| where failed_attempts >= 3

### Test Results
- Account: alex
- Source IP: 203.0.113.50
- Failed attempts: 3
- Result: Detection triggered successfully.

### Analyst Interpretation
Repeated failed logins may indicate password guessing or another authentication issue. Further investigation is required before deciding whether the activity is malicious.

## Splunk Alert: Repeated Failed Login Attempts

- Alert name: Repeated Failed Login Attempts
- Alert type: Scheduled
- Severity: Medium
- Trigger condition: Number of Results > 0
- Action: Add to Triggered Alerts
- Status: Enabled
- Test data: Fictional Windows security events

### Status
Successfully tested using fictional sample data.
## Practical Experience
These are example searches. They have not yet been executed against a live Splunk dataset.

## Detection 2 – Failed Logins Followed by Successful Login

### Objective
Identify accounts with at least three failed login attempts and at least one successful login.

### Splunk Search
```spl
index=main sourcetype=csv TargetUserName=alex
(EventCode=4624 OR EventCode=4625)
| stats
    count(eval(EventCode=4625)) as failed_logins
    count(eval(EventCode=4624)) as successful_logins
    values(SourceIp) as source_ips
    by TargetUserName
| where failed_logins >= 3 AND successful_logins > 0
```

### Test Results
- Account: alex
- Failed logins: 3
- Successful logins: 2
- Source IPs: 192.168.1.10 and 203.0.113.50

### Analyst Assessment
The search identified suspicious authentication activity involving repeated failed logins and successful logins.
## Detection 3 – Successful Login After Repeated Failed Attempts

### Objective
Identify a successful login that occurs after at least three failed login attempts against the same account.

### Splunk Search
```spl
index=main sourcetype=csv TargetUserName=alex
(EventCode=4624 OR EventCode=4625)
| sort 0 _time
| streamstats
    count(eval(EventCode=4625)) as failed_attempts
| where EventCode=4624 AND failed_attempts >= 3
| table _time TargetUserName EventCode SourceIp failed_attempts Status
```

### Test Results
- Account: alex
- Successful login: 09:08
- Event ID: 4624
- Source IP: 192.168.1.10
- Previous failed attempts: 3
- Status: Success

### Analyst Assessment
The search identified a successful login after three failed login attempts.

This activity is suspicious and requires further investigation. The available sample data does not prove that the successful login was related to the failed attempts or that the account was compromised.

### Detection Method
Chronological event analysis using Splunk `sort` and `streamstats`.

### Status
Tested successfully using fictional training data.

## Detection 4 – Scheduled Splunk Alert

### Alert Name
Repeated Failed Login Attempts

### Objective
Detect three or more failed login attempts against the same account from the same source IP address.

### Configuration
- Alert type: Scheduled
- Severity: Medium
- Trigger condition: Number of results greater than 0
- Trigger action: Add to Triggered Alerts
- Status: Enabled

### Test Evidence
The underlying SPL detection search successfully identified three failed login attempts against the account `alex` from the same source IP address.

### Analyst Assessment
The alert is configured and enabled. A scheduled trigger has not yet been confirmed.

### Status
Configured and enabled – training environment.

Further investigation is required. The available sample data does not prove account compromise or establish that the successful login was related to the failed attempts.

### Status
Tested successfully using fictional training data.
