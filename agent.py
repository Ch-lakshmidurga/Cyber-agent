from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='1. Cybersecurity Agent: Software or systems that monitor and protect computer networks and systems from cyber threats.
2. Cyber Intelligence Agent: Gathers and analyzes information on potential cyber threats, providing insights to security teams.
3. Incident Response Agent: Responds to and manages cybersecurity incidents, such as data breaches or malware outbreaks.
4. Threat Hunting Agent: Proactively searches for and identifies potential security threats within an organization's network.
',
)
