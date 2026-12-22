# [Incident Response with Splunk]

> **Summary:** []

**Environment:** Isolated lab (VirtualBox)
**Tools:** [Nmap, Wireshark, Splunk, …]
**Date:** [2026-12]
**Category:** [Network detection / Log analysis / Incident handling / …]

---

## Overview
[]

## Lab environment
| Machine | Role | OS | IP |
|---|---|---|---|
| Kali | Attacker | Kali 2026.3 | 192.168.56.102 |
| Ubuntu | Target | Ubuntu 26.04 | 192.168.56.101 |

Isolated host-only network. NAT is used only for updates.

![Lab topology](images/topology.png)
*Figure 1: lab network layout.*

---

## Investigation

### 1. [What I was looking for]
Command / query:
​```
[the exact command or query]
​```
[What it returned, and what I concluded from it.]

![Description](images/figure2.png)
*Figure 2: [why this capture matters].*

### 2. [Next question I asked]
Command / query:
​```
[command]
​```
[Finding and reasoning.]

![Description](images/figure3.png)
*Figure 3: [what it shows].*

### 3. [Continue as needed]
[Same pattern: question → command → finding → evidence.]

---

## Timeline
| Time | Event |
|---|---|
| 00:00 | [first packet / first attempt] |
| 00:03 | [key moment] |
| 00:05 | [scan ends / access gained] |

## Indicators of compromise (IoCs)
- **Source IP:** [x]
- **Affected ports / paths:** [x]
- **Files / hashes:** [x]
- **Tools observed:** [x]

## MITRE ATT&CK mapping
| Technique | ID | Where observed |
|---|---|---|
| [Active Scanning] | [T1595] | [the port scan] |

## Detection and recommendations
**How to detect it**
- [Filter, rule, or alert that would catch this.]

**How to mitigate it**
- [Firewall rule, hardening step, config change.]

## What I learned
[2–3 honest lines about the concept or skill that became clear.]

---

## References
- [TryHackMe room name](url) *(if applicable)*
- [MITRE ATT&CK technique](url)

---
*Lab scenario for educational purposes. All activity was performed in an isolated environment against systems I own. No real systems were attacked.*
