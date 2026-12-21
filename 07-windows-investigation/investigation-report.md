# SOC Investigation Report – Windows Security Events

## 1. Investigation Overview

**Investigation type:** Windows Authentication and Account Creation

**Tool:** Splunk Enterprise

**Data source:** Fictional Windows security event dataset

**Host:** windows-training-lab

**Index:** main

## 2. Investigation Objective

Investigate authentication activity and a new user account creation event to identify potentially suspicious behaviour.

## 3. Findings – Authentication Activity

The following events were identified:

- Two successful login events (Event ID 4624) for alex.
- Three failed login events (Event ID 4625) for alex.
- All three failed attempts originated from 203.0.113.50.
- Both successful logins originated from 192.168.1.10.

## 4. Findings – Account Creation

One new user account creation event was identified:

- Event ID: 4720
- Account: jamie
- Time: 09:10
- Source IP field: 192.168.1.10

The available dataset does not identify the account creator or the account's assigned privileges.

## 5. Analyst Assessment

Three repeated failed login attempts against the same account could indicate possible brute-force activity.

A successful login occurred afterwards, but from a different IP address. The available evidence does not establish a connection between the failed attempts and successful logins.

The creation of the jamie account also requires verification.

There is insufficient evidence to confirm account compromise or malicious account creation.

## 6. Recommended Actions

- Verify Alex's successful login activity.
- Investigate the source of the failed login attempts.
- Confirm whether Jamie's account creation was authorised.
- Identify the account creator using additional Windows security events.
- Review Jamie's group memberships and privileges.
- Escalate suspicious activity according to incident response procedures.

## 7. Final Investigation Outcome

**Status:** Further investigation required.

**Analyst conclusion:** Suspicious authentication activity and a new account creation event were identified. Neither account compromise nor malicious account creation was confirmed.

**Learning outcome:** Practised Splunk searches, Windows Event ID analysis, authentication investigation, account creation monitoring and Tier 1 SOC reporting.

**Environment:** Fictional training dataset in a personal Splunk lab.