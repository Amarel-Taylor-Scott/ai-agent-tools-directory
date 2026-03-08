#!/usr/bin/env python3
"""
AI Agent Tools & Frameworks — CLI
Usage:  python main.py <command> [options]
"""

import argparse
import asyncio
import csv
import io
import json
import sys
from datetime import datetime, timezone

from rich.console import Console
from rich.table import Table

from __version__ import __version__
from providers import PROVIDERS, Tier, Category, get_providers, get_provider
from config import CONFIG

console = Console()

# ---------------------------------------------------------------------------
# Styling helpers
# ---------------------------------------------------------------------------

STATUS_STYLES = {
    "working":       "bold green",
    "reachable":     "green",
    "installed":     "bold cyan",
    "not_installed": "dim",
    "auth_missing":  "yellow",
    "auth_failed":   "red",
    "needs_credits": "yellow",
    "rate_limited":  "magenta",
    "timeout":       "red",
    "error":         "bold red",
    "offline":       "dim red",
    "skipped":       "dim",
    "unknown":       "dim",
}


# ---------------------------------------------------------------------------
# Commands
# ---------------------------------------------------------------------------

def cmd_scan(args):
    """Scan endpoints, packages, and local services."""
    from scanner import AgentToolScanner

    providers = PROVIDERS
    if args.tier:
        providers = [p for p in providers if p.tier.value == args.tier]
    if args.category:
        providers = [p for p in providers if p.category.value == args.category]
    if args.provider:
        p = get_provider(args.provider)
        providers = [p] if p else []

    if not providers:
        console.print("[red]No providers matched filters.[/red]")
        return

    console.print(f"\n[bold]Scanning {len(providers)} providers...[/bold]\n")

    async def _run():
        async with AgentToolScanner(
            concurrency=CONFIG["scan"]["concurrency"],
            timeout=CONFIG["scan"]["timeout"],
        ) as scanner:
            return await scanner.scan_all(providers)

    results = asyncio.run(_run())

    # Display results table
    table = Table(title="Scan Results", show_lines=True)
    table.add_column("Provider", style="bold")
    table.add_column("Category")
    table.add_column("Tier")
    table.add_column("Status")
    table.add_column("Latency", justify="right")
    table.add_column("Detail")

    for r in sorted(results, key=lambda x: x.status):
        style = STATUS_STYLES.get(r.status, "dim")
        prov = get_provider(r.provider_name)
        cat = prov.category.label if prov else ""
        tier = prov.tier.label if prov else ""
        latency = f"{r.latency_ms:.0f}ms" if r.latency_ms else "-"
        table.add_row(
            r.provider_name, cat, tier,
            f"[{style}]{r.status}[/{style}]",
            latency,
            r.error_detail or "",
        )

    console.print(table)

    # Summary
    counts = {}
    for r in results:
        counts[r.status] = counts.get(r.status, 0) + 1
    console.print(f"\n[bold]Summary:[/bold] {len(results)} providers scanned")
    for status, count in sorted(counts.items()):
        style = STATUS_STYLES.get(status, "dim")
        console.print(f"  [{style}]{status}[/{style}]: {count}")

    # Update provider objects + optionally regenerate report
    result_map = {r.provider_name: r for r in results}
    for p in PROVIDERS:
        if p.name in result_map:
            r = result_map[p.name]
            p.status = r.status
            p.latency_ms = r.latency_ms
            p.error_detail = r.error_detail

    if args.report:
        from report_generator import generate_report
        generate_report(scan_results=results)
        console.print(f"\n[green]Report written to {CONFIG['report']['output']}[/green]")

    # Save raw results
    data = [
        {
            "provider": r.provider_name,
            "status": r.status,
            "latency_ms": r.latency_ms,
            "error": r.error_detail,
        }
        for r in results
    ]
    with open("data/last_scan.json", "w") as f:
        json.dump({"timestamp": datetime.now(timezone.utc).isoformat(), "results": data}, f, indent=2)
    console.print("[dim]Raw results saved to data/last_scan.json[/dim]")


