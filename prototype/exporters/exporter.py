import random
import json
import os
from collections import deque

class Exporter:
    """Mock exporter with FIFO retry queue and file handling."""

    QUEUE_FILE = "failed_exports.jsonl"

    def __init__(self):
        # FIFO queue for failed exports
        self.queue = deque()
        # Load previous queue if exists
        if os.path.exists(self.QUEUE_FILE):
            with open(self.QUEUE_FILE, "r") as f:
                for line in f:
                    self.queue.append(json.loads(line))
            print(f"[Exporter] Loaded {len(self.queue)} items from retry queue.")

    def export(self, data: dict):
        """Export data or file content. Queue if fails."""
        success = random.choice([True, True, False])  # ~33% chance failure
        if success:
            print(f"[Exporter] Exported: {data['target']}")
            return True
        else:
            print(f"[Exporter] Failed export, queued: {data['target']}")
            self.queue.append(data)
            self._persist_queue()
            return False

    def retry_failed(self):
        """Retry all queued items in FIFO order."""
        print(f"[Exporter] Retrying {len(self.queue)} queued items...")
        for _ in range(len(self.queue)):
            item = self.queue.popleft()
            success = random.choice([True, True, False])
            if success:
                print(f"[Exporter] Success on retry: {item['target']}")
            else:
                print(f"[Exporter] Still failed, re-queued: {item['target']}")
                self.queue.append(item)
        self._persist_queue()

    def _persist_queue(self):
        """Save queue to disk in JSONL format."""
        with open(self.QUEUE_FILE, "w") as f:
            for item in self.queue:
                f.write(json.dumps(item) + "\n")