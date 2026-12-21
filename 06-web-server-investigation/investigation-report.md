# SOC Analyst Investigation Report – nginx Web Server

## 1. Investigation Overview

**Investigation type:** Endpoint and Network Service Investigation

**Operating system:** macOS

**Tool used:** macOS Terminal

**Service investigated:** nginx

**Installation method:** Homebrew

**Investigation date:** 21 December 2026

## 2. Investigation Objective

The objective was to investigate an unfamiliar running web service, identify its purpose, examine its configuration and assess potential network security risks.

## 3. Installation Findings

- nginx version: 1.31.3
- Installation method: Homebrew
- Installation date recorded by Homebrew: 18 August 2026
- Installation recorded as explicitly requested.
- User confirmed installing nginx for cybersecurity learning.

## 4. Process and Service Investigation

The following findings were identified:

- nginx was running under the user's macOS account.
- Main process PID: 759.
- Service was loaded and running through Homebrew.
- LaunchAgent configuration contained `RunAtLoad: true`.

## 5. Network Investigation

The following listening ports were identified:

| Service | Port | Listening address |
|---|---|---|
| nginx | 8080 | All interfaces |
| PostgreSQL | 5432 | Localhost only |

Additional testing confirmed that another device on the same Wi-Fi network could access nginx.

## 6. Web Server Configuration

The nginx configuration was examined.

Findings:

- Listening port: 8080.
- Server name: localhost.
- Document root: html.
- Default webpage: index.html.
- No additional server configuration files were found.
- HTTPS server configuration was commented out.
- Permissions-Policy and Referrer-Policy security headers were configured.

## 7. Web Content Investigation

The default nginx welcome page was identified.

The webpage contained standard nginx welcome text and links to official nginx resources.

No suspicious or customised webpage content was identified.

## 8. Firewall Investigation

The macOS Application Firewall was confirmed as enabled.

The service was accessible from another device on the local network.

Internet accessibility was not tested, so external exposure remains unconfirmed.

## 9. Security Assessment

The investigation established that nginx was intentionally installed by the user for cybersecurity learning.

The installation, standard welcome page and configuration were consistent with a basic nginx installation.

However, the service listens on all network interfaces and is accessible from other devices on the local network.

This increases the device's network attack surface if access is not required.

No evidence of malicious activity was identified during the investigation.

## 10. Recommended Actions

- Confirm whether nginx is still required for learning.
- Restrict listening access to localhost if LAN access is unnecessary.
- Keep nginx updated using an appropriate maintenance process.
- Review firewall rules and network exposure.
- Monitor web server access and error logs.
- Avoid exposing development services unnecessarily.

## 11. Final Investigation Outcome

**Status:** Investigation completed – no confirmed malicious activity.

**Analyst conclusion:**

The nginx service was identified as authorised software installed for cybersecurity learning. The service was functioning normally and serving its default welcome page.

Local network accessibility was confirmed. Further configuration may be appropriate to reduce unnecessary network exposure.

**Learning outcome:**

This investigation developed practical skills in endpoint process analysis, service enumeration, network investigation, configuration review and security risk assessment.

**Environment:** Personal macOS training environment.