def cmd_report(args):
    """Generate / regenerate README."""
    from report_generator import generate_report
    scan_results = None
    scan_path = "data/last_scan.json"
    try:
        with open(scan_path) as f:
            data = json.load(f)
        from scanner import ScanResult
        scan_results = [
            ScanResult(r["provider"], r["status"], r.get("latency_ms"), r.get("error"))
            for r in data["results"]
        ]
    except FileNotFoundError:
        pass
    generate_report(scan_results=scan_results)
    console.print(f"[green]Report written to {CONFIG['report']['output']}[/green]")


def cmd_list(args):
    """List providers in a table, JSON, or CSV."""
    providers = PROVIDERS
    if args.tier:
        providers = [p for p in providers if p.tier.value == args.tier]
    if args.category:
        providers = [p for p in providers if p.category.value == args.category]

    if args.format == "json":
        data = [
            {"name": p.name, "tier": p.tier.value, "category": p.category.value,
             "free_limits": p.free_limits, "endpoint": p.endpoint}
            for p in providers
        ]
        console.print_json(json.dumps(data, indent=2))
        return

    if args.format == "csv":
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["name", "tier", "category", "free_limits", "endpoint"])
        for p in providers:
            w.writerow([p.name, p.tier.value, p.category.value, p.free_limits, p.endpoint])
        print(buf.getvalue())
        return

    table = Table(title=f"AI Agent Tools ({len(providers)} providers)", show_lines=False)
    table.add_column("#", justify="right", style="dim")
    table.add_column("Provider", style="bold")
    table.add_column("Category")
    table.add_column("Tier")
    table.add_column("Free Limits")
    table.add_column("Languages")

    for i, p in enumerate(providers, 1):
        table.add_row(
            str(i), p.name, p.category.label, p.tier.label,
            p.free_limits, ", ".join(p.languages),
        )
    console.print(table)


def cmd_export(args):
    """Export provider data to JSON, CSV, YAML, or HTML."""
    providers = PROVIDERS
    data = [
        {
            "name": p.name,
            "tier": p.tier.value,
            "category": p.category.value,
            "endpoint": p.endpoint,
            "env_key": p.env_key,
            "free_limits": p.free_limits,
            "features": p.features,
            "languages": p.languages,
            "install_command": p.install_command,
            "package_name": p.package_name,
            "supports_mcp": p.supports_mcp,
            "openai_compatible": p.openai_compatible,
            "github_url": p.github_url,
            "signup_url": p.signup_url,
        }
        for p in providers
    ]

    fmt = args.format
    out = args.output or f"data/providers.{fmt}"

    if fmt == "json":
        with open(out, "w") as f:
            json.dump(data, f, indent=2)
    elif fmt == "csv":
        with open(out, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=data[0].keys())
            w.writeheader()
            w.writerows(data)
    elif fmt == "yaml":
        import yaml
        with open(out, "w") as f:
            yaml.dump(data, f, default_flow_style=False)
    elif fmt == "html":
        html = _providers_to_html(providers)
        with open(out, "w") as f:
            f.write(html)

    console.print(f"[green]Exported {len(data)} providers to {out}[/green]")


def cmd_check_deps(args):
    """Check which agent tool packages are installed locally."""
    from scanner import AgentToolScanner

    lib_providers = [p for p in PROVIDERS if p.package_name]
    table = Table(title=f"Dependency Check ({len(lib_providers)} packages)", show_lines=False)
    table.add_column("Package", style="bold")
    table.add_column("Provider")
    table.add_column("Status")
    table.add_column("Install Command")

    installed = 0
    for p in lib_providers:
        result = AgentToolScanner._check_package(p)
        style = STATUS_STYLES.get(result.status, "dim")
        if result.status == "installed":
            installed += 1
        table.add_row(
            p.package_name, p.name,
            f"[{style}]{result.status}[/{style}]",
            p.install_command or "-",
        )
    console.print(table)
    console.print(f"\n[bold]{installed}/{len(lib_providers)} packages installed[/bold]")


def cmd_version(args):
    console.print(f"ai-agent-tools v{__version__}")


