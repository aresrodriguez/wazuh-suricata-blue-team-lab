from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "evidence" / "05-reporting"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "soc-summary-report.md"

def list_files(rel: str):
    base = ROOT / rel
    if not base.exists():
        return []
    return sorted(p.relative_to(ROOT).as_posix() for p in base.rglob("*") if p.is_file())

docs_files = list_files("docs")
evidence_files = list_files("evidence")

mitre_rows = [
    ("T1046", "Discovery", "1000101", "TCP SYN Port Scan (Nmap -sS)", "100101 (8)"),
    ("T1110", "Credential_Access", "1000102", "SSH Brute Force (TCP/22)", "100102 (10)"),
    ("T1071.001", "Command_and_Control", "1000103", "HTTP C2 User-Agent (C2-Beacon-Lab)", "100103 (12)"),
    ("T1595.002", "Reconnaissance", "1000001", "Custom HTTP Scanner (BlueTeamLab-Scanner)", "100104 (7)"),
]

lines = [
    "# SOC Portfolio Summary Report",
    f"- Generated (UTC): {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S')}",
    f"- Docs files: {len(docs_files)}",
    f"- Evidence files: {len(evidence_files)}",
    "",
    "## MITRE ATT&CK Mapping",
    "| Technique | Tactic | Suricata SID | Detection | Wazuh Rule (Level) |",
    "| --- | --- | --- | --- | --- |",
]
for tech, tactic, sid, det, wazuh in mitre_rows:
    lines.append(f"| {tech} | {tactic} | {sid} | {det} | {wazuh} |")

lines.extend(["", "## Evidence Inventory"])
lines.extend(f"- `{f}`" for f in docs_files + evidence_files)

OUT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Report generated: {OUT_FILE.relative_to(ROOT)} ({len(evidence_files)} evidence files)")
