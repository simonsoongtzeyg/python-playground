#! /usr/bin/env python3

import subprocess
import traceback

# Use subprocess.run() to execute a curl command that fetches only the HTTP headers of https://httpbin.org/status/200 (Hint: Remember the curl -I flag from the networking section!).

try:
    # Capture the output.
    result = subprocess.run(["curl", "-I", "https://httpbin.org/status/200"], capture_output=True, text=True)

    # Check the command's exit code (returncode).
    if result.returncode == 0:
        # If it equals 0, print "Network connection to API is successful!".
        print("Network connection to API is successful!")
    else:
        # If it's anything else, print "CRITICAL: Cannot reach the API Gateway!".
        print("CRITICAL: Cannot reach the API Gateway!")

except Exception as e:
    print("--- Custom Error Header ---")
    traceback.print_exc()
    print("--- End of Error ---")