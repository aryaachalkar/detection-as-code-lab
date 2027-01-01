# Day 2 - Telemetry Gap Analysis

## 1. Objective

Evaluate whether Windows Sysmon telemetry generated during Atomic Red Team testing is collected, forwarded, processed, and detected by Wazuh.

## 2. Test: T1082-1

- Technique: T1082 - System Information Discovery
- Tactic: Discovery
- Test: System Information Discovery
- Test type: Official Atomic Red Team
- Execution: Successful
- Start: 2027-01-01 17:35:39.005 UTC
- End: 2027-01-01 17:35:43.090 UTC

## 3. Telemetry Verification

| Verification stage | Result |
|---|---|
| Atomic test execution | Successful |
| Local Sysmon Event ID 1 | Confirmed |
| Wazuh raw index ingestion | Confirmed |
| Wazuh processed index | Confirmed |
| Named detection rule | Not confirmed |
| Alert generation | Not confirmed |

## 4. Observed Events

The following process creation events were verified:

- systeminfo.exe - Event ID 1
- reg.exe - Event ID 1
- cmd.exe - Event ID 1

Process termination events (Event ID 5) were also present in Wazuh.

## 5. Identified Telemetry Gap

Sysmon events were successfully collected, forwarded to Wazuh, and present in the processed system-activity index.

However, the examined records showed rule.name as "-". No named detection rule or corresponding alert was confirmed for this test.

This indicates a detection coverage gap for the observed activity, not a telemetry collection or ingestion failure.

## 6. Recommended Improvements

1. Review existing Wazuh detection rules for system information discovery.
2. Develop and test a detection rule for suspicious combinations of system discovery commands.
3. Validate rule matching using controlled Atomic Red Team executions.
4. Confirm generated alerts in the Wazuh alerts interface or alert index.
5. Record false positives and tune the rule before relying on it.

## 7. Evidence

- evidence/T1082-1-evidence.txt
- evidence/T1082-1-Sysmon.evtx
- tests/results.csv

## 8. Conclusion

The T1082-1 test successfully demonstrated end-to-end Sysmon telemetry collection and Wazuh event processing. Detection and alert generation remain unverified and require further rule development and validation.