def cmd_categories(args):
    """List all categories with provider counts."""
    table = Table(title="Categories", show_lines=False)
    table.add_column("Category", style="bold")
    table.add_column("Providers", justify="right")
    table.add_column("Examples")

    for cat in Category:
        provs = get_providers(category=cat)
        examples = ", ".join(p.name for p in provs[:3])
        if len(provs) > 3:
            examples += f" (+{len(provs) - 3} more)"
        table.add_row(cat.label, str(len(provs)), examples)
    console.print(table)


# Placeholder commands
def cmd_benchmark(args):
    console.print("[yellow]Coming soon:[/yellow] Benchmark provider latency and throughput")

def cmd_compare(args):
    console.print("[yellow]Coming soon:[/yellow] Compare providers side-by-side")

def cmd_discover(args):
    console.print("[yellow]Coming soon:[/yellow] Discover new agent tools via web/GitHub")


# ---------------------------------------------------------------------------
# HTML export helper
# ---------------------------------------------------------------------------

def _providers_to_html(providers):
    rows = ""
    for p in providers:
        rows += f"""<tr>
  <td><a href="{p.signup_url}">{p.name}</a></td>
  <td>{p.category.label}</td><td>{p.tier.label}</td>
  <td>{p.free_limits}</td><td>{', '.join(p.languages)}</td>
</tr>\n"""
    return f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>AI Agent Tools Directory</title>
<style>body{{font-family:sans-serif;margin:2em}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #ddd;padding:8px;text-align:left}}th{{background:#f4f4f4}}</style>
</head><body><h1>AI Agent Tools Directory</h1>
<table><thead><tr><th>Provider</th><th>Category</th><th>Tier</th><th>Free Limits</th><th>Languages</th></tr></thead>
<tbody>{rows}</tbody></table></body></html>"""


# ---------------------------------------------------------------------------
# Argument Parser
# ---------------------------------------------------------------------------

def build_parser():
    p = argparse.ArgumentParser(
        prog="ai-agent-tools",
        description="AI Agent Tools & Frameworks — API Directory CLI",
    )
    p.add_argument("-v", "--version", action="store_true", help="Print version")
    sub = p.add_subparsers(dest="command")

    # scan
    s = sub.add_parser("scan", help="Scan endpoints and installed packages")
    s.add_argument("--tier", choices=[t.value for t in Tier])
    s.add_argument("--category", choices=[c.value for c in Category])
    s.add_argument("--provider", help="Scan a single provider by name")
    s.add_argument("--report", action="store_true", help="Regenerate README after scan")

    # report
    sub.add_parser("report", help="Generate / regenerate README.md")

    # list
    s = sub.add_parser("list", help="List providers")
    s.add_argument("--tier", choices=[t.value for t in Tier])
    s.add_argument("--category", choices=[c.value for c in Category])
    s.add_argument("--format", choices=["table", "json", "csv"], default="table")

    # export
    s = sub.add_parser("export", help="Export provider data")
    s.add_argument("--format", choices=["json", "csv", "yaml", "html"], default="json")
    s.add_argument("--output", help="Output file path")

    # check-deps
    sub.add_parser("check-deps", help="Check installed agent tool packages")

    # categories
    sub.add_parser("categories", help="List all categories")

    # version
    sub.add_parser("version", help="Print version")

    # placeholders
    sub.add_parser("benchmark", help="Benchmark providers (coming soon)")
    sub.add_parser("compare", help="Compare providers (coming soon)")
    sub.add_parser("discover", help="Discover new tools (coming soon)")

    return p


COMMANDS = {
    "scan": cmd_scan,
    "report": cmd_report,
    "list": cmd_list,
    "export": cmd_export,
    "check-deps": cmd_check_deps,
    "categories": cmd_categories,
    "version": cmd_version,
    "benchmark": cmd_benchmark,
    "compare": cmd_compare,
    "discover": cmd_discover,
}


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.version and not args.command:
        cmd_version(args)
        return

    if not args.command:
        parser.print_help()
        return

    handler = COMMANDS.get(args.command)
    if handler:
        handler(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
