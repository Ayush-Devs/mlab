from prototype.storage import save_result
from prototype.exporters.exporter import Exporter
from prototype.exporters.test_exporter import TestExporter

# Initialize exporters (singleton pattern for reuse across runs)
mock_exporter = Exporter()
test_exporter = TestExporter()  # optional endpoint

def run_pipeline(target: str, test_type: str, file_content: str = None):
    """
    Run a single test pipeline for a target.

    Args:
        target: URL, hostname, or identifier to test
        test_type: type of test ("ping", "http", etc.)
        file_content: optional file content to include in export
    """
    # Simulate a test result
    result = {
        "target": target,
        "type": test_type,
        "status": "success",
        "latency_ms": 23  # placeholder value
    }

    # Include file content if provided
    if file_content:
        result["file"] = file_content

    # Save result
    save_result(result)

    # Export result
    mock_exporter.export(result)
    test_exporter.export(result)

    return result


def retry_exports():
    """Retry all failed exports from mock exporter."""
    mock_exporter.retry_failed()