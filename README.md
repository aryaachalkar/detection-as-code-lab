# Wazuh SOC Lab - Atomic Red Team Testing

## Overview

A hands-on SOC lab exploring Windows endpoint telemetry collection, centralized log processing, and detection coverage using Wazuh, Sysmon, and Atomic Red Team.

## Lab Architecture

- Endpoint: Windows 11
- Endpoint telemetry: Sysmon
- SIEM: Wazuh 5.0.0
- Adversary emulation: Atomic Red Team
- Framework: MITRE ATT&CK
- Virtualization: Oracle VirtualBox

## Current Progress

| Activity | Status |
|---|---|
| Manual simulations | 9 records across 2 tactics |
| Official Atomic tests | 1 successful test |
| Local Sysmon verification | Confirmed |
| Wazuh raw ingestion | Confirmed |
| Wazuh processed indexing | Confirmed |
| Named detection rule | Not confirmed |
| Alert generation | Not confirmed |

## Verified Test: T1082-1

- Execution: Successful
- Processes: systeminfo.exe, reg.exe, cmd.exe
- Sysmon Event ID 1: Confirmed
- Wazuh raw index: Confirmed
- Wazuh processed index: Confirmed
- Named detection rule / alert: Not confirmed

## Evidence

- Evidence notes: evidence/T1082-1-evidence.txt
- Test results: tests/results.csv
- Analysis: telemetry-gap-analysis.md

Raw EVTX files are retained locally and excluded from Git.

## Telemetry Gap Analysis

Telemetry collection and processing were confirmed for T1082-1. No named detection rule or corresponding alert was confirmed.

See telemetry-gap-analysis.md.

## Project Status

Work in progress. The dataset contains nine manual simulations and one successful official Atomic Red Team test. Further testing and detection-rule validation are planned.
