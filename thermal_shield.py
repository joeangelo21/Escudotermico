#!/usr/init/env python3
"""
@file thermal_shield.py
@brief NVIDIA GPU Thermal & Power Regulation Sentinel
@author Joelson Angelo (joeangelo21)
"""

import subprocess
import time
import os
import sys

# --- CONFIGURATION ---
THERMAL_LIMIT_C = 87          # Maximum safety temperature threshold in Celsius
POWER_LIMIT_WATTS = 130       # Power cap limit tuned for stability and performance
TARGET_FAN_SPEED = 85         # Fixed fan speed percentage (0 to 100)
EMERGENCY_PROCESSES = ["ollama", "translator"]

def configure_gpu_policies():
    """Applies power limits and fan curve configurations via nvidia-smi and nvidia-settings."""
    try:
        subprocess.run(["sudo", "nvidia-smi", "-pl", str(POWER_LIMIT_WATTS)], check=True)
        subprocess.run([
            "nvidia-settings", "-a", "[gpu:0]/GPUFanControlState=1",
            "-a", "[fan:0]/GPUTargetFanSpeed=" + str(TARGET_FAN_SPEED)
        ], check=True)
        print(f"[+] GPU policy applied: Power cap at {POWER_LIMIT_WATTS}W | Fan speed at {TARGET_FAN_SPEED}%.")
    except Exception as error:
        print(f"[!] Error applying GPU policies: {error}")

def terminate_heavy_processes():
    """Terminates resource-intensive background processes during thermal emergencies to prevent hardware damage."""
    for process_name in EMERGENCY_PROCESSES:
        os.system(f"pkill -f {process_name}")
        print(f"[!] Emergency termination signal sent to process: {process_name}")

def monitor_thermal_state():
    """Core monitoring loop tracking live GPU junction temperatures against safety thresholds."""
    print(f"[*] Monitoring GPU temperature (Safety Limit: {THERMAL_LIMIT_C}°C)...")
    while True:
        try:
            command = ["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader"]
            temp_output = subprocess.check_output(command).decode().strip()
            current_temp = int(temp_output)

            if current_temp >= THERMAL_LIMIT_C:
                print(f"\n[!!!] CRITICAL THERMAL ALERT: {current_temp}°C threshold reached!")
                terminate_heavy_processes()
                sys.exit(1)

            print(f"Current GPU Temperature: {current_temp}°C", end='\r')
            time.sleep(5)
        except KeyboardInterrupt:
            print("\n[*] Monitoring terminated by user.")
            break
        except Exception as error:
            print(f"\n[!] Error during thermal monitoring loop: {error}")
            break

if __name__ == "__main__":
    if os.geteuid() != 0:
        print("[-] Error: This script requires administrative root privileges (sudo).")
        sys.exit(1)
    else:
        configure_gpu_policies()
        monitor_thermal_state()
