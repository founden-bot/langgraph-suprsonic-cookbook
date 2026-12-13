"""Live smoke test for Suprsonic API endpoints used in this cookbook."""

from __future__ import annotations

import json
import os
import sys

import httpx

BASE_URL = os.environ.get("SUPRSONIC_BASE_URL", "https://suprsonic.ai").rstrip("/")


def main() -> int:
    api_key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
    if not api_key:
        print("SUPRSONIC_API_KEY not set. Get 25 free credits at https://suprsonic.ai/get-api-key")
        return 1
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "langgraph-suprsonic-cookbook/0.1.0",
    }
    checks = [
        ("search", "/v1/search", {"query": "Suprsonic unified agent API", "mode": "serp", "num_results": 3}),
        ("scrape", "/v1/scrape", {"url": "https://example.com", "mode": "fast", "output": "markdown"}),
        ("site-intel", "/v1/sites/intel", {"domain": "suprsonic.ai", "mode": "dns"}),
    ]
    with httpx.Client(timeout=45.0) as client:
        for name, path, payload in checks:
            r = client.post(f"{BASE_URL}{path}", headers=headers, json=payload)
            r.raise_for_status()
            body = r.json()
            assert body.get("success") is True, f"{name} failed: {json.dumps(body)[:200]}"
            ms = (body.get("metadata") or {}).get("response_time_ms")
            cr = body.get("credits_used")
            print(f"[PASS] {name} ({path}) -> {ms} ms, {cr} credits")
    print("All live Suprsonic smoke tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
