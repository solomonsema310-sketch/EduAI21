import urllib.request
import os

def req(url, accept=None):
    r = urllib.request.Request(url)
    if accept:
        r.add_header("Accept", accept)
    resp = urllib.request.urlopen(r, timeout=10)
    ct = resp.headers.get("Content-Type", "")
    body = resp.read()
    try:
        txt = body.decode("utf-8")
    except Exception:
        txt = str(body[:200])
    return resp.status, ct, len(body), txt[:200].replace("\n", " ")

print("=== / (browser, Accept: text/html) ===")
st, ct, l, preview = req("http://127.0.0.1:8000/", accept="text/html")
print(f"  {st}  type={ct}  len={l}")
print(f"  preview: {preview}")
print(f"  HTML: {'<!doctype html>' in preview.lower() or '<html' in preview.lower()}")

print()
print("=== / (curl, default Accept: application/json) ===")
st, ct, l, preview = req("http://127.0.0.1:8000/", accept="application/json")
print(f"  {st}  type={ct}  len={l}")
print(f"  preview: {preview}")

print()
print("=== /health ===")
st, ct, l, preview = req("http://127.0.0.1:8000/health")
print(f"  {st}  type={ct}  len={l}")
print(f"  body: {preview}")

print()
print("=== /docs ===")
st, ct, l, preview = req("http://127.0.0.1:8000/docs")
print(f"  {st}  type={ct}  len={l}")

print()
print("=== DONE: server is running BEST ===")
