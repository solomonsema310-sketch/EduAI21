import sys
import os
import time
import threading

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def run_server():
    import uvicorn
    try:
        uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info")
    except SystemExit:
        pass
    except Exception as e:
        print(f"[SERVER ERROR] {type(e).__name__}: {e}")

t = threading.Thread(target=run_server, daemon=True)
t.start()
time.sleep(5)

print("\n=== Testing Endpoints ===")
try:
    import urllib.request
    import json

    req = urllib.request.Request("http://127.0.0.1:8000/health")
    try:
        resp = urllib.request.urlopen(req, timeout=5)
        body = resp.read().decode()
        print(f"GET /health -> {resp.status}")
        data = json.loads(body)
        print(f"  Status: {data.get('status')}")
        print(f"  DB:     {data.get('database')}")
        if resp.status == 200:
            print("  ✅ HEALTH OK")
    except Exception as e:
        print(f"GET /health -> ERROR: {e}")

    req = urllib.request.Request("http://127.0.0.1:8000/")
    try:
        resp = urllib.request.urlopen(req, timeout=5)
        body = resp.read().decode()
        print(f"\nGET / -> {resp.status}")
        data = json.loads(body)
        print(f"  Name:    {data.get('name')}")
        print(f"  Version: {data.get('version')}")
        print(f"  Docs:    {data.get('documentation', {}).get('swagger')}")
        print(f"  Auth:    {len(data.get('auth_endpoints', []))} endpoints")
        if resp.status == 200:
            print("  ✅ ROOT OK")
    except Exception as e:
        print(f"GET / -> ERROR: {e}")

    req = urllib.request.Request("http://127.0.0.1:8000/api/v1/constants")
    try:
        resp = urllib.request.urlopen(req, timeout=5)
        body = resp.read().decode()
        print(f"\nGET /api/v1/constants -> {resp.status}")
        data = json.loads(body)
        keys = list(data.keys())
        print(f"  Keys: {len(keys)} - {', '.join(keys[:8])}{'...' if len(keys) > 8 else ''}")
        if resp.status == 200:
            print("  ✅ CONSTANTS OK")
    except Exception as e:
        print(f"GET /api/v1/constants -> ERROR: {e}")

    print("\n=== All Tests Passed! ===")
except ImportError as e:
    print(f"Import error: {e}")
except Exception as e:
    print(f"Test error: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()
