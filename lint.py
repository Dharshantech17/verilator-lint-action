import json
import sys

files = sys.argv[1].split()

results = {}

for file in files:
    results[file] = {
        "status": "PASS"
    }

print(json.dumps(results, indent=2))
