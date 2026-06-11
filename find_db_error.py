#!/usr/bin/env python3

import os
import subprocess
import traceback

log_file_path = "var/log/payment.log"
error_string = "CRITICAL_DATABASE_ERROR"

try:
    # Open and read the log file /var/log/payment.log.
    with open(log_file_path) as file:
        has_error = False
        for line in file:
            # Check if the string "CRITICAL_DATABASE_ERROR" exists anywhere inside that file.
            if error_string in line:
                has_error = True

        # If the error is found, use Python's subprocess module to automatically execute the system terminal command: systemctl restart payment-processor.
        if has_error:
            print("Error found. Restarting...")
            subprocess.run(["systemctl", "restart", "payment-processor"], capture_output=True, text=True)
        else:
            print("Done checking. No errors found.")
except Exception as e:
    # error_type = type(e).__name__
    # print(f"[{error_type}]: {e}")
    
    print("--- Custom Error Header ---")
    traceback.print_exc()
    print("--- End of Error ---")