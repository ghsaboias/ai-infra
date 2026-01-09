#!/usr/bin/env python3
"""
EIA API Fetcher - US Energy Information Administration data

Usage:
    python eia_fetcher.py                     # Show available routes
    python eia_fetcher.py generation          # US total generation by fuel (annual)
    python eia_fetcher.py generation monthly  # Monthly data
    python eia_fetcher.py nuclear             # Nuclear generation trends
    python eia_fetcher.py capacity            # Generator capacity by technology
    python eia_fetcher.py capacity nuclear    # Nuclear capacity only
    python eia_fetcher.py state TX            # Texas generation by fuel

API: https://api.eia.gov/v2/
Docs: https://www.eia.gov/opendata/documentation.php
"""

import sys
import json
from urllib.request import Request, urlopen
from urllib.parse import urlencode

BASE_URL = "https://api.eia.gov/v2"
API_KEY = "DEMO_KEY"  # Works for testing; register for production key

def fetch(path, params=None):
    """Fetch from EIA API."""
    url = f"{BASE_URL}{path}"
    if params:
        params['api_key'] = API_KEY
        url += "?" + urlencode(params, doseq=True)
    else:
        url += f"?api_key={API_KEY}"

    req = Request(url)
    req.add_header('User-Agent', 'ai-infra-research/1.0')

    with urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())

def show_routes():
    """Show available electricity routes."""
    data = fetch("/electricity")
    print("EIA Electricity API Routes:\n")
    for route in data['response']['routes']:
        print(f"  {route['id']}")
        print(f"    {route['description'][:70]}...\n")

def get_generation(frequency='annual', fuel=None, state=None, years=5):
    """Get electricity generation data."""
    params = {
        'frequency': frequency,
        'data[]': 'generation',
        'facets[sectorid][]': '99',  # All sectors
        'sort[0][column]': 'period',
        'sort[0][direction]': 'desc',
        'length': 50
    }

    if state:
        params['facets[location][]'] = state
    else:
        params['facets[location][]'] = 'US'

    if fuel:
        fuel_map = {
            'nuclear': 'NUC', 'nuc': 'NUC',
            'coal': 'COW', 'gas': 'NG', 'solar': 'SUN',
            'wind': 'WND', 'hydro': 'HYC', 'all': 'ALL'
        }
        params['facets[fueltypeid][]'] = fuel_map.get(fuel.lower(), fuel.upper())

    data = fetch("/electricity/electric-power-operational-data/data", params)

    print(f"US Electricity Generation ({frequency})")
    print(f"Source: EIA Form 923\n")

    # Group by period
    by_period = {}
    for row in data['response']['data']:
        period = row['period']
        fuel_type = row['fuelTypeDescription']
        gen = float(row['generation']) if row['generation'] else 0

        if period not in by_period:
            by_period[period] = {}
        by_period[period][fuel_type] = gen

    # Print
    for period in sorted(by_period.keys(), reverse=True)[:years]:
        print(f"{period}:")
        for fuel_type, gen in sorted(by_period[period].items(), key=lambda x: -x[1]):
            if gen > 1000:
                print(f"  {fuel_type:20} {gen/1000:>8.1f} TWh")

def get_capacity(technology=None):
    """Get generator capacity data."""
    params = {
        'frequency': 'monthly',
        'data[]': 'nameplate-capacity-mw',
        'facets[status][]': 'OP',  # Operating only
        'sort[0][column]': 'period',
        'sort[0][direction]': 'desc',
        'length': 100
    }

    if technology:
        tech_map = {
            'nuclear': 'Nuclear', 'solar': 'Solar Photovoltaic',
            'wind': 'Onshore Wind Turbine', 'gas': 'Natural Gas Fired Combined Cycle',
            'coal': 'Conventional Steam Coal', 'battery': 'Batteries'
        }
        params['facets[technology][]'] = tech_map.get(technology.lower(), technology)

    data = fetch("/electricity/operating-generator-capacity/data", params)

    print(f"US Generator Capacity (Operating)")
    print(f"Source: EIA Forms 860, 860M\n")

    # Aggregate by technology
    by_tech = {}
    latest_period = None
    for row in data['response']['data']:
        if not latest_period:
            latest_period = row['period']
        if row['period'] != latest_period:
            continue

        tech = row.get('technology', 'Unknown')
        cap = float(row['nameplate-capacity-mw']) if row.get('nameplate-capacity-mw') else 0
        by_tech[tech] = by_tech.get(tech, 0) + cap

    print(f"Period: {latest_period}\n")
    for tech, cap in sorted(by_tech.items(), key=lambda x: -x[1])[:15]:
        print(f"  {tech:40} {cap/1000:>8.1f} GW")

def get_nuclear():
    """Get nuclear-specific data."""
    print("US Nuclear Generation Trends\n")

    # Annual generation
    params = {
        'frequency': 'annual',
        'data[]': 'generation',
        'facets[fueltypeid][]': 'NUC',
        'facets[location][]': 'US',
        'facets[sectorid][]': '99',
        'sort[0][column]': 'period',
        'sort[0][direction]': 'desc',
        'length': 10
    }

    data = fetch("/electricity/electric-power-operational-data/data", params)

    print("Annual Generation (TWh):")
    for row in data['response']['data']:
        gen = float(row['generation']) if row['generation'] else 0
        print(f"  {row['period']}: {gen/1000:>6.1f} TWh")

def main():
    args = sys.argv[1:]

    if not args:
        show_routes()
        return

    cmd = args[0].lower()

    if cmd == 'generation':
        freq = args[1] if len(args) > 1 else 'annual'
        get_generation(frequency=freq)
    elif cmd == 'nuclear':
        get_nuclear()
    elif cmd == 'capacity':
        tech = args[1] if len(args) > 1 else None
        get_capacity(technology=tech)
    elif cmd == 'state':
        state = args[1].upper() if len(args) > 1 else 'TX'
        get_generation(state=state)
    else:
        print(f"Unknown command: {cmd}")
        print("Commands: generation, nuclear, capacity, state")

if __name__ == '__main__':
    main()
