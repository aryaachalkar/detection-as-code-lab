# Lab Notes

## Environment
- Host: macOS on Apple Silicon.
- Wazuh server: Ubuntu VM in VirtualBox.
- Wazuh server IP: 192.168.56.2.
- Windows endpoint enrollment: deferred.

## Windows VM blocker
- Windows 11 ARM64 guest did not obtain a working Ethernet connection.
- VirtualBox network adapter driver detection issues prevented connectivity testing.
- Intel PRO/1000 driver was not available through the guest's built-in driver selection.
- Live Wazuh agent enrollment remains pending.

## Current detection development
- Sigma rule: PowerShell encoded command execution.
- MITRE ATT&CK: T1059.001.
- Positive and benign JSON event fixtures created.
- Three Python tests passing.
- GitHub Actions CI workflow created.
- MITRE ATT&CK Navigator layer created.

## Limitations
- Detection logic has been tested using a local Python implementation.
- Full Sigma backend validation and live Wazuh event ingestion are pending.
