"""Scryfall API client with local caching."""

import json
import os
import time
import requests
from datetime import datetime, timedelta

class ScryfallClient:
    BASE_URL = "https://api.scryfall.com"

    def __init__(self, cache_dir="cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def _cache_path(self, cache_key):
        safe_key = cache_key.replace("/", "_").replace(":", "_")
        return os.path.join(self.cache_dir, f"{safe_key}.json")

    def _is_cache_valid(self, path):
        if not os.path.exists(path):
            return False
        mtime = datetime.fromtimestamp(os.path.getmtime(path))
        return datetime.now() - mtime < timedelta(days=7)

    def _read_cache(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _write_cache(self, path, data):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f)

    def _fetch(self, endpoint, params=None):
        cache_key = f"{endpoint}:{params or {}}"
        cache_path = self._cache_path(cache_key)

        if self._is_cache_valid(cache_path):
            return self._read_cache(cache_path)

        url = f"{self.BASE_URL}{endpoint}"
        resp = requests.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()

        self._write_cache(cache_path, data)
        time.sleep(0.1)  # Respect rate limits
        return data

    def search(self, query):
        data = self._fetch("/cards/search", params={"q": query})
        return data.get("data", [])

    def get_card(self, name):
        data = self._fetch(f"/cards/named", params={"exact": name})
        return data