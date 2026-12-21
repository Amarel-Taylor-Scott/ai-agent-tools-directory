"""
AI Agent Tools - README Generator
Produces a Markdown report from the provider registry (+ optional scan results).
"""

from datetime import datetime, timezone
from __version__ import __version__
from providers import PROVIDERS, Tier, Category, get_providers
from config import CONFIG

STATUS_EMOJI = {
    "working":       "\u2705",
    "reachable":     "\U0001F7E1",
    "installed":     "\U0001F4E6",
    "not_installed": "\u2796",
    "auth_missing":  "\U0001F511",
    "auth_failed":   "\U0001F6AB",
    "needs_credits": "\U0001F4B3",
    "rate_limited":  "\u23F3",
    "timeout":       "\u23F0",
    "error":         "\u274C",
    "offline":       "\u26AB",
    "skipped":       "\u2796",
    "unknown":       "\u2753",
}

TIER_ORDER = [
    Tier.free, Tier.generous_free, Tier.free_credits,
    Tier.freemium, Tier.payg, Tier.router, Tier.local,
]


def generate_report(scan_results=None, output_path=None):
    result_map = {}
    if scan_results:
        result_map = {r.provider_name: r for r in scan_results}

    sections = [
        _header(),
        _toc(),
        _why(),
        _quickstart(),
        _overview(result_map),
    ]
    for tier in TIER_ORDER:
        sections.append(_tier_section(tier, result_map))
    sections += [
        _category_index(),
        _status_legend(),
        _project_structure(),
        _setup(),
        _cli_reference(),
        _sister_projects(),
        _related_ecosystem(),
        _license(),
        _credits(),
    ]

    report = "\n\n".join(s for s in sections if s)
    path = output_path or CONFIG["report"]["output"]
    with open(path, "w", encoding="utf-8") as f:
        f.write(report + "\n")
    return path


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------

def _header():
    total = len(PROVIDERS)
    free = len([p for p in PROVIDERS if p.tier in (Tier.free, Tier.generous_free)])
    cats = len(set(p.category for p in PROVIDERS))
    return f"""# \U0001F916 AI Agent Tools & Frameworks - API Directory

![Version](https://img.shields.io/badge/version-{__version__}-blue)
![Providers](https://img.shields.io/badge/providers-{total}-green)
![Free](https://img.shields.io/badge/free_tools-{free}-brightgreen)
![Categories](https://img.shields.io/badge/categories-{cats}-purple)

> **The most comprehensive directory of AI agent tools, frameworks, and APIs.**
> Scan endpoints, check installed packages, and discover the best tools for building AI agents."""


def _toc():
    lines = ["<details><summary><strong>Table of Contents</strong></summary>\n"]
    lines.append("- [Why This Exists](#why-this-exists)")
    lines.append("- [Quick Start](#quick-start)")
    lines.append("- [Provider Overview](#provider-overview)")
    for tier in TIER_ORDER:
        anchor = tier.label.lower().replace(" ", "-").replace("/", "")
        lines.append(f"- [{tier.label}](#{anchor})")
    lines.append("- [Categories](#categories)")
    lines.append("- [Status Legend](#status-legend)")
    lines.append("- [Project Structure](#project-structure)")
    lines.append("- [Setup](#setup)")
    lines.append("- [CLI Reference](#cli-reference)")
    lines.append("- [Sister Projects](#sister-projects)")
    lines.append("- [Related Open-Core & Hosted Ecosystem](#related-open-core--hosted-ecosystem)")
    lines.append("- [License](#license)")
    lines.append("\n</details>")
    return "\n".join(lines)


def _why():
    return """## Why This Exists

Building AI agents requires stitching together **dozens of tools** - LLM providers, vector databases,
search APIs, browser automation, memory layers, and more. This directory:

- **Catalogues 80+ tools** across 19 categories with accurate free-tier info
- **Scans endpoints** and checks installed packages so you know what's working
- **Exports data** in JSON/CSV/YAML/HTML for integration into your own projects
- **Provides a CLI** to quickly check dependencies and explore the ecosystem"""


def _quickstart():
    return """## Quick Start

```bash
# Clone and install
git clone https://github.com/Amarel-Taylor-Scott/ai-agent-tools-directory.git
cd ai-agent-tools-directory
pip install -r requirements.txt

# List all providers
python main.py list

# Check which packages you have installed
python main.py check-deps

# Scan all endpoints (set API keys in .env first)
cp .env.example .env
python main.py scan

# Export provider data
python main.py export --format json
```

### Minimal Agent Example (Python)

```python
from openai import OpenAI

client = OpenAI()  # uses OPENAI_API_KEY

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "What agent frameworks exist?"}],
    tools=[{
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for information",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    }],
)
print(response.choices[0].message)
```"""


