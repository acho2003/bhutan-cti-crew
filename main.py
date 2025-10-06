# main.py
import os
from crewai import LLM, Crew
from src.agents import CyberSecurityAgents
from src.tasks import CyberSecurityTasks

# Ensure Ollama base is set
os.environ["OLLAMA_API_BASE"] = os.environ.get("OLLAMA_API_BASE", "http://localhost:11434")
# Avoid accidental OpenAI fallback in this process
if "OPENAI_API_KEY" in os.environ:
    del os.environ["OPENAI_API_KEY"]

# Create a crewai LLM telling litellm to use Ollama provider explicitly
ollama_llm = LLM(model="ollama/phi3", base_url=os.environ["OLLAMA_API_BASE"])

def run_cyber_crew(threat_query: str):
    agents = CyberSecurityAgents(llm=ollama_llm)
    tasks = CyberSecurityTasks()

    gatherer = agents.threat_intelligence_gatherer()
    analyst = agents.vulnerability_analyst()
    reporter = agents.report_writer()

    gather_task = tasks.gather_threat_intel_task(gatherer, threat_query)
    analyze_task = tasks.analyze_vulnerabilities_task(analyst, context=[gather_task])
    report_task = tasks.generate_report_task(reporter, context=[analyze_task])

    cyber_crew = Crew(
        agents=[gatherer, analyst, reporter],
        tasks=[gather_task, analyze_task, report_task],
        llm=ollama_llm,
        verbose=True
    )

    print("### Starting Cyber Threat Intelligence Crew ###")
    result = cyber_crew.kickoff()  # synchronous kickoff
    print("\n### Crew Work Complete ###")
    return result

if __name__ == "__main__":
    threat_topic = "latest ransomware attacks targeting critical infrastructure"
    print(f"Running CTI crew for: {threat_topic}")
    final_report = run_cyber_crew(threat_topic)

    report_filename = f"cyber_threat_report_{threat_topic.replace(' ', '_').replace(':', '')}.md"
    if final_report:
        with open(report_filename, "w", encoding="utf-8") as f:
            f.write(str(final_report))
        print(f"\nReport saved to {report_filename}")
    else:
        print("\nCrew finished with no output to save.")
