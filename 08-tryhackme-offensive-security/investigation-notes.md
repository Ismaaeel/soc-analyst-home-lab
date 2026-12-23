# TryHackMe – Offensive Security Fundamentals

## Overview

**Platform:** TryHackMe  
**Training Area:** Offensive Security  
**Environment:** FakeBank simulated banking application  
**Status:** In Progress

## Objective

Learn the fundamentals of offensive security by exploring a simulated banking application in a safe and authorised training environment.

The exercise introduces how ethical hackers approach applications to identify potential weaknesses.

## Concepts Learned

### 1. Offensive Security

Offensive security involves simulating the actions of an attacker to identify weaknesses in systems and applications before malicious attackers can exploit them.

### 2. Practical Application

Used the TryHackMe virtual desktop to access the FakeBank training application and locate account information.

## Practical Tasks Completed

- [x] Identified the definition of offensive security.
- [x] Accessed the FakeBank simulated application.
- [x] Located the bank account number.
- [x] Used Dirb to identify hidden web application paths.
- [x] Completed the Cold Boot hardware troubleshooting exercise.
- [ ] Complete the remaining room exercises.

## Task 3 – Finding Hidden Pages with Dirb

### Tool Used
Dirb v2.22

### Command
```bash
dirb http://fakebank.thm
```

### Results

- `/bank-transfer` – HTTP 200
- `/images` – HTTP 301

### Key Learning

Directory enumeration helps identify hidden directories and accessible web application pages.

- HTTP 200 indicates a successful response.
- HTTP 301 indicates a permanent redirect.

### Security Relevance

Unexpectedly exposed pages may reveal functionality that requires further security assessment.

### Evidence

- `screenshots/dirb-hidden-pages.png`

## Task 4 – Cold Boot Hardware Troubleshooting

### Problem

The computer displayed a warning indicating that the wrong startup drive had been selected. It was using an older mechanical hard drive instead of the faster SSD.

### Investigation

Identified the HDD and SSD and reviewed their roles in the computer.

### Action Taken

Removed the older mechanical HDD as instructed by the exercise and restarted the computer using the SSD.

### Outcome

The computer booted successfully and the issue was resolved.

**Status:** Resolved – successful boot confirmed.

### Skills Developed

- Computer hardware identification.
- Understanding SSD and HDD differences.
- Boot troubleshooting.
- Identifying and resolving hardware-related issues.
- Following technical troubleshooting instructions.

### Evidence

- `screenshots/desktop-graphics-gpu.png` – GPU hardware image.

## Skills Developed

- Understanding offensive security principles.
- Navigating simulated web applications.
- Basic directory enumeration.
- Using command-line security tools.
- Computer hardware identification.
- Technical troubleshooting.
- Documenting investigation findings.

## Key Learning

Offensive security helps organisations identify weaknesses proactively. Understanding attacker techniques also helps SOC analysts recognise suspicious activity and improve defensive monitoring.

## Next Steps

- Complete the remaining TryHackMe exercises.
- Explore common web application vulnerabilities.
- Continue developing defensive security skills relevant to SOC analysis.
- Document further practical exercises and evidence.