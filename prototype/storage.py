import json

STORAGE_FILE = "results.jsonl"

def save_result(result: dict):
    """Append a single test result to JSONL file."""
    with open(STORAGE_FILE, "a") as f:
        f.write(json.dumps(result) + "\n")

def load_results():
    """Load all results from JSONL file."""
    results = []
    try:
        with open(STORAGE_FILE, "r") as f:
            for line in f:
                results.append(json.loads(line))
    except FileNotFoundError:
        pass
    return results