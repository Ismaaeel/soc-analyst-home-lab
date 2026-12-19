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

## Practical Experience
These are example searches. They have not yet been executed against a live Splunk dataset.
