# wazuh-suricata-blue-team-lab

Blue Team SIEM & IDS lab built with Wazuh, Suricata, Docker and MITRE ATT&CK mapped detection rules.

## Architecture

![Detection architecture](docs/architecture.png)

Pipeline: emulate → Suricata inspects traffic → `eve.json` → Wazuh Agent → Manager (`1514/TCP`) → Indexer (`9200/TCP`) → Dashboard → analyst triage and reporting.

## Detection Coverage

![Coverage matrix](docs/coverage.png)

| Technique | Suricata SID | Wazuh rule | Level |
| :--- | :--- | :--- | :--- |
| T1046 Network Service Discovery | 1000101 | 100101 | 8 |
| T1110 Brute Force | 1000102 | 100102 | 10 |
| T1071.001 Web Protocols | 1000103 | 100103 | 12 |
| T1595.002 Vulnerability Scanning | 1000001 | 100104 | 7 |

## Rules

- `suricata/rules/local.rules`
- `suricata/rules/custom-mitre.rules`
- `wazuh/local_rules.xml`

## Validate

```bash
sudo suricata -T -c /etc/suricata/suricata.yaml -v
docker exec -it <wazuh-manager-container> /var/ossec/bin/wazuh-logtest
```

## Known limitations

- The port scan and SSH rules count SYN packets, so busy legitimate clients can trigger them. The SSH rule does not confirm failed logins.
- The HTTP rules match static User-Agent strings, which an attacker can easily change.
- Encrypted (HTTPS) User-Agents are not inspected.

## Technical report

- [Full technical report — v2.4 (26 pages, PDF, Spanish)](docs/Informe_Tecnico_SOC_Wazuh_Suricata_v2_4.pdf)

## Validation status

- **Suricata (`fast.log`):** 4 of 4 custom signatures triggered (`rev:1`).
- **Wazuh custom rules:** 3 of 4 verified in alerts (`100101`–`100103`); captured alerts for `100103` reflect the previous `T1071` label before the `T1071.001` update.
- **Pending validation:** Rule `100104`, `rev:2` signature updates (`1000103`, `1000001`), and Suricata log ingestion through agent `001` (captured alerts appear under the Manager, agent `000`).
- **Syntax check:** `suricata -T` processed 2 of the 3 configured rule files with 0 failed rules.
