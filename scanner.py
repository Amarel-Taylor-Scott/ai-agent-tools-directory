"""
AI Agent Tools — Async Scanner
Tests API endpoints, local services, and installed packages.
"""

import asyncio
import importlib
import time
from dataclasses import dataclass, field
from typing import Optional

import httpx

from providers import Provider, Tier, PROVIDERS


# ---------------------------------------------------------------------------
# Scan Result
# ---------------------------------------------------------------------------

@dataclass
class ScanResult:
    provider_name: str
    status: str             # working | reachable | installed | not_installed |
                            # auth_missing | auth_failed | needs_credits |
                            # rate_limited | timeout | error | offline | unknown
    latency_ms: Optional[float] = None
    error_detail: Optional[str] = None
    extra: dict = field(default_factory=dict)


# Status values
STATUSES = [
    "working", "reachable", "installed", "not_installed", "auth_missing",
    "auth_failed", "needs_credits", "rate_limited", "timeout", "error",
    "offline", "skipped", "unknown",
]


# ---------------------------------------------------------------------------
# Scanner
# ---------------------------------------------------------------------------

class AgentToolScanner:
    """Async scanner that probes endpoints, checks packages, pings local services."""

    def __init__(self, concurrency: int = 5, timeout: float = 30.0):
        self._semaphore = asyncio.Semaphore(concurrency)
        self._timeout = httpx.Timeout(timeout, connect=10.0)
        self._client: Optional[httpx.AsyncClient] = None

    async def __aenter__(self):
        self._client = httpx.AsyncClient(timeout=self._timeout, follow_redirects=True)
        return self

    async def __aexit__(self, *exc):
        if self._client:
            await self._client.aclose()

    # -- public API ---------------------------------------------------------

    async def scan_all(self, providers: list[Provider] | None = None) -> list[ScanResult]:
        providers = providers or PROVIDERS
        tasks = [self._guarded_scan(p) for p in providers]
        return await asyncio.gather(*tasks)

    async def scan_provider(self, provider: Provider) -> ScanResult:
        return await self._guarded_scan(provider)

    # -- internal -----------------------------------------------------------

    async def _guarded_scan(self, p: Provider) -> ScanResult:
        async with self._semaphore:
            try:
                return await self._dispatch(p)
            except httpx.TimeoutException:
                return ScanResult(p.name, "timeout", error_detail="Request timed out")
            except httpx.ConnectError:
                return ScanResult(p.name, "offline", error_detail="Connection refused")
            except Exception as exc:
                return ScanResult(p.name, "error", error_detail=str(exc)[:200])

    async def _dispatch(self, p: Provider) -> ScanResult:
        # Library-only provider (no endpoint) → check package install
        if not p.endpoint:
            return self._check_package(p)

        # Local service → reachability check
        if p.tier == Tier.local:
            return await self._check_local(p)

        # Cloud API with auth requirement
        import os
        if p.env_key and not os.environ.get(p.env_key):
            # Also check package if available
            if p.package_name:
                pkg = self._check_package(p)
                if pkg.status == "installed":
                    return ScanResult(p.name, "auth_missing",
                                      error_detail=f"Package installed but {p.env_key} not set")
            return ScanResult(p.name, "auth_missing",
                              error_detail=f"{p.env_key} not set")

        # OpenAI-compatible endpoint
        if p.openai_compatible and p.test_endpoint and "/chat/completions" in p.test_endpoint:
            return await self._test_openai_compatible(p)

        # Generic REST endpoint
        return await self._test_rest(p)

    # -- strategy: package import -------------------------------------------

    @staticmethod
    def _check_package(p: Provider) -> ScanResult:
        if not p.package_name:
            return ScanResult(p.name, "skipped", error_detail="No package_name defined")
        try:
            start = time.perf_counter()
            importlib.import_module(p.package_name.split(".")[0])
            ms = (time.perf_counter() - start) * 1000
            return ScanResult(p.name, "installed", latency_ms=round(ms, 1))
        except ImportError:
            return ScanResult(p.name, "not_installed",
                              error_detail=f"pip install: {p.install_command or p.package_name}")

    # -- strategy: local service --------------------------------------------

    async def _check_local(self, p: Provider) -> ScanResult:
        url = p.endpoint.rstrip("/") + (p.test_endpoint or "")
        start = time.perf_counter()
        resp = await self._client.get(url)
        ms = (time.perf_counter() - start) * 1000
        if resp.status_code < 400:
            return ScanResult(p.name, "working", latency_ms=round(ms, 1))
        return ScanResult(p.name, "reachable", latency_ms=round(ms, 1),
                          error_detail=f"HTTP {resp.status_code}")

    # -- strategy: OpenAI-compatible ----------------------------------------

    async def _test_openai_compatible(self, p: Provider) -> ScanResult:
        import os
        url = p.endpoint.rstrip("/") + "/chat/completions"
        headers = self._auth_headers(p, os.environ.get(p.env_key, ""))
        body = {
            "model": p.test_model or p.models[0] if p.models else "gpt-4o-mini",
            "messages": [{"role": "user", "content": "Say 'ok'"}],
            "max_tokens": 5,
        }
        start = time.perf_counter()
        resp = await self._client.post(url, json=body, headers=headers)
        ms = (time.perf_counter() - start) * 1000
        if resp.status_code == 200:
            return ScanResult(p.name, "working", latency_ms=round(ms, 1))
        return self._classify_error(p, resp, ms)

    # -- strategy: generic REST ---------------------------------------------

    async def _test_rest(self, p: Provider) -> ScanResult:
        import os
        url = p.endpoint.rstrip("/") + (p.test_endpoint or "")
        key = os.environ.get(p.env_key, "")
        headers = self._auth_headers(p, key)

        # Decide GET vs POST based on test_endpoint
        start = time.perf_counter()
        if p.test_endpoint and ("?" in p.test_endpoint or p.test_endpoint.startswith("/v")):
            if p.auth_style == "query" and key:
                sep = "&" if "?" in url else "?"
                url = f"{url}{sep}key={key}"
            resp = await self._client.get(url, headers=headers)
        else:
            resp = await self._client.get(url, headers=headers)
        ms = (time.perf_counter() - start) * 1000

        if resp.status_code < 300:
            return ScanResult(p.name, "working", latency_ms=round(ms, 1))
        if resp.status_code < 400:
            return ScanResult(p.name, "reachable", latency_ms=round(ms, 1))
        return self._classify_error(p, resp, ms)

    # -- helpers ------------------------------------------------------------

    @staticmethod
    def _auth_headers(p: Provider, key: str) -> dict:
        if not key or p.auth_style == "none":
            return {}
        if p.auth_style == "bearer":
            return {"Authorization": f"Bearer {key}"}
        if p.auth_style == "x-api-key":
            return {"x-api-key": key}
        return {}

    @staticmethod
    def _classify_error(p: Provider, resp: httpx.Response, ms: float) -> ScanResult:
        code = resp.status_code
        if code == 401:
            return ScanResult(p.name, "auth_failed", latency_ms=round(ms, 1),
                              error_detail="401 Unauthorized")
        if code == 402:
            return ScanResult(p.name, "needs_credits", latency_ms=round(ms, 1),
                              error_detail="402 Payment Required")
        if code == 403:
            body = resp.text.lower()
            status = "needs_credits" if "credit" in body or "quota" in body else "auth_failed"
            return ScanResult(p.name, status, latency_ms=round(ms, 1),
                              error_detail=f"403 Forbidden")
        if code == 429:
            return ScanResult(p.name, "rate_limited", latency_ms=round(ms, 1),
                              error_detail="429 Too Many Requests")
        if code == 408:
            return ScanResult(p.name, "timeout", latency_ms=round(ms, 1))
        if code >= 500:
            return ScanResult(p.name, "error", latency_ms=round(ms, 1),
                              error_detail=f"HTTP {code}")
        return ScanResult(p.name, "reachable", latency_ms=round(ms, 1),
                          error_detail=f"HTTP {code}")
