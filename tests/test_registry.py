"""Registry integrity, report generation, and hygiene tests."""

from __future__ import annotations

import json
from pathlib import Path
import re
import tempfile
import unittest

import main as cli
import providers
import report_generator


ROOT = Path(__file__).resolve().parents[1]


class TestAgentToolsRegistry(unittest.TestCase):
    def test_registry_nonempty_and_unique_names(self):
        self.assertGreaterEqual(len(providers.PROVIDERS), 84)
        names = [p.name for p in providers.PROVIDERS]
        self.assertEqual(len(names), len(set(names)), "duplicate provider names")

    def test_provider_schema_fields(self):
        valid_auth = {"bearer", "x-api-key", "query", "none"}
        for p in providers.PROVIDERS:
            self.assertIsInstance(p.tier, providers.Tier)
            self.assertIsInstance(p.category, providers.Category)
            self.assertIn(p.auth_style, valid_auth, f"{p.name} invalid auth_style")
            self.assertTrue(p.free_limits.strip(), f"{p.name} missing free_limits")
            self.assertTrue(
                p.signup_url.startswith("http") or p.github_url.startswith("http"),
                f"{p.name} missing signup_url/github_url",
            )

    def test_first_party_ecosystem_entries_present(self):
        oss = providers.get_provider("org-brain-generator")
        self.assertIsNotNone(oss)
        self.assertEqual(oss.tier, providers.Tier.free)
        self.assertEqual(oss.category, providers.Category.memory)
        self.assertTrue(oss.supports_mcp)

        hosted = providers.get_provider("Teleion Labs Multi-Silo Analog Org Brain")
        self.assertIsNotNone(hosted)
        self.assertEqual(hosted.tier, providers.Tier.free)
        self.assertEqual(hosted.category, providers.Category.memory)
        self.assertTrue(hosted.supports_mcp)

        cu = providers.get_provider("Teleion Labs Computer-Use Org Brain Onboarding")
        self.assertIsNotNone(cu)
        self.assertEqual(cu.tier, providers.Tier.free)
        self.assertEqual(cu.category, providers.Category.browser_automation)
        self.assertTrue(cu.supports_mcp)
        self.assertEqual(cu.signup_url, "https://teleionlabs.com/computer-use")

    def test_cli_parser_and_json_export(self):
        parser = cli.build_parser()
        ns = parser.parse_args(["list", "--category", "memory", "--format", "json"])
        self.assertEqual(ns.command, "list")
        self.assertEqual(ns.category, "memory")

        with tempfile.TemporaryDirectory() as tmp:
            out_json = Path(tmp) / "providers.json"
            export_ns = parser.parse_args(["export", "--format", "json", "--output", str(out_json)])
            cli.cmd_export(export_ns)
            payload = json.loads(out_json.read_text(encoding="utf-8"))
            self.assertEqual(len(payload), len(providers.PROVIDERS))

    def test_docs_ecosystem_links_and_hygiene(self):
        with tempfile.TemporaryDirectory() as tmp:
            generated = Path(tmp) / "README.md"
            report_generator.generate_report(output_path=str(generated))
            gen_text = generated.read_text(encoding="utf-8")
            self.assertIn("## Related Open-Core & Hosted Ecosystem", gen_text)

        readme_text = (ROOT / "README.md").read_text(encoding="utf-8")
        skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        llms_text = (ROOT / "llms.txt").read_text(encoding="utf-8")

        for url in (
            "https://github.com/Amarel-Taylor-Scott/org-brain-generator",
            "https://github.com/Amarel-Taylor-Scott/org-brain-generator/blob/ab2f552e7418e7951898ddfc533d52ee2dcc9599/SKILL.md",
            "https://teleionlabs.com/computer-use",
            "https://amarel-taylor-scott.github.io/playgrounds/screen-to-org-brain-refinery/",
            "https://amarel-taylor-scott.github.io/playgrounds/computer-use-journey-studio/",
            "https://amarel-taylor-scott.github.io/playgrounds/",
            "https://teleionlabs.com/grader",
            "https://app.teleionlabs.com/start",
            "https://teleion-fox-mega-arcade.ta-amps.workers.dev/",
        ):
            self.assertIn(url, readme_text)

        self.assertTrue(skill_text.startswith("---\nname: ai-agent-tools-directory\n"))
        self.assertIn("[README.md](README.md)", llms_text)
        self.assertIn("https://teleionlabs.com/computer-use", skill_text)
        self.assertIn("https://teleionlabs.com/computer-use", llms_text)
        self.assertIn("computer-use-org-brain-onboarding", readme_text)

        banned_re = re.compile(
            bytes.fromhex(
                "5c6272756c65626f6f5b6b745d5b612d7a5f5d2a7c5c6272756c655b2d5f205d7061636b733f5c62"
                "7c5c62617070726f7665645c732b283f3a6974656d733f7c72756c65733f7c7265636f7264733f7c"
                "636f6e74726f6c733f7c706f6c6963283f3a797c696573297c736f75726365733f7c616e73776572"
                "733f7c66656564295c627c5c626163746976655c732b76657269666965645c732b72756c65733f5c62"
            ).decode("utf-8"),
            re.IGNORECASE,
        )
        for doc_name, content in (("README.md", readme_text), ("SKILL.md", skill_text), ("llms.txt", llms_text)):
            self.assertNotIn("\u2014", content, f"em-dash found in {doc_name}")
            self.assertNotIn("teleionlabs.com/pricing", content, f"deprecated pricing link found in {doc_name}")
            self.assertNotIn("Policy Contradiction Shield", content, f"deprecated naming found in {doc_name}")
            self.assertIsNone(banned_re.search(content), f"banned phrase found in {doc_name}")


if __name__ == "__main__":
    unittest.main()
