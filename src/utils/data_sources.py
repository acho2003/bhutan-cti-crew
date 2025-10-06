# src/utils/data_sources.py
import datetime

def get_nvd_cve_data(cve_id: str = None, last_n_days: int = None):
    """Stub: returns example CVE format objects. Replace with a real NVD API client."""
    if cve_id:
        return [{
            "cve": {
                "id": cve_id.upper(),
                "descriptions": [{"lang": "en", "value": "Example CVE description"}],
                "metrics": {"cvssMetricV31": [{"cvssData": {"baseSeverity": "HIGH"}}]},
                "published": datetime.datetime.now().isoformat()
            }
        }]
    if last_n_days:
        return [{
            "cve": {
                "id": "CVE-2025-0001",
                "descriptions": [{"lang": "en", "value": "Recent CVE example"}],
                "metrics": {"cvssMetricV31": [{"cvssData": {"baseSeverity": "CRITICAL"}}]},
                "published": datetime.datetime.now().isoformat()
            }
        }]
    return []

def get_exa_api_threat_data(query: str, num_results: int = 5, start_date_str: str = None):
    """Stub: returns example results from an Exa-like threat API. Replace with the real Exa API call."""
    now = datetime.datetime.now().isoformat()
    return [
        {"title": f"Example result for {query}", "url": "https://example.com/article", "publishedDate": now, "text": "Example content snippet..." }
    ][:num_results]
