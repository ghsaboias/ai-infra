#!/usr/bin/env python3
"""
SEC EDGAR Data Fetcher

Fetches company filings and financial data from SEC EDGAR API.
Uses structured XBRL data when available for accurate extraction.

Usage:
    python sec_fetcher.py NVDA          # Get latest filings for NVIDIA
    python sec_fetcher.py META 10-K     # Get Meta's 10-K filings
    python sec_fetcher.py GOOGL financials  # Extract key financials
"""

import urllib.request
import json
import sys
import re
from typing import Optional

# CIK lookup for common AI-related companies
CIK_MAP = {
    'NVDA': '0001045810',
    'NVIDIA': '0001045810',
    'AMD': '0000002488',
    'INTC': '0000050863',
    'INTEL': '0000050863',
    'META': '0001326801',
    'GOOGL': '0001652044',
    'GOOG': '0001652044',
    'ALPHABET': '0001652044',
    'MSFT': '0000789019',
    'MICROSOFT': '0000789019',
    'AMZN': '0001018724',
    'AMAZON': '0001018724',
    'ORCL': '0001341439',
    'ORACLE': '0001341439',
    'TSM': '0001046179',
    'TSMC': '0001046179',
}

USER_AGENT = 'PersonalResearch contact@example.com'


def make_request(url: str) -> dict | str | None:
    """Make HTTP request with proper headers for SEC."""
    req = urllib.request.Request(url)
    req.add_header('User-Agent', USER_AGENT)

    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            content = response.read().decode('utf-8', errors='ignore')
            if url.endswith('.json'):
                return json.loads(content)
            return content
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return None


def get_company_info(ticker: str) -> Optional[dict]:
    """Get company submission data from SEC."""
    cik = CIK_MAP.get(ticker.upper())
    if not cik:
        print(f"Unknown ticker: {ticker}")
        print(f"Known tickers: {', '.join(sorted(CIK_MAP.keys()))}")
        return None

    url = f"https://data.sec.gov/submissions/CIK{cik}.json"
    return make_request(url)


def get_company_facts(ticker: str) -> Optional[dict]:
    """Get XBRL company facts (structured financial data)."""
    cik = CIK_MAP.get(ticker.upper())
    if not cik:
        return None

    url = f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json"
    return make_request(url)


def list_filings(ticker: str, form_type: str = None, limit: int = 10):
    """List recent filings for a company."""
    data = get_company_info(ticker)
    if not data:
        return

    print(f"=== {data.get('name')} ({ticker.upper()}) ===")
    print(f"CIK: {data.get('cik')}")
    print(f"SIC: {data.get('sic')} - {data.get('sicDescription')}")
    print(f"Fiscal Year End: {data.get('fiscalYearEnd')}")
    print()

    filings = data.get('filings', {}).get('recent', {})
    forms = filings.get('form', [])
    dates = filings.get('filingDate', [])
    accessions = filings.get('accessionNumber', [])
    descriptions = filings.get('primaryDocument', [])

    print(f"Recent filings{' (' + form_type + ')' if form_type else ''}:")
    count = 0
    for i, form in enumerate(forms):
        if form_type and form != form_type:
            continue
        if count >= limit:
            break

        acc = accessions[i].replace('-', '')
        cik = CIK_MAP.get(ticker.upper()).lstrip('0')
        doc = descriptions[i] if i < len(descriptions) else ''

        print(f"  {form:8} {dates[i]}  {doc[:40]}")
        print(f"           https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/")
        count += 1


def extract_financials(ticker: str):
    """Extract key financial metrics from XBRL data."""
    facts = get_company_facts(ticker)
    if not facts:
        print(f"Could not fetch XBRL facts for {ticker}")
        return

    company = facts.get('entityName', ticker)
    print(f"=== {company} Financial Data (XBRL) ===\n")

    us_gaap = facts.get('facts', {}).get('us-gaap', {})

    # Key metrics to extract
    metrics = [
        ('Revenues', 'Revenue'),
        ('RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenue (GAAP)'),
        ('GrossProfit', 'Gross Profit'),
        ('OperatingIncomeLoss', 'Operating Income'),
        ('NetIncomeLoss', 'Net Income'),
        ('PaymentsToAcquirePropertyPlantAndEquipment', 'CapEx'),
        ('PropertyPlantAndEquipmentNet', 'PP&E Net'),
        ('CashAndCashEquivalentsAtCarryingValue', 'Cash'),
    ]

    for xbrl_tag, label in metrics:
        if xbrl_tag in us_gaap:
            metric_data = us_gaap[xbrl_tag]
            units = metric_data.get('units', {})

            # Get USD values
            usd_values = units.get('USD', [])
            if usd_values:
                # Get most recent annual (10-K) values
                annual = [v for v in usd_values if v.get('form') == '10-K']
                if annual:
                    recent = sorted(annual, key=lambda x: x.get('end', ''))[-3:]
                    print(f"{label}:")
                    for v in recent:
                        val = v.get('val', 0)
                        end = v.get('end', 'N/A')
                        fy = v.get('fy', 'N/A')
                        # Format as billions/millions
                        if val >= 1e9:
                            formatted = f"${val/1e9:.2f}B"
                        elif val >= 1e6:
                            formatted = f"${val/1e6:.0f}M"
                        else:
                            formatted = f"${val:,.0f}"
                        print(f"  FY{fy} ({end}): {formatted}")
                    print()


def extract_segment_revenue(ticker: str):
    """Extract segment-level revenue (e.g., Data Center for NVIDIA)."""
    facts = get_company_facts(ticker)
    if not facts:
        return

    company = facts.get('entityName', ticker)
    print(f"=== {company} Segment Data ===\n")

    # Check all fact namespaces
    for namespace, ns_facts in facts.get('facts', {}).items():
        for tag, data in ns_facts.items():
            # Look for segment-related tags
            if 'segment' in tag.lower() or 'revenue' in tag.lower():
                units = data.get('units', {})
                usd = units.get('USD', [])
                if usd:
                    # Check if it has segment dimension
                    segmented = [v for v in usd if v.get('segment')]
                    if segmented:
                        print(f"{tag}:")
                        recent = sorted(segmented, key=lambda x: x.get('end', ''))[-5:]
                        for v in recent:
                            seg = v.get('segment', {})
                            val = v.get('val', 0)
                            if val >= 1e9:
                                formatted = f"${val/1e9:.2f}B"
                            else:
                                formatted = f"${val/1e6:.0f}M"
                            print(f"  {seg}: {formatted} ({v.get('end')})")
                        print()


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("\nKnown tickers:")
        for ticker in sorted(set(CIK_MAP.keys())):
            if ticker.isupper() and len(ticker) <= 5:
                print(f"  {ticker}")
        return

    ticker = sys.argv[1].upper()

    if len(sys.argv) >= 3:
        arg = sys.argv[2].upper()
        if arg in ['10-K', '10-Q', '8-K', '4', 'DEF 14A']:
            list_filings(ticker, arg)
        elif arg == 'FINANCIALS':
            extract_financials(ticker)
        elif arg == 'SEGMENTS':
            extract_segment_revenue(ticker)
        else:
            list_filings(ticker, arg)
    else:
        list_filings(ticker)


if __name__ == '__main__':
    main()
