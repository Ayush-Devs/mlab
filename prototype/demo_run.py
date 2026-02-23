import json
from prototype.pipeline import run_pipeline, retry_exports

# List of targets, including one that will likely fail
targets = [
    {"target": "google.com", "file": None},
    {"target": "example.com", "file": "example.txt"},  # demo file
    {"target": "fail-target.com", "file": None}       # simulate a failure
]

# Create a dummy file for demonstration
with open("example.txt", "w") as f:
    f.write("This is a demo file content.")

print("=== Running pipeline for multiple targets ===")
for t in targets:
    file_content = None
    if t["file"]:
        try:
            with open(t["file"], "r") as f:
                file_content = f.read()
        except FileNotFoundError:
            print(f"[Demo] File not found: {t['file']}")
    run_pipeline(t["target"], "ping", file_content)

print("\n=== Retrying queued failed exports ===")
retry_exports()

# Show final results.jsonl content
print("\n=== Final results stored ===")
with open("results.jsonl", "r") as f:
    for line in f:
        print(json.dumps(json.loads(line), indent=2))