def _overview(result_map):
    lines = ["## Provider Overview\n"]
    lines.append("| # | Provider | Category | Tier | Free Limits |")
    lines.append("|--:|----------|----------|------|-------------|")
    for i, p in enumerate(PROVIDERS, 1):
        link = f"[{p.name}]({p.signup_url})" if p.signup_url else p.name
        status = ""
        if p.name in result_map:
            r = result_map[p.name]
            emoji = STATUS_EMOJI.get(r.status, "")
            status = f" {emoji}"
        lines.append(f"| {i} | {link}{status} | {p.category.label} | {p.tier.label} | {p.free_limits} |")
    return "\n".join(lines)


def _tier_section(tier, result_map):
    provs = get_providers(tier=tier)
    if not provs:
        return ""

    lines = [f"## {tier.label}\n"]

    has_endpoint = any(p.endpoint for p in provs)
    has_pkg = any(p.package_name for p in provs)

    cols = ["Provider", "Category"]
    if has_endpoint:
        cols.append("Endpoint")
    cols.append("Free Limits")
    if has_pkg:
        cols.append("Install")
    cols.append("Features")
    if result_map:
        cols += ["Status", "Latency"]

    lines.append("| " + " | ".join(cols) + " |")
    lines.append("| " + " | ".join(["---"] * len(cols)) + " |")

    for p in provs:
        link = f"[{p.name}]({p.signup_url})" if p.signup_url else p.name
        row = [link, p.category.label]
        if has_endpoint:
            ep = f"`{p.endpoint}`" if p.endpoint else "-"
            row.append(ep)
        row.append(p.free_limits)
        if has_pkg:
            row.append(f"`{p.install_command}`" if p.install_command else "-")
        row.append(", ".join(p.features[:4]))

        if result_map and p.name in result_map:
            r = result_map[p.name]
            emoji = STATUS_EMOJI.get(r.status, "")
            row.append(f"{emoji} {r.status}")
            row.append(f"{r.latency_ms:.0f}ms" if r.latency_ms else "-")
        elif result_map:
            row += ["-", "-"]

        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def _category_index():
    lines = ["## Categories\n"]
    lines.append("| Category | Count | Examples |")
    lines.append("|----------|------:|----------|")
    for cat in Category:
        provs = get_providers(category=cat)
        if not provs:
            continue
        examples = ", ".join(p.name for p in provs[:3])
        if len(provs) > 3:
            examples += f" +{len(provs) - 3} more"
        lines.append(f"| {cat.label} | {len(provs)} | {examples} |")
    return "\n".join(lines)


def _status_legend():
    lines = ["## Status Legend\n"]
    lines.append("| Emoji | Status | Meaning |")
    lines.append("|:-----:|--------|---------|")
    meanings = {
        "working": "API responded successfully",
        "reachable": "Endpoint reachable but returned non-200",
        "installed": "Python package is installed locally",
        "not_installed": "Python package not found",
        "auth_missing": "API key not configured in .env",
        "auth_failed": "API key rejected (401/403)",
        "needs_credits": "Account needs credits/payment",
        "rate_limited": "Hit rate limit (429)",
        "timeout": "Request timed out",
        "error": "Server error (5xx)",
        "offline": "Connection refused / unreachable",
        "unknown": "Not yet scanned",
    }
    for status, emoji in STATUS_EMOJI.items():
        if status in meanings:
            lines.append(f"| {emoji} | `{status}` | {meanings[status]} |")
    return "\n".join(lines)


def _project_structure():
    return """## Project Structure

```
ai-agent-tools-directory/
\u251c\u2500\u2500 main.py                 # CLI entry point
\u251c\u2500\u2500 providers.py            # Provider registry (80+ tools)
\u251c\u2500\u2500 scanner.py              # Async endpoint & package scanner
\u251c\u2500\u2500 report_generator.py     # README auto-generator
\u251c\u2500\u2500 config.py               # Configuration loader
\u251c\u2500\u2500 config.yaml             # Scan & report settings
\u251c\u2500\u2500 requirements.txt        # Python dependencies
\u251c\u2500\u2500 .env.example            # API key template
\u251c\u2500\u2500 data/
\u2502   \u2514\u2500\u2500 last_scan.json      # Most recent scan results
\u251c\u2500\u2500 .github/
\u2502   \u251c\u2500\u2500 pull_request_template.md
\u2502   \u2514\u2500\u2500 ISSUE_TEMPLATE/
\u2502       \u251c\u2500\u2500 bug-report.md
\u2502       \u251c\u2500\u2500 new-provider.md
\u2502       \u2514\u2500\u2500 provider-update.md
\u251c\u2500\u2500 CHANGELOG.md
\u251c\u2500\u2500 CONTRIBUTING.md
\u251c\u2500\u2500 CODE_OF_CONDUCT.md
\u251c\u2500\u2500 SECURITY.md
\u2514\u2500\u2500 LICENSE
```"""


