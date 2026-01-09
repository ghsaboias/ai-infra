#!/usr/bin/env python3
"""
Epoch AI Data Fetcher

Fetches AI model training compute data from Epoch AI's public datasets.

Usage:
    python epoch_fetcher.py                    # List recent notable models
    python epoch_fetcher.py search GPT         # Search for models by name
    python epoch_fetcher.py org OpenAI         # Filter by organization
    python epoch_fetcher.py top 10             # Top 10 by training compute
    python epoch_fetcher.py year 2024          # Models from specific year
    python epoch_fetcher.py stats              # Dataset statistics
    python epoch_fetcher.py frontier           # Use frontier models dataset
"""

import urllib.request
import csv
import io
import sys
from datetime import datetime
from typing import Optional

# Epoch AI data endpoints - direct CSV access
DATASETS = {
    'all': "https://epoch.ai/data/all_ai_models.csv",
    'notable': "https://epoch.ai/data/notable_ai_models.csv",
    'frontier': "https://epoch.ai/data/frontier_ai_models.csv",
    'large_scale': "https://epoch.ai/data/large_scale_ai_models.csv",
}

USER_AGENT = 'Mozilla/5.0 (compatible; AIResearch/1.0)'


def make_request(url: str) -> Optional[str]:
    """Make HTTP request."""
    req = urllib.request.Request(url)
    req.add_header('User-Agent', USER_AGENT)

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


def get_models(dataset: str = 'notable') -> list[dict]:
    """Fetch and parse model data from Epoch AI.

    Args:
        dataset: 'all', 'notable', 'frontier', or 'large_scale'
    """
    url = DATASETS.get(dataset, DATASETS['notable'])
    content = make_request(url)
    if not content:
        return []

    reader = csv.DictReader(io.StringIO(content))
    return list(reader)


def format_flops(flops_val) -> str:
    """Format FLOPs value to readable string."""
    try:
        flops = float(flops_val or 0)
        if flops >= 1e24:
            return f"{flops/1e24:.1f}e24"
        elif flops >= 1e21:
            return f"{flops/1e21:.1f}e21"
        elif flops >= 1e18:
            return f"{flops/1e18:.1f}e18"
        elif flops >= 1e15:
            return f"{flops/1e15:.1f}e15"
        elif flops > 0:
            return f"{flops:.1e}"
        else:
            return "N/A"
    except:
        return "N/A"


def format_params(params_val) -> str:
    """Format parameter count to readable string."""
    try:
        params = float(params_val or 0)
        if params >= 1e12:
            return f"{params/1e12:.1f}T"
        elif params >= 1e9:
            return f"{params/1e9:.0f}B"
        elif params >= 1e6:
            return f"{params/1e6:.0f}M"
        elif params > 0:
            return f"{params:.0f}"
        else:
            return "N/A"
    except:
        return "N/A"


def list_models(models: list[dict], limit: int = 20):
    """List recent notable models."""
    def get_date(m):
        try:
            return datetime.strptime(m.get('Publication date', '1900-01-01'), '%Y-%m-%d')
        except:
            return datetime.min

    sorted_models = sorted(models, key=get_date, reverse=True)

    print(f"=== Recent AI Models (showing {min(limit, len(sorted_models))}/{len(models)}) ===\n")

    for m in sorted_models[:limit]:
        name = (m.get('Model') or 'Unknown')[:60]
        org = m.get('Organization', 'Unknown')
        date = m.get('Publication date', 'N/A')
        domain = m.get('Domain', 'N/A')
        compute = format_flops(m.get('Training compute (FLOP)'))
        params = format_params(m.get('Parameters'))

        print(f"{name}")
        print(f"  {org} | {date} | {domain}")
        print(f"  Compute: {compute} FLOP | Params: {params}")
        print()


def search_models(models: list[dict], query: str):
    """Search models by name."""
    query_lower = query.lower()
    matches = [m for m in models if query_lower in (m.get('Model') or '').lower()]

    if not matches:
        print(f"No models found matching '{query}'")
        return

    print(f"=== Models matching '{query}' ({len(matches)} found) ===\n")
    list_models(matches, limit=50)


