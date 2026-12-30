import subprocess
import sys

scripts = [
    "detect_missing.py",
    "handle_missing.py",
    "detect_duplicates.py",
    "remove_duplicates.py"
]

for script in scripts:
    print("\nExecuting:", script)

    subprocess.run([sys.executable, script],check=True)

print("\nComplete Data Preprocessing Pipeline Executed Successfully!")