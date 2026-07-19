import os
import unittest
from unittest.mock import patch

from providers import Category, Provider, Tier
from scanner import AgentToolScanner


class SuccessfulResponse:
    status_code = 200


class RecordingClient:
    def __init__(self):
        self.request_body = None

    async def post(self, _url, *, json, headers):
        self.request_body = json
        return SuccessfulResponse()


class AgentToolScannerTest(unittest.IsolatedAsyncioTestCase):
    async def test_explicit_model_without_model_list(self):
        provider = Provider(
            name="Test Provider",
            tier=Tier.payg,
            category=Category.llm_provider,
            endpoint="https://example.com/v1",
            env_key="TEST_PROVIDER_API_KEY",
            auth_style="bearer",
            free_limits="None",
            models=[],
            test_model="provider-model",
        )
        client = RecordingClient()
        scanner = AgentToolScanner()
        scanner._client = client

        with patch.dict(os.environ, {"TEST_PROVIDER_API_KEY": "secret"}):
            result = await scanner._test_openai_compatible(provider)

        self.assertEqual("working", result.status)
        self.assertEqual("provider-model", client.request_body["model"])


if __name__ == "__main__":
    unittest.main()
