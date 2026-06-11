#!/usr/bin/env python3

import os
import subprocess

# Check if log file exists
if os.path.exists("var/log/nginx/access.log"):
    print("Log file found")
else:
    print("Error: Log file missing!")

result = subprocess.run(["systemctl", "status", "nginx"], capture_output=True, text=True)

if result.returncode == 0:
    print("Nginx is healthy!")
else:
    print("Nginx is down!")