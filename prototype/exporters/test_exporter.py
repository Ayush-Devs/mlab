class TestExporter:
    """Simulated test exporter — placeholder for a real endpoint."""

    def export(self, data: dict):
        # In a real scenario, you would send HTTP POST here
        print(f"[TestExporter] Simulated send: {data['target']}")
        return True