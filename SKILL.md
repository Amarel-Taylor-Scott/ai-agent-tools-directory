---
name: ai-agent-tools-directory
description: Comprehensive directory, endpoint scanner, and CLI for AI agent frameworks, LLM providers, memory layers, MCP toolkits, vector databases, sandboxes, and observability APIs.
---

# ai-agent-tools-directory

Explore, filter, scan, check local package dependencies, export (JSON/CSV/YAML/HTML), and regenerate documentation for 80+ AI agent tools, frameworks, and platform APIs organized across pricing tiers and 19 technical categories.

## Guardrails

- Declare all catalog entries as typed `Provider` objects in `providers.py` using valid `Tier` and `Category` enums.
- Never hardcode or commit API keys; read runtime credentials strictly from environment variables via `env_key` and `.env`.
- Regenerate `README.md` via `python3 main.py report` whenever `providers.py` or `report_generator.py` changes.
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology (`70%` default usable confidence floor) when describing epistemic memory, Computer-Use onboarding (`computer-use-org-brain-onboarding`), and Org Brain platforms.

## Related Computer-Use & Org Brain Ecosystem

- `org-brain-generator` (`v0.11.0`): https://github.com/Amarel-Taylor-Scott/org-brain-generator (`46` CLI subcommands, `16` MCP tools, [SKILL.md](https://github.com/Amarel-Taylor-Scott/org-brain-generator/blob/ab2f552e7418e7951898ddfc533d52ee2dcc9599/SKILL.md))
- Teleion Labs Zero-API Computer-Use Onboarding & Pre-Click 70% Co-Pilot (`computer-use-org-brain-onboarding` workflow): https://teleionlabs.com/computer-use
- Playground #18 (Zero-API Screen-to-Org-Brain Refinery & Pre-Click 70% Co-Pilot): https://amarel-taylor-scott.github.io/playgrounds/screen-to-org-brain-refinery/
- Playground #17 (Computer-Use Set-of-Mark & JCS Journey Replay Studio): https://amarel-taylor-scott.github.io/playgrounds/computer-use-journey-studio/
- Free Teleion Labs Vector + Graph MCP Org Brain & 0-100 Analog Grader: https://app.teleionlabs.com/start | https://teleionlabs.com/grader

## CLI Workflow

1. List providers or filter by tier/category:
   `python3 main.py list` or `python3 main.py list --category memory --format json`
2. Check locally installed Python agent packages:
   `python3 main.py check-deps`
3. Export machine-readable catalog data:
   `python3 main.py export --format json --output /tmp/providers.json`
4. Regenerate `README.md` and run verification tests:
   `python3 main.py report && python3 -m pytest -q`
