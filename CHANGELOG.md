# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- Register Infron as an OpenAI-compatible router. Scanning it with `INFRON_API_KEY` sends a billable chat request using a vendor-qualified model ID.

## [0.1.0] — 2025-03-08

### Added
- Initial release with 80+ AI agent tool providers
- 19 categories: agent frameworks, multi-agent, orchestration, tool platforms, SDKs, MCP, code sandboxes, browser automation, search APIs, web scraping, memory, vector databases, observability, AI gateways, workflow, voice, LLM providers, compute, agent-as-a-service
- 7 pricing tiers: free/OSS, generous free, free credits, freemium, pay-per-use, routers, local/self-hosted
- Async scanner with 6 test strategies (REST health check, OpenAI-compatible test, package import check, local service check, vector DB health, search API test)
- CLI with commands: scan, list, check-deps, categories, export, report, version
- Export to JSON, CSV, YAML, HTML
- Auto-generated README via report_generator.py
- GitHub issue/PR templates
