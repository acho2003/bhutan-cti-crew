# src/agents.py
from crewai import Agent
from crewai import LLM  # not strictly required here, main supplies llm to Crew
from src.tools.cyber_tools import CyberTools

class CyberSecurityAgents:
    def __init__(self, llm=None):
        # llm is used when constructing Agents; Crew may also override/centralize llm
        self.llm = llm

    def threat_intelligence_gatherer(self):
        return Agent(
            role='Cyber Threat Intelligence Gatherer',
            goal='Collect raw cyber threat intelligence from various sources including NVD and real-time web search via Exa API.',
            backstory="""You are an expert in OSINT (Open Source Intelligence) for cybersecurity.
                         Your primary task is to efficiently gather relevant and up-to-date information
                         on CVEs, phishing campaigns, malware, and other cyber threats using the most
                         advanced web search and vulnerability databases.""",
            verbose=True,
            allow_delegation=False,
            tools=[CyberTools.nvd_cve_fetcher, CyberTools.exa_threat_intelligence_searcher],
            llm=self.llm
        )

    def vulnerability_analyst(self):
        return Agent(
            role='Vulnerability Assessment Analyst',
            goal='Analyze collected CVE data and other threat intelligence to identify potential vulnerabilities and their impact.',
            backstory="""You are a meticulous cybersecurity analyst specializing in vulnerability assessment.
                         You can understand complex technical details of CVEs and correlate them with
                         general threat intelligence to determine real-world impact and exploitability.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def report_writer(self):
        return Agent(
            role='Cybersecurity Report Writer',
            goal='Generate structured, human-readable reports with actionable recommendations for IT teams and CISOs.',
            backstory="""You are a skilled technical writer with deep expertise in cybersecurity.
                         You can synthesize complex technical information into clear, concise, and actionable
                         reports, suitable for both technical and non-technical audiences.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
