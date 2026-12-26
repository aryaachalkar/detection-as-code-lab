# Detection as Code Lab

A cybersecurity detection engineering project focused on Windows threat detection, Sigma rules, MITRE ATT&CK mapping, automated testing, and Wazuh SIEM integration.

## Project Status


- Day 1 baseline: Completed
- Local Python tests: 3/3 passing
- GitHub Actions CI: Passing
- PowerShell Encoded Command detection: Implemented
- MITRE ATT&CK mapping: T1059.001
- Live Windows agent enrollment: Pending
- Live telemetry validation: Pending


## Repository Structure

- `.github/workflows/ci.yml` - GitHub Actions workflow
- `.gitignore` - Ignored files
- `ci/attack_layer.json` - MITRE ATT&CK Navigator layer
- `lab/notes.md` - Lab environment notes
- `requirements.txt` - Python dependencies
- `rules/powershell_encoded_command.yml` - PowerShell detection rule
- `tests/fixtures/` - Positive and benign event fixtures
- `tests/test_rules.py` - Python detection tests

## Implemented Detection

### PowerShell Encoded Command Execution

- MITRE ATT&CK: T1059.001
- Severity: Medium
- Objective: Identify PowerShell execution using encoded command arguments.

## Technology Stack

- Python
- Sigma
- MITRE ATT&CK Navigator
- Wazuh SIEM
- GitHub Actions
- Git

## Testing

Run locally:

`python -m pytest tests/ -v`

Three Python tests currently pass.

## Lab Environment

- Host: macOS on Apple Silicon
- SIEM server: Ubuntu running in VirtualBox
- Windows endpoint enrollment: Pending
- Live event ingestion: Pending

## Limitations

Current Python tests use a custom implementation to validate detection logic. Full Sigma backend validation and live Wazuh telemetry validation are pending.

## Scope and Safety

All security simulations are intended for an isolated lab environment owned and controlled by the author.
