import json
import urllib.request

score = 0
base_url = "http://127.0.0.1:5000"

# Test 1: Check if /health endpoint returns HTTP 200 and healthy status (40 points)
try:
    res = urllib.request.urlopen(f"{base_url}/health", timeout=3)
    body = json.loads(res.read().decode())
    if res.status == 200 and body.get("status") == "healthy":
        score += 40
        print("[PASS] /health check (+40)")
except Exception as e:
    print(f"[FAIL] /health check: {e}")

# Test 2: Check functional math endpoint /add/4/6 -> {"result": 10} (60 points)
try:
    res = urllib.request.urlopen(f"{base_url}/add/4/6", timeout=3)
    body = json.loads(res.read().decode())
    if res.status == 200 and body.get("result") == 10:
        score += 60
        print("[PASS] /add/4/6 check (+60)")
    else:
        print(f"[FAIL] /add/4/6 returned wrong result: {body}")
except Exception as e:
    print(f"[FAIL] /add/4/6 check: {e}")

report = {
    "score": score,
    "status": "PASS" if score >= 75 else "FAIL"
}

with open("live_report.json", "w") as f:
    json.dump(report, f)

print(f"Live Application Score: {score}% ({report['status']})")
