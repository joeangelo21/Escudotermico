# Thermal Shield (ThermalShield)

A robust hardware monitoring and thermal safety utility engineered in Python for Linux environments. It interfaces directly with NVIDIA system management tools (`nvidia-smi` and `nvidia-settings`) to enforce power caps, maintain aggressive cooling fan curves, and prevent thermal throttling or hardware degradation.

## 🛡️ Key Features

- **Real-Time Thermal Auditing:** Continuously tracks GPU junction temperatures via `nvidia-smi` telemetry queries.
- **Automated Power Capping:** Enforces strict wattage limits (`nvidia-smi -pl`) optimized for system stability and thermal efficiency.
- **Active Cooling Control:** Overrides default fan profiles to lock cooling fans at safe operational speeds.
- **Emergency Defense Protocol:** Automatically terminates high-load background tasks (such as local AI inference servers or resource-heavy translation daemons) upon reaching critical thermal thresholds.
- **Privilege Validation:** Ensures secure execution by verifying administrative root privileges prior to hardware state modification.

## 🚀 Architecture & Workflow

1. **Root Verification:** Validates that the execution context holds administrative superuser permissions required for hardware adjustments.
2. **Policy Enforcement:** Applies predefined power limits and target fan speeds to the primary NVIDIA GPU (`gpu:0`).
3. **Polling Loop:** Enters a continuous monitoring cycle, querying core temperature metrics at regular intervals.
4. **Emergency Mitigation:** Triggers process termination protocols and exits with an error status if temperatures breach safety limits.

## 🛠️ Usage & Execution

### Prerequisites

- Linux Operating System with NVIDIA proprietary drivers installed.
- Administrative root privileges (`sudo`).
- Dependencies: `nvidia-smi`, `nvidia-settings`.

### Execution

```bash
sudo python3 thermal_shield.py

📜 License

This project is licensed under the MIT License - see the LICENSE file for details.
