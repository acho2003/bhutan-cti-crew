# src/tools/cyber_tools.py
from crewai.tools import tool
from src.utils.data_sources import get_nvd_cve_data, get_exa_api_threat_data
import json
from datetime import datetime, timedelta

@tool("NVD CVE Fetcher")
def nvd_cve_fetcher(query: str) -> str:
    """Fetch CVE data from NIST NVD.

    Accepts specific CVE ID like 'CVE-2024-XXXX' or 'recent' to fetch recent CVEs (last 7 days).
    Returns JSON string of formatted CVE entries.
    """
    if query.lower().startswith('cve-'):
        cves = get_nvd_cve_data(cve_id=query)
    elif 'recent' in query.lower():
        cves = get_nvd_cve_data(last_n_days=7)
    else:
        return "Please provide a specific CVE ID (e.g., CVE-2024-XXXX) or ask for 'recent CVEs'."

    if not cves:
        return "No CVE data found for the given query."

    formatted_cves = []
    for cve_item in cves:
        cve_data = cve_item.get('cve', {})
        cve_id = cve_data.get('id', 'N/A')
        description = "N/A"
        for desc in cve_data.get('descriptions', []):
            if desc.get('lang') == 'en':
                description = desc.get('value')
                break
        severity = "N/A"
        cvss_v31 = cve_data.get('metrics', {}).get('cvssMetricV31', [])
        if cvss_v31:
            severity = cvss_v31[0].get('cvssData', {}).get('baseSeverity', 'N/A')

        formatted_cves.append({
            "cve_id": cve_id,
            "description": description,
            "severity": severity,
            "published": cve_data.get('published', 'N/A')
        })
    return json.dumps(formatted_cves, indent=2)


@tool("Exa Threat Intelligence Searcher")
def exa_threat_intelligence_searcher(query: str) -> str:
    """Search the Exa API for recent threat intelligence related to `query`.

    Returns a JSON string with up to 5 summarized results (title, url, published, snippet).
    """
    start_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')
    exa_results = get_exa_api_threat_data(query=query, num_results=5, start_date_str=start_date)

    if not exa_results:
        return "No relevant threat intelligence found via Exa API for the query."

    formatted_results = []
    for item in exa_results:
        formatted_results.append({
            "title": item.get('title', 'N/A'),
            "url": item.get('url', 'N/A'),
            "published": item.get('publishedDate', 'N/A'),
            "content_snippet": (item.get('text')[:500] + "...") if item.get('text') else 'N/A'
        })
    return json.dumps(formatted_results, indent=2)


# Provide a class wrapper so importing CyberTools stays compatible with existing code
class CyberTools:
    nvd_cve_fetcher = staticmethod(nvd_cve_fetcher)
    exa_threat_intelligence_searcher = staticmethod(exa_threat_intelligence_searcher)
