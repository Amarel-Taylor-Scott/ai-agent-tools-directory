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
- Use continuous `0-100` Analog Confidence, Signal Strength, and Contention terminology when describing epistemic memory and policy analysis platforms.

## CLI Workflow

1. List providers or filter by tier/category:
   `python3 main.py list` or `python3 main.py list --category memory --format json`
2. Check locally installed Python agent packages:
   `python3 main.py check-deps`
3. Export machine-readable catalog data:
   `python3 main.py export --format json --output /tmp/providers.json`
4. Regenerate `README.md` and run verification tests:
   `python3 main.py report && python3 -m pytest -q`
