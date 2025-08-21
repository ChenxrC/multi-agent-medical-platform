
from apps.orchestrator.state import start_case

def test_triage_routes():
    msgs = start_case("case-1")
    assert len(msgs) >= 1
    targets = set(msgs[0].to)
    assert "RadiologyAgent" in targets or "OncologyAgent" in targets
