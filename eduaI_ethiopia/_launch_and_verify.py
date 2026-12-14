import sys
import os
import subprocess
import time
import urllib.request
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)
sys.path.insert(0, BASE_DIR)

SERVER_SCRIPT = os.path.join(BASE_DIR, "serve.py")
LOG_FILE = os.path.join(BASE_DIR, "_uvicorn.log")

def is_server_running(timeout=3):
    try:
        req = urllib.request.Request("http://127.0.0.1:8000/health")
        resp = urllib.request.urlopen(req, timeout=timeout)
        return resp.status == 200
    except Exception:
        return False

if is_server_running():
    print("[INFO] Server already running on port 8000")
else:
    print("[INFO] Starting EduAI Ethiopia FastAPI server on http://127.0.0.1:8000 ...")
    log = open(LOG_FILE, "w", encoding="utf-8")
    proc = subprocess.Popen(
        [sys.executable, SERVER_SCRIPT],
        stdout=log,
        stderr=subprocess.STDOUT,
        cwd=BASE_DIR,
    )
    print(f"[INFO] PID={proc.pid}  (logs -> {LOG_FILE})")

    for i in range(30):
        time.sleep(1)
        if is_server_running():
            print(f"[INFO] Server ready after {i+1}s")
            break
    else:
        print("[WARN] Server did not respond within 30s - check logs")

try:
    print("\n=== Health ===")
    r = urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=5)
    d = json.loads(r.read().decode())
    print(f"  {r.status}  status={d['status']}  db={d['database']}")

    print("\n=== Root ===")
    r = urllib.request.urlopen("http://127.0.0.1:8000/", timeout=5)
    d = json.loads(r.read().decode())
    print(f"  {r.status}  {d['name']} v{d['version']} ({d['environment']})")
    print(f"  Swagger: {d['documentation']['swagger']}")
    print(f"  Auth endpoints: {len(d['auth_endpoints'])}")
    if d.get("default_credentials_note"):
        print(f"  Dev admin: admin@eduai-ethiopia.com / Admin@EduAI2024")

    print("\n=== Constants ===")
    r = urllib.request.urlopen("http://127.0.0.1:8000/api/v1/constants", timeout=5)
    d = json.loads(r.read().decode())
    data = d.get("data", d)
    print(f"  {r.status}  keys={list(data.keys())}")

    print("\n=== Docs ===")
    r = urllib.request.urlopen("http://127.0.0.1:8000/docs", timeout=5)
    html = r.read().decode()
    print(f"  {r.status}  Swagger UI loads: {'Swagger UI' in html or 'FastAPI' in html}")

    print("\n===============================")
    print("   EduAI Ethiopia is RUNNING   ")
    print("===============================")
    print("  URL:      http://127.0.0.1:8000")
    print("  Swagger:  http://127.0.0.1:8000/docs")
    print("  ReDoc:    http://127.0.0.1:8000/redoc")
    print("  Health:   http://127.0.0.1:8000/health")

except Exception as e:
    print(f"\n[ERROR] {type(e).__name__}: {e}")
    if os.path.exists(LOG_FILE):
        print("\n--- SERVER LOGS (last 40 lines) ---")
        with open(LOG_FILE, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
            for line in lines[-40:]:
                print(line.rstrip())
    sys.exit(1)
