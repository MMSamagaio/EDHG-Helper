from sinergia import buscar_sinergias

def test_buscar_sinergias_gitrog(monkeypatch):
    """Test synergy search for Gitrog Monster commander."""

    class MockCard:
        def __init__(self, name):
            self.name = name

    class MockClient:
        def search(self, query):
            return [
                {"name": "Llanowar Elves"},
                {"name": "Rampant Growth"},
            ]

    result = buscar_sinergias("Gitrog Monster", client=MockClient())
    assert "ramp" in result
    assert "removal" in result
    assert isinstance(result["ramp"], list)
    assert result["ramp"] == ["Llanowar Elves", "Rampant Growth"]