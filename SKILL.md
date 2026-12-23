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
- Describe our own entries by what a person gets from them, in plain words. Write "Org Brain" with capitals.

## Related tools and the Teleion Org Brain

- [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator): Builds an Org Brain workspace on your own machine. Open source, MIT License.
- [Teleion Org Brain](https://teleionlabs.com/brain): A combined graph and vector database that supercharges your bots and agents. $49 a month, customer support, 30-day refund, no questions asked.
- [Contradiction check](https://teleionlabs.com/grader): Reads a text and shows where it says two different things.
- [Playgrounds](https://amarel-taylor-scott.github.io/playgrounds/): Small tools that run in your browser and upload nothing.

## CLI Workflow

1. List providers or filter by tier/category:
   `python3 main.py list` or `python3 main.py list --category memory --format json`
2. Check locally installed Python agent packages:
   `python3 main.py check-deps`
3. Export machine-readable catalog data:
   `python3 main.py export --format json --output /tmp/providers.json`
4. Regenerate `README.md` and run verification tests:
   `python3 main.py report && python3 -m pytest -q`
