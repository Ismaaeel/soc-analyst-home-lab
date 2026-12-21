# Linux SOC Investigation Report

## 1. Investigation Overview

**Investigation type:** SSH Authentication Activity

**Tool used:** macOS Terminal

**Log file:** auth.log

**Target account:** alex

## 2. Investigation Findings

- Three failed SSH login attempts were identified.
- All three failures came from 203.0.113.50.
- Two successful SSH logins were identified.
- Both successful logins came from 192.168.1.10.

## 3. Analyst Assessment

The repeated failed login attempts could indicate password guessing activity.

The successful logins came from a different IP address. The available training data does not prove that the failed and successful logins are connected.

## 4. Recommended Actions

- Verify the successful login activity with the account owner.
- Investigate the source IP addresses.
- Review additional authentication logs.
- Escalate if suspicious activity cannot be explained.

## 5. Investigation Status

Open – further investigation required.

**Note:** This investigation used fictional training data.