def filter_by_org(models: list[dict], org: str):
    """Filter models by organization."""
    org_lower = org.lower()
    matches = [m for m in models if org_lower in (m.get('Organization') or '').lower()]

    if not matches:
        print(f"No models found for organization '{org}'")
        return

    print(f"=== Models from '{org}' ({len(matches)} found) ===\n")

    # Sort by compute
    def get_compute(m):
        try:
            return float(m.get('Training compute (FLOP)') or 0)
        except:
            return 0

    sorted_models = sorted(matches, key=get_compute, reverse=True)

    for m in sorted_models[:30]:
        name = (m.get('Model') or 'Unknown')[:50]
        date = m.get('Publication date', 'N/A')
        compute = format_flops(m.get('Training compute (FLOP)'))
        params = format_params(m.get('Parameters'))

        print(f"{name}")
        print(f"  {date} | Compute: {compute} FLOP | Params: {params}")
        print()


def top_by_compute(models: list[dict], n: int = 10):
    """Show top N models by training compute."""
    def get_compute(m):
        try:
            return float(m.get('Training compute (FLOP)') or 0)
        except:
            return 0

    sorted_models = sorted(models, key=get_compute, reverse=True)

    print(f"=== Top {n} Models by Training Compute ===\n")

    for i, m in enumerate(sorted_models[:n], 1):
        name = (m.get('Model') or 'Unknown')[:50]
        org = m.get('Organization', 'Unknown')
        date = m.get('Publication date', 'N/A')
        compute = format_flops(m.get('Training compute (FLOP)'))
        params = format_params(m.get('Parameters'))

        print(f"{i:2}. {name}")
        print(f"    {org} | {date}")
        print(f"    Compute: {compute} FLOP | Params: {params}")
        print()


def filter_by_year(models: list[dict], year: int):
    """Filter models by publication year."""
    matches = [m for m in models if (m.get('Publication date') or '').startswith(str(year))]

    if not matches:
        print(f"No models found for year {year}")
        return

    print(f"=== Models from {year} ({len(matches)} found) ===\n")

    # Sort by compute
    def get_compute(m):
        try:
            return float(m.get('Training compute (FLOP)') or 0)
        except:
            return 0

    sorted_models = sorted(matches, key=get_compute, reverse=True)

    for i, m in enumerate(sorted_models[:30], 1):
        name = (m.get('Model') or 'Unknown')[:50]
        org = m.get('Organization', 'Unknown')
        compute = format_flops(m.get('Training compute (FLOP)'))
        params = format_params(m.get('Parameters'))

        print(f"{i:2}. {name}")
        print(f"    {org} | Compute: {compute} FLOP | Params: {params}")
        print()


def show_stats(models: list[dict]):
    """Show dataset statistics."""
    print(f"=== Epoch AI Dataset Statistics ===\n")
    print(f"Total models: {len(models)}")

    # Count by organization
    orgs = {}
    for m in models:
        org = m.get('Organization', 'Unknown')
        orgs[org] = orgs.get(org, 0) + 1

    print(f"\nTop organizations by model count:")
    for org, count in sorted(orgs.items(), key=lambda x: -x[1])[:15]:
        print(f"  {count:3} - {org}")

    # Count by domain
    domains = {}
    for m in models:
        domain = m.get('Domain', 'Unknown')
        domains[domain] = domains.get(domain, 0) + 1

    print(f"\nModels by domain:")
    for domain, count in sorted(domains.items(), key=lambda x: -x[1])[:10]:
        print(f"  {count:3} - {domain[:50]}")

    # Year distribution
    years = {}
    for m in models:
        date = m.get('Publication date', '')
        if date and len(date) >= 4:
            year = date[:4]
            years[year] = years.get(year, 0) + 1

    print(f"\nModels by year (recent):")
    for year in sorted(years.keys(), reverse=True)[:10]:
        print(f"  {year}: {years[year]}")


def main():
    dataset = 'notable'

    # Check for dataset flag
    args = sys.argv[1:]
    if args and args[0] in DATASETS:
        dataset = args[0]
        args = args[1:]

    if not args:
        # Default: list recent models
        models = get_models(dataset)
        if models:
            list_models(models)
        else:
            print("Failed to fetch model data")
        return

    cmd = args[0].lower()
    models = get_models(dataset)

    if not models:
        print("Failed to fetch model data")
        return

    if cmd == 'search' and len(args) >= 2:
        search_models(models, ' '.join(args[1:]))
    elif cmd == 'org' and len(args) >= 2:
        filter_by_org(models, ' '.join(args[1:]))
    elif cmd == 'top':
        n = int(args[1]) if len(args) >= 2 else 10
        top_by_compute(models, n)
    elif cmd == 'year' and len(args) >= 2:
        filter_by_year(models, int(args[1]))
    elif cmd == 'stats':
        show_stats(models)
    else:
        print(__doc__)
        print(f"\nAvailable datasets: {', '.join(DATASETS.keys())}")


if __name__ == '__main__':
    main()
