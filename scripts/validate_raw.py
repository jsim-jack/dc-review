import sys
import os
import json

def validate_dir(target_dir):
    if not os.path.exists(target_dir):
        print(f"[WARN] Directory not found: {target_dir}")
        return 0
    checked = 0
    for root, _, files in os.walk(target_dir):
        for fn in files:
            if fn.endswith(".json"):
                path = os.path.join(root, fn)
                with open(path, "r", encoding="utf-8") as f:
                    json.load(f)
                checked += 1
                print(f"[OK] Valid JSON: {path}")
    print(f"Total validated JSON files: {checked}")
    return 0

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "data"
    sys.exit(validate_dir(target))
