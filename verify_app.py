#!/usr/bin/env python
import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.join(BASE_DIR, "eduaI_ethiopia")
sys.path.insert(0, BACKEND_DIR)

print("Testing imports...")
from main import app  # noqa: E402
print("OK: main.app imported")

from fastapi.testclient import TestClient  # noqa: E402
client = TestClient(app)
print("OK: TestClient created")

print("\nTesting core and upgraded endpoints...")
r = client.get("/")
assert r.status_code == 200, f"GET / failed: {r.status_code}"
print(f"GET / -> {r.status_code}")

r = client.get("/health")
assert r.status_code == 200 and r.json().get("database") == "ok"
print(f"GET /health -> {r.status_code}: {r.json()}")

r = client.get("/api/health")
assert r.status_code == 200 and r.json().get("database") == "Connect DB!"
print(f"GET /api/health -> {r.status_code}: {r.json().get('database')}")

r = client.get("/api/subjects")
assert r.status_code == 200 and r.json().get("data", {}).get("total", 0) >= 13
print(f"GET /api/subjects -> {r.status_code} ({r.json()['data']['total']} subjects)")

r = client.get("/api/notes/Mathematics")
assert r.status_code == 200 and r.json().get("data", {}).get("total_units", 0) >= 1
print(f"GET /api/notes/Mathematics -> {r.status_code}")

r = client.get("/api/v1/constants")
assert r.status_code == 200
print(f"GET /api/v1/constants -> {r.status_code}")

print("\nOK: All smoke checks passed!")
