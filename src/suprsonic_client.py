"""Lightweight Suprsonic API client with explicit User-Agent attribution."""

from __future__ import annotations

import os
from typing import Any

import httpx

DEFAULT_BASE_URL = "https://suprsonic.ai"


class SuprsonicAPI:
    """Thin wrapper over Suprsonic's unified /v1 endpoints using one SUPRSONIC_API_KEY."""

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        client_name: str = "langgraph-suprsonic-cookbook/0.1.0",
        timeout: float = 45.0,
    ) -> None:
        self.api_key = (api_key or os.environ.get("SUPRSONIC_API_KEY", "")).strip()
        if not self.api_key:
            raise ValueError(
                "Set SUPRSONIC_API_KEY (get 25 free credits at https://suprsonic.ai/get-api-key)."
            )
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": client_name,
        }
        self.timeout = timeout

    def post(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(f"{self.base_url}{path}", headers=self.headers, json=payload)
            resp.raise_for_status()
            return resp.json()

    async def apost(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(f"{self.base_url}{path}", headers=self.headers, json=payload)
            resp.raise_for_status()
            return resp.json()

    def search(
        self,
        query: str,
        mode: str = "serp",
        vertical: str = "web",
        num_results: int = 5,
        country: str = "us",
    ) -> dict[str, Any]:
        return self.post(
            "/v1/search",
            {
                "query": query,
                "mode": mode,
                "vertical": vertical,
                "num_results": num_results,
                "country": country,
            },
        )

    def scrape(self, url: str, mode: str = "fast", output: str = "markdown") -> dict[str, Any]:
        return self.post("/v1/scrape", {"url": url, "mode": mode, "output": output})

    def company(self, domain: str, company_name: str | None = None) -> dict[str, Any]:
        body: dict[str, Any] = {"domain": domain}
        if company_name:
            body["company_name"] = company_name
        return self.post("/v1/companies/find", body)

    def verify_email(self, email: str) -> dict[str, Any]:
        return self.post("/v1/emails/verify", {"email": email})

    def site_intel(self, domain: str, mode: str = "overview") -> dict[str, Any]:
        return self.post("/v1/sites/intel", {"domain": domain, "mode": mode})

    def screenshot(self, url: str, width: int = 1280, height: int = 720, full_page: bool = False) -> dict[str, Any]:
        return self.post(
            "/v1/screenshots/capture",
            {"url": url, "width": width, "height": height, "full_page": full_page},
        )

    def transcribe(self, audio_url: str, language: str = "en", speaker_labels: bool = True) -> dict[str, Any]:
        return self.post(
            "/v1/audio/transcribe",
            {"audio_url": audio_url, "language": language, "speaker_labels": speaker_labels},
        )

    def tts(self, text: str, encoding: str = "mp3") -> dict[str, Any]:
        return self.post("/v1/speech/synthesize", {"text": text, "encoding": encoding})
