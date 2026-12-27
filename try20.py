"""Runs a script 20 times, each time with an empty cache, and counts how often it works."""
import shutil, subprocess, sys

results = ""
for _ in range(20):
    shutil.rmtree(".cache", ignore_errors=True)
    ok = subprocess.run([sys.executable, sys.argv[1]], capture_output=True).returncode == 0
    results += "o" if ok else "x"
print(results)
print(results.count("o"), "of 20 worked")
