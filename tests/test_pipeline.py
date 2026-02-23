import os
import json
from prototype.pipeline import run_pipeline
from prototype.storage import STORAGE_FILE

def test_pipeline_flow():
    # Cleanup before test
    if os.path.exists(STORAGE_FILE):
        os.remove(STORAGE_FILE)

    # Run a pipeline for one target
    result = run_pipeline("test.com", "ping")

    # Check result structure
    assert result["target"] == "test.com"
    assert result["type"] == "ping"

    # Check that result was saved
    with open(STORAGE_FILE, "r") as f:
        lines = f.readlines()
    saved_result = json.loads(lines[0])
    assert saved_result["target"] == "test.com"