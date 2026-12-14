import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

result = subprocess.run(
    [sys.executable, "-m", "pytest", "tests/", "-v", "--tb=short"],
    capture_output=True,
    text=True,
    timeout=300
)

output = result.stdout + result.stderr
with open("_pytest_output.txt", "w", encoding="utf-8") as f:
    f.write(output)

lines = output.strip().splitlines()
summary_lines = [l for l in lines[-20:] if l.strip()]
for l in summary_lines:
    print(l)

print(f"\nExit code: {result.returncode}")
print(f"Full output written to _pytest_output.txt ({len(output)} chars)")
