#!/usr/bin/env python
import os
import subprocess
import sys
import time

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "eduaI_ethiopia")
FRONTEND_DIR = os.path.join(BASE_DIR, "MyFirstApp")
VENV_PYTHON = os.path.join(BASE_DIR, ".venv", "Scripts", "python.exe")
PYTHON_EXEC = VENV_PYTHON if os.path.exists(VENV_PYTHON) else sys.executable

results = []

def run_check(name, cmd, cwd):
    print(f"\n[RUNNING] {name} ...")
    start = time.time()
    try:
        proc = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            shell=(os.name == "nt" and isinstance(cmd, str))
        )
        elapsed = round(time.time() - start, 2)
        if proc.returncode == 0:
            print(f"  [OK]   {name} ({elapsed}s)")
            results.append((name, "PASS", f"{elapsed}s", ""))
            return True
        else:
            print(f"  [FAIL] {name} ({elapsed}s)")
            err_snippet = (proc.stderr or proc.stdout or "")[-300:]
            results.append((name, "FAIL", f"{elapsed}s", err_snippet))
            return False
    except Exception as e:
        elapsed = round(time.time() - start, 2)
        print(f"  [FAIL] {name}: {e}")
        results.append((name, "ERROR", f"{elapsed}s", str(e)))
        return False

print("=" * 70)
print(" EduAI Ethiopia - Comprehensive Full-Project Health Check")
print("=" * 70)
print(f"Root Directory:     {BASE_DIR}")
print(f"Backend Directory:  {BACKEND_DIR}")
print(f"Frontend Directory: {FRONTEND_DIR}")
print(f"Python Executable:  {PYTHON_EXEC}")

# 1. Backend python compileall
run_check(
    "1. Backend Code Compilation (compileall)",
    [PYTHON_EXEC, "-m", "compileall", "-q", "actors", "ai", "api", "config", "database", "exam_banks", "middleware", "models", "services", "utils", "tests", "logging_setup.py", "main.py"],
    BACKEND_DIR
)

# 2. Backend all modules import check
run_check(
    "2. Backend Core Modules Import Check",
    [PYTHON_EXEC, "_all_import_check.py"],
    BACKEND_DIR
)

# 3. Backend Pytest test suite
run_check(
    "3. Backend Pytest Suite (actors, api, portal, services, migrations)",
    [PYTHON_EXEC, "-m", "pytest", "tests", "-q"],
    BACKEND_DIR
)

# 4. Backend Endpoints Smoke Check
run_check(
    "4. Backend API Endpoints (verify_app.py)",
    [PYTHON_EXEC, os.path.join(BASE_DIR, "verify_app.py")],
    BASE_DIR
)

# 5. Frontend TypeScript Check
run_check(
    "5. Frontend TypeScript Check (tsc --noEmit)",
    "npx tsc --noEmit",
    FRONTEND_DIR
)

# 6. Frontend Expo Config Check
run_check(
    "6. Frontend Expo Configuration (expo config)",
    "npx expo config",
    FRONTEND_DIR
)

# 7. Frontend ESLint Check
run_check(
    "7. Frontend ESLint Check (npm run lint)",
    "npm run lint",
    FRONTEND_DIR
)

summary_lines = ["=" * 70, " FINAL SUMMARY (check_all.py)", "=" * 70]
all_passed = True
for name, status, duration, details in results:
    badge = "[PASS]" if status == "PASS" else "[FAIL]"
    summary_lines.append(f"{badge:8} | {duration:6} | {name}")
    if status != "PASS":
        all_passed = False
        summary_lines.append(f"   Details: {details}\n")

summary_lines.append("=" * 70)
if all_passed:
    summary_lines.append("ALL CHECKS PASSED! Both Backend and Frontend are 100% verified & ready to run!")
else:
    summary_lines.append("Some checks failed. Please see the details above.")
summary_lines.append("=" * 70)

summary_text = "\n".join(summary_lines)
print("\n" + summary_text)

with open(os.path.join(BASE_DIR, "verify_result.txt"), "a", encoding="utf-8") as vf:
    vf.write("\n" + summary_text + "\n")

sys.exit(0 if all_passed else 1)
