import urllib.request, json, sys

# 1. Check health
r = urllib.request.urlopen("http://127.0.0.1:8000/health", timeout=5)
print("[1] Health:", r.status, json.loads(r.read()))

# 2. Check root HTML
req = urllib.request.Request("http://127.0.0.1:8000/", headers={"Accept": "text/html"})
r = urllib.request.urlopen(req, timeout=5)
html = r.read().decode("utf-8")
print(f"[2] Root HTML: {r.status} ({len(html)} bytes")

# 3. Check quick links labels
def find_needle(h, needle):
    idx = h.find(needle)
    if idx >= 0:
        return f"FOUND (pos {idx}): ...{h[max(0,idx-10):idx+len(needle)+20]}..."
    return "NOT FOUND"

needles = [
    'href="/health"',
    'Health Check',
    '>Health Check <',
]
for n in needles:
    print(f"  - {repr(n):35s} -> {find_needle(html, n)}")

# 4. Also print lines containing 'Health' or 'Quick Links'
print("\nQuick Links card area (snippet):")
ql_idx = html.find("Quick Links")
if ql_idx > 0:
    chunk = html[ql_idx : ql_idx + 700]
    # strip tags to make readable
    import re
    clean = re.sub(r'<[^>]+>', ' ', chunk)
    clean = re.sub(r'\s+', ' ', clean).strip()
    print(" ", clean[:500])
else:
    print("  Quick Links section not found in HTML")

print("\n[DONE]")
