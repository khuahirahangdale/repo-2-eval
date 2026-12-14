import json
import os

score = 0
target_file = "app.py"

# Check 1: File exists (40 points)
if os.path.exists(target_file):
    score += 40
    with open(target_file, "r") as f:
        code = f.read()
        # Check 2: Contains a function or route definition (30 points)
        if "def " in code:
            score += 30
        # Check 3: Clean code without leftover debug markers or TODOs (30 points)
        if "TODO" not in code and "DEBUG_FAIL" not in code:
            score += 30

report = {
    "score": score,
    "status": "PASS" if score >= 75 else "FAIL"
}

with open("report.json", "w") as f:
    json.dump(report, f)

print(f"Static Evaluation Score: {score}% ({report['status']})")
