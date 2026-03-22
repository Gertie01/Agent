from crewai import Agent

def to_crewai_agent(agent_config):
    return Agent(role=agent_config['role'], goal=agent_config['goal'], backstory=agent_config['behavior'])