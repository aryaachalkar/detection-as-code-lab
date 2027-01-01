# Detection as Code Lab

A cybersecurity detection engineering project focused on Windows threat detection using Sigma rules, Python testing, MITRE ATT&CK mapping, GitHub Actions CI, and Wazuh SIEM.

## Project Objectives
- Develop reusable Sigma detection rules for Windows threats.
- Map detections to MITRE ATT&CK techniques.
- Test detection logic using simulated security events.
- Automate validation through GitHub Actions.
- Work towards integrating detections with Wazuh SIEM.

## Implemented Detection Rules

### 1. PowerShell Encoded Command Execution
- Rule: `rules/powershell_encoded_command.yml`
- MITRE ATT&CK: T1059.001
- Severity: Medium
- Detects PowerShell execution using encoded command arguments.

### 2. Windows Registry Run Keys Persistence
- Rule: `rules/registry_run_keys.yml`
- MITRE ATT&CK: T1547.001
- Severity: Medium
- Detects modifications to Windows Registry Run and RunOnce keys.
- Uses Sysmon Event ID 13.

### 3. Suspicious Scheduled Task Creation
- Rule: `rules/scheduled_task_creation.yml`
- MITRE ATT&CK: T1053.005
- Severity: Medium
- Detects scheduled task creation using `schtasks.exe` with `/create`.

## Technology Stack
- Python
- Sigma
- PyYAML
- pytest
- MITRE ATT&CK Navigator
- Wazuh SIEM
- Git and GitHub
- GitHub Actions

## Repository Structure
```text
detection-as-code-lab/
├── .github/workflows/ci.yml
├── ci/attack_layer.json
├── lab/notes.md
├── rules/
│   ├── powershell_encoded_command.yml
│   └── registry_run_keys.yml
├── tests/
│   ├── fixtures/
│   │   ├── encoded_command.json
│   │   ├── benign_powershell.json
│   │   ├── registry_run_key_positive.json
│   │   └── registry_run_key_negative.json
│   ├── test_rules.py
│   └── test_registry_rule.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Testing and Validation

Six simulated JSON event fixtures are used for positive and negative detection testing.

Run Python tests:
```bash
python -m pytest tests/ -v
```
Result: **9 tests passed.**

Validate Sigma rules:
```bash
sigma check rules/powershell_encoded_command.yml rules/registry_run_keys.yml
```
Result: Zero errors, condition errors, or validation issues.

Validate ATT&CK Navigator JSON:
```bash
python -m json.tool ci/attack_layer.json
```

## Continuous Integration

GitHub Actions automatically:
1. Installs Python dependencies and Sigma CLI.
2. Validates both Sigma detection rules.
3. Runs Python automated tests.
4. Validates the ATT&CK Navigator JSON.

Latest verified CI run: All checks passed.

## Lab Environment
- Host: macOS on Apple Silicon.
- SIEM server: Ubuntu VM running in VirtualBox.
- Wazuh components: Manager, Indexer, and Dashboard.
- Windows endpoint enrollment: Completed; agent 001 is Active.

## Limitations and Future Work
- Test events are simulated JSON fixtures, not captured production telemetry.
- Python tests use a custom evaluator, not a full Sigma execution engine.
- Windows endpoint enrollment is complete; live event ingestion remains unverified.
- Live Wazuh event ingestion and end-to-end detection validation are pending.
- Additional detection rules and testing scenarios will be developed.

## Scope and Safety
All security testing and simulations are intended for an isolated lab environment owned and controlled by the author.
## Wazuh SOC Lab - Atomic Red Team

- SIEM: Wazuh 5.0.0 on Ubuntu.
- Endpoint: Windows 11 with Sysmon.
- Adversary emulation: Atomic Red Team.
- Wazuh agent 001: Active.

### Verified Test: T1082-1
- Execution: Successful.
- Sysmon Event ID 1: Confirmed locally.
- Processes: systeminfo.exe, reg.exe, cmd.exe.
- Wazuh raw index: Confirmed.
- Wazuh processed index: Confirmed.
- Named detection rule or alert: Not confirmed.

### Additional Evidence
- Manual simulations: 9 records across 2 tactics.
- Official Atomic tests: 1 successful test.
- Results: tests/results.csv.
- Evidence: evidence/T1082-1-evidence.txt.
- Analysis: telemetry-gap-analysis.md.
- Raw EVTX files are excluded from Git.

Telemetry collection and processing were verified for T1082-1. Alert generation was not confirmed.