def _setup():
    return """## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Copy and configure API keys
cp .env.example .env
# Edit .env with your keys (only needed for providers you want to test)

# 3. Run your first scan
python main.py scan

# 4. Check installed packages
python main.py check-deps
```

Most **Tier 1 (OSS)** tools need no API keys - just `pip install` them.
For cloud APIs, sign up at each provider and add keys to `.env`."""


def _cli_reference():
    lines = ["## CLI Reference\n"]
    lines.append("| Command | Description |")
    lines.append("|---------|-------------|")
    cmds = [
        ("scan", "Scan endpoints and installed packages"),
        ("scan --tier free", "Scan only free/OSS providers"),
        ("scan --category vector_db", "Scan only vector databases"),
        ("scan --provider Ollama", "Scan a single provider"),
        ("scan --report", "Scan and regenerate README"),
        ("list", "List all providers in a table"),
        ("list --format json", "List as JSON"),
        ("list --category llm_provider", "List only LLM providers"),
        ("check-deps", "Check which packages are installed"),
        ("categories", "Show all categories with counts"),
        ("export --format json", "Export to JSON"),
        ("export --format csv", "Export to CSV"),
        ("export --format html", "Export to HTML"),
        ("report", "Regenerate README.md"),
        ("version", "Print version"),
    ]
    for cmd, desc in cmds:
        lines.append(f"| `python main.py {cmd}` | {desc} |")
    return "\n".join(lines)


def _sister_projects():
    return """## Sister Projects

| Project | Description |
|---------|-------------|
| [\U0001F3A8 AI Image Generation API Directory](https://github.com/TaylorAmarelTech/ai-image-generation-api-endpoints-directory) | 40+ image generation API endpoints with free tiers |"""


def _related_ecosystem():
    return """## Related Open-Core & Hosted Ecosystem

- [org-brain-generator (v0.11.0)](https://github.com/Amarel-Taylor-Scott/org-brain-generator) - MIT pure-stdlib composable Analog `0-100` Epistemic Org Brain generator with `46` CLI subcommands, `16` JSON-RPC 2.0 STDIO + HTTP `/mcp/v1` MCP tools, `70%` default usable confidence floor, Pre-Action `70%` Analog Co-Pilot Gate, Zero-API Computer-Use screen harvesting & Set-of-Mark journey engine, bidirectional Obsidian/Markdown vault sync, and [SKILL.md](https://github.com/Amarel-Taylor-Scott/org-brain-generator/blob/ab2f552e7418e7951898ddfc533d52ee2dcc9599/SKILL.md).
- [Teleion Labs Computer-Use Onboarding & Pre-Click 70% Co-Pilot](https://teleionlabs.com/computer-use) - Free Zero-API legacy app, DOM, and file harvester with read-only fenced leases, `OS-14` local PII scrubbing, fail-closed `human_handoff_required` gates, RFC 8785 JCS pre-click receipts, and the `computer-use-org-brain-onboarding` agent skill workflow.
- [Playground #18: Zero-API Screen-to-Org-Brain Refinery & Pre-Click 70% Co-Pilot](https://amarel-taylor-scott.github.io/playgrounds/screen-to-org-brain-refinery/) and [Playground #17: Computer-Use Set-of-Mark & JCS Journey Replay Studio](https://amarel-taylor-scott.github.io/playgrounds/computer-use-journey-studio/) - Browser-native, zero-upload Computer-Use verification studios inside [21 Zero-Signup Interactive Playgrounds](https://amarel-taylor-scott.github.io/playgrounds/).
- [Teleion Labs Free Org Brain & 0-100 Analog Grader](https://teleionlabs.com/grader) - Free hosted Vector + Graph MCP Org Brain ([app.teleionlabs.com/start](https://app.teleionlabs.com/start)) and continuous `0-100` analog confidence & contention grader.
- [Teleion Game Studios & Fox Warp Party 3D Showcase](https://teleion-fox-mega-arcade.ta-amps.workers.dev/) - `175` playable browser 3D, WebGL2, and arcade titles across `10` studios."""


def _license():
    return """## License

MIT License - see [LICENSE](LICENSE) for details."""


def _credits():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return f"""---

**{len(PROVIDERS)} providers** across **{len(set(p.category for p in PROVIDERS))} categories** - Last generated: {now}

Built with \u2764\ufe0f by [Amarel Taylor Scott](https://github.com/Amarel-Taylor-Scott)"""
