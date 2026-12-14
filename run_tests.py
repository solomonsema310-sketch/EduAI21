# -*- coding: utf-8 -*-
"""Run full pytest suite and live endpoint verification, saving results to api_test_results.txt & verify_result.txt."""

import os
import subprocess
import sys

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "eduaI_ethiopia")
VENV_PYTHON = os.path.join(BASE_DIR, ".venv", "Scripts", "python.exe")
PYTHON_EXEC = VENV_PYTHON if os.path.exists(VENV_PYTHON) else sys.executable

print("1. Running backend pytest suite...")
pytest_proc = subprocess.run(
    [PYTHON_EXEC, "-m", "pytest", "tests", "-v"],
    cwd=BACKEND_DIR,
    capture_output=True,
    text=True,
    encoding="utf-8",
)
print(pytest_proc.stdout)
if pytest_proc.stderr:
    print(pytest_proc.stderr)

print("2. Running comprehensive endpoint verification (verify_endpoints.py)...")
verify_proc = subprocess.run(
    [PYTHON_EXEC, os.path.join(BASE_DIR, "verify_endpoints.py")],
    cwd=BASE_DIR,
    capture_output=True,
    text=True,
    encoding="utf-8",
)
print(verify_proc.stdout)
if verify_proc.stderr:
    print(verify_proc.stderr)

api_results_path = os.path.join(BASE_DIR, "api_test_results.txt")
with open(api_results_path, "w", encoding="utf-8") as fh:
    fh.write("=== Pytest Execution Summary ===\n")
    fh.write(f"Return code: {pytest_proc.returncode}\n\n")
    fh.write(pytest_proc.stdout)
    if pytest_proc.stderr:
        fh.write("\n--- STDERR ---\n" + pytest_proc.stderr)
    fh.write("\n\n=== Endpoint Verification Summary ===\n")
    fh.write(f"Return code: {verify_proc.returncode}\n\n")
    fh.write(verify_proc.stdout)

combined_exit = 0 if (pytest_proc.returncode == 0 and verify_proc.returncode == 0) else 1
if combined_exit == 0:
    print("[PASS] All pytest tests and endpoint verifications passed!")
else:
    print("[FAIL] One or more checks failed. Review api_test_results.txt.")

sys.exit(combined_exit)
