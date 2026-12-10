# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- Agent QA in a new Application Testing category, with its source-available FSL-1.1-ALv2 terms and provider-dependent costs represented explicitly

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
