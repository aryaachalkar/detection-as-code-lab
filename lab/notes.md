# Lab Notes

## Environment
- Host: macOS on Apple Silicon.
- Wazuh server: Ubuntu VM running in VirtualBox.
- Wazuh server IP: 192.168.56.2.
- Components: Wazuh Manager, Indexer and Dashboard.
- Windows endpoint enrollment: Pending.

## Detection Development

### 1. PowerShell Encoded Command
- Sigma rule: `rules/powershell_encoded_command.yml`
- MITRE ATT&CK: T1059.001
- Detects encoded PowerShell command execution.

### 2. Registry Run Keys Persistence
- Sigma rule: `rules/registry_run_keys.yml`
- MITRE ATT&CK: T1547.001
- Uses Sysmon Event ID 13.
- Detects modifications to Run and RunOnce registry keys.

### 3. Suspicious Scheduled Task Creation
- Sigma rule: `rules/scheduled_task_creation.yml`
- MITRE ATT&CK: T1053.005
- Detects scheduled task creation using schtasks.exe with /create.

## Test Development
- Created four simulated JSON event fixtures.
- Implemented positive and negative detection tests.
- Created `tests/test_rules.py`.
- Created `tests/test_registry_rule.py`.
- Total automated tests: 9.
- Test result: 9 passed.

## Sigma Validation
- Installed Sigma CLI.
- Validated both Sigma detection rules.
- Result: Zero errors, condition errors or validation issues.

## MITRE ATT&CK
- Created `ci/attack_layer.json`.
- Added T1059.001 and T1547.001.
— Scheduled Task creation T1053.005 
- Validated Navigator layer JSON successfully.

## Continuous Integration
- Configured GitHub Actions.
- Automated Sigma rule validation.
- Automated Python test execution.
- Automated ATT&CK JSON validation.
- Latest verified workflow: All checks passed.

## GitHub
- Repository: `aryaachalkar/detection-as-code-lab`
- Latest implementation commit: `2eb267f`
- Branch: `main`.

## Wazuh Integration Status

- Wazuh Manager, Indexer and Dashboard are installed on the Ubuntu VM.
- Windows endpoint agent 001 is enrolled and Active.
- Windows Application, Security and System event channels are configured on the agent.
- Test Windows Application events were created and verified in Windows Event Viewer.
- Successful ingestion of those specific test events into Wazuh has not been confirmed.
- End-to-end detection through Wazuh remains pending.

## Limitations
- Event fixtures are manually created simulated JSON data.
- Python tests use a custom evaluator for the implemented detection conditions.
- Full Sigma backend execution is not implemented.
- Live Windows endpoint telemetry has not been validated.
- End-to-end Wazuh detection testing remains pending.

## Next Steps
- Complete Windows endpoint enrollment.
- Configure and validate Sysmon event collection.
- Test detection using actual Windows telemetry.
- Integrate and validate detections in Wazuh.
- Expand detection coverage.
## Day 1 Final Status

- Python environment and project structure: Completed.
- Three Sigma detection rules: Present.
- Positive and negative test fixtures: Present.
- Automated tests: 9 passed.
- GitHub Actions CI: Previously verified successful.
- MITRE ATT&CK mappings: Present and validated.
- GitHub repository: Synced; working tree was clean.
- Wazuh server and Windows agent setup: Completed.
- Live Windows event ingestion and end-to-end Wazuh detection: Pending verification.
- Final screenshots/evidence: Pending.
