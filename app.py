# Vulnerable code example
import subprocess

def run_command(cmd):
    # Vulnerability: Command Injection
    subprocess.call(cmd, shell=True)

# Hardcoded password (another vulnerability)
password = "admin123"
