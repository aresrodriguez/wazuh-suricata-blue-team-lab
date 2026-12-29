# SOC Portfolio Summary Report
- Generated (UTC): 2026-12-28 23:59:57
- Docs files: 2
- Evidence files: 18

## MITRE ATT&CK Mapping
| Technique | Tactic | Suricata SID | Detection | Wazuh Rule (Level) |
| --- | --- | --- | --- | --- |
| T1046 | Discovery | 1000101 | TCP SYN Port Scan (Nmap -sS) | 100101 (8) |
| T1110 | Credential_Access | 1000102 | SSH Brute Force (TCP/22) | 100102 (10) |
| T1071.001 | Command_and_Control | 1000103 | HTTP C2 User-Agent (C2-Beacon-Lab) | 100103 (12) |
| T1595.002 | Reconnaissance | 1000001 | Custom HTTP Scanner (BlueTeamLab-Scanner) | 100104 (7) |

## Evidence Inventory
- `docs/architecture.png`
- `docs/coverage.png`
- `evidence/01-architecture/docker-containers-running.png`
- `evidence/01-architecture/wazuh-dashboard-overview.png`
- `evidence/01-architecture/wazuh-endpoints-status.png`
- `evidence/02-suricata/suricata-blacksun-wazuh-dashboard.png`
- `evidence/02-suricata/suricata-config-test.png`
- `evidence/02-suricata/suricata-custom-mitre-rules.png`
- `evidence/02-suricata/suricata-wazuh-mitre-rules-mapping.png`
- `evidence/02-suricata/wazuh-local-rules.png`
- `evidence/03-attacks/mitre-simulations-terminal.png`
- `evidence/03-attacks/mitre-suricata-fast-log.png`
- `evidence/03-attacks/suricata-fast-log.png`
- `evidence/03-attacks/tcpdump-attack-traffic.png`
- `evidence/04-alerts/custom-rule-1000001-wazuh-alert.png`
- `evidence/04-alerts/wazuh-mitre-alerts-events.png`
- `evidence/04-alerts/wazuh-mitre-attack-matrix.png`
- `evidence/05-reporting/python-report-runner.png`
- `evidence/05-reporting/soc-report-output.png`
- `evidence/05-reporting/soc-summary-report.md`
