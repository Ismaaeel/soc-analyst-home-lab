# MITRE ATT&CK Investigation Notes

## What is MITRE ATT&CK?

MITRE ATT&CK is a framework describing real-world attacker tactics and techniques. SOC Analysts use it to classify and investigate suspicious behaviour.

## Important Tactics

- Credential Access – obtaining login credentials.
- Persistence – maintaining access to a system.
- Discovery – exploring systems and networks.
- Impact – disrupting or damaging systems and data.

## Technique Example

### T1110 – Brute Force

Repeated attempts to guess passwords or other credentials.

### My Splunk Investigation

- Three failed login attempts were detected.
- The same account was targeted.
- All failed attempts came from the same source IP.
- T1110 – Brute Force was identified as a possible technique.

## Analyst Assessment

The activity was suspicious, but the available fictional training data did not confirm an attack or account compromise.

## Learning Outcome

I learned how to use MITRE ATT&CK to describe suspicious authentication activity and support SOC investigations.
