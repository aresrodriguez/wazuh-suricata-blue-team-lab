#!/usr/bin/env bash
# ==============================================================================
# wazuh-suricata-blue-team-lab — Controlled MITRE ATT&CK Traffic Simulation
# ==============================================================================
set -e

TARGET_HTTP="${1:-http://testmyids.com}"
TARGET_HOST="${2:-$(hostname -I | awk '{print $1}')}"

echo "[*] Iniciando simulaciones controladas contra HTTP=$TARGET_HTTP | HOST=$TARGET_HOST"

echo ""
echo "[1/3] Simulando [T1071] HTTP C2 Beacon User-Agent (SID 1000103 -> Wazuh 100103)..."
curl -s -o /dev/null -A "C2-Beacon-Lab/1.0" "$TARGET_HTTP" || true
sleep 2

echo "[2/3] Simulando [T1046] TCP SYN Port Scan (SID 1000101 -> Wazuh 100101)..."
if command -v nmap >/dev/null 2>&1; then
  sudo nmap -sS -p 20-50 --max-retries 1 --host-timeout 5s "$TARGET_HOST" >/dev/null 2>&1 || true
else
  echo "    [!] nmap no está instalado; usando fallback con curl/nc..."
  for p in $(seq 20 45); do
    timeout 0.2 bash -c "</dev/tcp/$TARGET_HOST/$p" 2>/dev/null || true
  done
fi
sleep 2

echo "[3/3] Simulando [T1110] SSH Brute Force Connection Attempts (SID 1000102 -> Wazuh 100102)..."
for i in $(seq 1 6); do
  timeout 1 bash -c "</dev/tcp/$TARGET_HOST/22" 2>/dev/null || true
  sleep 0.5
done

echo ""
echo "[+] Simulaciones finalizadas. Verifica /var/log/suricata/fast.log y Wazuh Dashboard."
