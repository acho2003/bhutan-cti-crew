# src/tasks.py
from crewai import Task

class CyberSecurityTasks:
    def gather_threat_intel_task(self, gatherer_agent, query: str):
        """Create a Task instructing the gatherer to collect threat intel."""
        instruction = (
            f"Gather the latest threat intelligence for: '{query}'. "
            "Use the NVD CVE Fetcher first for CVE lookups when applicable, then Exa Threat Intelligence Searcher "
            "for news, blog posts, and vendor advisories. Focus on last 7 days."
        )
        description = (
            "Collect raw threat intelligence items (CVE entries, vendor advisories, news articles) "
            "relevant to the query. Use both NVD and Exa API tools where appropriate."
        )
        expected_output = (
            "Return a JSON-serializable list of items. Each item should include at minimum: "
            "title/source, url (if applicable), published date, short text snippet, and a tag indicating source (NVD/Exa)."
        )
        return Task(
            name="Gather Threat Intelligence",
            agent=gatherer_agent,
            instruction=instruction,
            description=description,
            expected_output=expected_output
        )

    def analyze_vulnerabilities_task(self, analyst_agent, context=None):
        """Create a Task instructing the analyst to analyze gathered intel (context contains gather task outputs)."""
        instruction = (
            "Analyze the collected CVE and threat intelligence. Prioritize high-severity issues, identify affected software and "
            "potential impact, and list plausible exploitation scenarios. Produce a structured summary for the report writer."
        )
        description = (
            "Take the raw intelligence items provided in context and produce a prioritized analysis of vulnerabilities and threats. "
            "Highlight CVEs of highest concern, map them to affected assets/software, and indicate exploitation likelihood."
        )
        expected_output = (
            "Return a JSON-serializable structure (list/dict) containing: prioritized findings (severity, CVE id if applicable), "
            "impact summary, likelihood rating, and recommended next-steps for each finding."
        )
        return Task(
            name="Analyze Vulnerabilities",
            agent=analyst_agent,
            instruction=instruction,
            description=description,
            expected_output=expected_output,
            context=context or []
        )

    def generate_report_task(self, reporter_agent, context=None):
        """Create a Task instructing the reporter to synthesize the final report from analysis."""
        instruction = (
            "Using the analysis results, produce a clear, structured report with executive summary, technical findings, "
            "recommended mitigations, and prioritized action items for IT teams and CISO."
        )
        description = (
            "Synthesize the analysis into a human-readable report suitable for both technical teams and executive stakeholders. "
            "Include an executive summary and a prioritized action plan."
        )
        expected_output = (
            "Return a markdown-formatted string containing: Executive Summary, Key Findings, Detailed Technical Findings, "
            "Recommended Mitigations (with priorities), and an Appendix with raw data references."
        )
        return Task(
            name="Generate Report",
            agent=reporter_agent,
            instruction=instruction,
            description=description,
            expected_output=expected_output,
            context=context or []
        )
