# detection-as-code-lab

A self-hosted Windows detection engineering lab using Sysmon, Wazuh, Atomic Red Team, Sigma rules, and GitHub Actions CI.

## Scope & Safety
All attack simulations and telemetry captures are performed exclusively inside my own isolated virtual machines.

## Repository Structure
- `rules/` — Sigma detection rules mapped to MITRE ATT&CK
- `lab/` — Lab setup notes, architecture diagram, and Sysmon/Wazuh configs
- `tests/` — Atomic Red Team results CSV and recorded EVTX files
- `ci/` — Validation and regression-testing scripts

## Architecture
Windows 10/11 VM (Sysmon + Wazuh Agent) -> Ubuntu VM (Wazuh Manager/Indexer/Dashboard) -> GitHub (`rules/`, `tests/`, CI)
