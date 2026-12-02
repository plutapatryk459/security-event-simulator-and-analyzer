# 🔐 Security Log Generator & Brute Force Detection

## 📌 Overview
A Python-based security simulation tool designed to generate Windows-style authentication logs and detect potential **Brute Force** attacks. This project demonstrates core SOC Analyst competencies, including log parsing, chronological event ordering, multi-attribute correlation, and alert severity triage.

## ⚙️ Key Features
* **Realistic Log Simulation:** Generates authentication events mimicking Windows Security Logs (`EventID 4624` / `Information` for successful logins and `EventID 4625` / `Error` for failed attempts).
* **Privileged Account Attack Modeling:** Simulates high-frequency brute-force bursts (1-second intervals) targeting privileged accounts (`admin`, `root`) from a single source IP.
* **Chronological Log Aggregation:** Merges baseline user traffic with attack bursts and sorts all events chronologically before exporting to `security_logs.txt`.
* **Multi-Attribute Event Correlation:** Aggregates failed login attempts (`EventID 4625`) using a combined `(Source IP, Target User)` key to pinpoint compromised or targeted accounts.
* **Dynamic Alert Severity Triage:** Automatically assigns alert priority based on attack volume (`MEDIUM` for >5 failed attempts, `HIGH` for >10 failed attempts).

## 🧠 Architecture & Workflow
The tool operates in two distinct phases:
1. **`logs_generator.py`:** Simulates baseline user traffic mixed with rapid brute-force bursts against privileged accounts, sorts events by timestamp, and writes formatted logs to `security_logs.txt`.
2. **`logs_analyzer.py`:** Evaluates the generated dataset, filters for `EventID 4625` (Failed Logon), correlates events by `(IP, User)` pairs, and triggers severity-ranked alerts.

## 💻 Sample Output

**Generated Log Snippet (`security_logs.txt`):**
```text
Date: 2026-04-20 12:08:05
EventID: 4625
Level: Error
User: admin
IP: 192.168.0.4
Action: login
Message: Failed logon
------------------------
Date: 2026-04-20 12:08:06
EventID: 4625
Level: Error
User: admin
IP: 192.168.0.4
Action: login
Message: Failed logon
------------------------
```

**Console Alert Output (`logs_analyzer.py`):**
```text
Detected possible Brute Force attack!
IP: 192.168.0.4
User: admin
Failed attempts: 10
SEVERITY: MEDIUM
```

## 🛡️ Security Concepts & SOC Perspective
* **Windows Event Log Analysis:** Understanding critical authentication events (`4624` vs. `4625`) and log severity levels (`Information` vs. `Error`).
* **Detection Engineering & Triage:** Implementing threshold-based rules and severity classification (`MEDIUM` vs. `HIGH`) to prioritize incident response, especially for privileged accounts (`admin`, `root`).
* **Incident Response Context:** In a real-world SOC environment, triggering a brute-force alert on a privileged account would prompt a Tier 1 analyst to check for a subsequent `EventID 4624` (successful breach), verify source host activity, and escalate for immediate containment.

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/plutapatryk459/security-event-simulator-and-analyzer
   cd security-event-simulator-and-analyzer
   ```
2. Run the analyzer (automatically triggers the log generator, exports `security_logs.txt`, and outputs alerts):
   ```bash
   python logs_analyzer.py
   ```

## 🛠️ Technologies Used
* **Python 3.x** (Standard Libraries: `datetime`, `random`, `collections`)

## 🔮 Future Improvements
* Add strict time-window correlation (e.g., flagging 5+ failed attempts specifically within a 60-second window).
* Export alerts in JSON format for easier integration with SIEM tools (like Splunk or ELK).
* Simulate external threat actor IPs alongside internal lateral movement (`192.168.0.x`).
