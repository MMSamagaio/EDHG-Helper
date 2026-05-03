import json
import os
import tempfile
from scryfall_client import ScryfallClient

def test_search_cached(monkeypatch):
    client = ScryfallClient(cache_dir=tempfile.mkdtemp())

    fixture_path = os.path.join(os.path.dirname(__file__), 'fixtures', 'search_response.json')
    with open(fixture_path) as f:
        mock_response = json.load(f)

    def mock_get(url, params=None):
        class Resp:
            def json(self): return mock_response
            def raise_for_status(self): pass
        return Resp()

    import requests
    monkeypatch.setattr(requests, 'get', mock_get)

    result = client.search("commander:gitrog")
    assert len(result) == 2
    assert result[0]['name'] == "Grazilzill, the UnNatural"