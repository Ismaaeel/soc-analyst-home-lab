# SOC Incident Investigation Report

## 1. Incident Overview

**Incident title:** Multiple Failed Login Attempts and User Account Creation

**Tool used:** Splunk Enterprise 10.2.3

**Data source:** windows_security_events_clean.csv

**Investigation type:** Windows security event log analysis

**Environment:** Simulated SOC training lab

## 2. Objective

Investigate Windows security events to identify suspicious login activity and unexpected user account creation.

## 3. Findings

### Finding 1: Multiple failed login attempts

- Event ID: 4625
- Target account: alex
- Source IP: 203.0.113.50
- Failed attempts: 3
- Time range: 09:03–09:05

### Finding 2: Successful logins

- Event ID: 4624
- Account: alex
- Source IP: 192.168.1.10
- Login times: 09:00 and 09:08

### Finding 3: New user account created

- Event ID: 4720
- Account created: jamie
- Source IP field: 192.168.1.10
- Time: 09:10

## 4. Analysis

The logs show three consecutive failed login attempts against the account alex, followed by a successful login.

A new account named jamie was subsequently created.

These events deserve further investigation. However, the available data does not prove that the failed attempts caused the successful login or that the new account was created maliciously.

## 5. Recommended Actions

1. Verify whether the failed login attempts were expected.
2. Check whether the account alex belongs to an authorised user.
3. Confirm whether creation of the jamie account was approved.
4. Review additional Windows security logs for account activity.
5. Escalate if unauthorised activity is confirmed.

## 6. Conclusion

The investigation identified three failed login attempts, two successful login events, and one user account creation event.

Splunk was used to search, filter, analyse and organise the security events.

**Final assessment:** Further investigation required. No confirmed compromise based on the available training data.

## 7. Skills Demonstrated

- Splunk Enterprise
- Search Processing Language (SPL)
- Windows Security Event IDs
- Failed login investigation
- User account creation monitoring
- Security event timeline analysis
- Incident reporting

## 8. Further Investigation and Analyst Judgement

### Additional Observations
- Three failed login attempts occurred against alex.
- A successful login was recorded after the failed attempts.
- The successful login used a different source IP address.
- A new account named jamie was created shortly afterwards.

### Analyst Decision
The activity is suspicious and requires further investigation. The available evidence does not confirm that the account was compromised.

### Recommended Investigation
- Contact the account owner to verify the successful login.
- Review the source IP and login history.
- Verify whether the new account was authorised.
- Escalate if unauthorised activity is identified.

### Investigation Status
Open – further evidence required.

## 9. Tier 1 SOC Analyst Decision

### Initial Response
The analyst should contact the account owner to verify whether the login activity was legitimate.

### Reasoning
The available evidence indicates suspicious authentication activity, but does not confirm account compromise.

### Next Actions
- Verify the activity with the account owner.
- Review authentication logs.
- Check whether the new account was authorised.
- Escalate if further evidence supports compromise.

### Analyst Decision
Investigate before making a final conclusion.

## 10. MITRE ATT&CK Mapping

### Potential Technique
- **Technique ID:** T1110
- **Technique Name:** Brute Force
- **Tactic:** Credential Access

### Supporting Evidence
- Three failed login attempts were recorded against the account `alex`.
- All three attempts used the same source IP address.
- The activity may indicate attempted credential guessing.

### Analyst Assessment
This is a tentative mapping based on the available sample data. The evidence is insufficient to confirm a brute-force attack.

### Confidence
Low – additional evidence is required.

### Investigation Note
MITRE ATT&CK mapping helps classify suspicious behaviour. It does not independently prove that an attack occurred.

## 12. Authentication Activity Investigation

### Findings
- Two successful logons were recorded for `alex`.
- Both successful logons came from `192.168.1.10`.
- Three failed logons were recorded for `alex`.
- All failed logons came from `203.0.113.50`.

### Analyst Assessment
The authentication pattern is suspicious because failed login attempts originated from a different IP address than the successful logons.

### Recommended Actions
- Verify the login activity with the account owner.
- Review the timing and context of the authentication events.
- Investigate the source IP using appropriate security intelligence.
- Check for further suspicious account activity.

### Conclusion
Suspicious authentication activity identified. Account compromise is not confirmed.

### Status
Open – further investigation required.

## 13. Final SOC Investigation Summary

### Incident Title
Suspicious Authentication Activity – User Alex

### Incident Overview
A review of sample Windows-style security events identified repeated failed login attempts against the account `alex`.

### Evidence Collected
- Two successful logon events (Event ID 4624).
- Three failed logon events (Event ID 4625).
- Three failed attempts originated from 203.0.113.50.
- Successful logons originated from 192.168.1.10.

### Timeline
| Time | Event ID | Activity |
|---|---|---|
| 09:00 | 4624 | Successful logon |
| 09:03 | 4625 | Failed logon |
| 09:04 | 4625 | Failed logon |
| 09:05 | 4625 | Failed logon |
| 09:08 | 4624 | Successful logon |

### Detection Method
Splunk search identifying three or more failed logins against one account from the same source IP.

### MITRE ATT&CK Mapping
- Technique: T1110 – Brute Force
- Tactic: Credential Access
- Confidence: Tentative

### Risk Assessment
Suspicious authentication activity requiring further investigation.

### Recommended Actions
- Verify login activity with the account owner.
- Review additional authentication records.
- Investigate the source IP using appropriate threat intelligence.
- Check for unusual account changes.
- Escalate if further evidence supports compromise.

### Final Analyst Decision
The available evidence identifies suspicious authentication activity but does not confirm account compromise.

### Investigation Status
Open – further investigation required.

## 14. Splunk Timeline Investigation

### Investigation Evidence
- Three failed login attempts against alex.
- Failed attempts occurred between 09:03 and 09:05.
- A successful login occurred at 09:08.
- The failed and successful logins used different source IP addresses.

### Splunk Investigation
Used SPL searches to identify authentication events and arrange them chronologically.

### Analyst Conclusion
Suspicious authentication activity was identified. However, the available fictional training data does not confirm account compromise or prove that the successful login was related to the failed attempts.

### Investigation Status
Open – further investigation required.

### Data Limitation
This investigation used a fictional CSV training dataset, not genuine Windows Security logs. Findings are for educational purposes only.



