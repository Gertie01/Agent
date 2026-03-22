def to_openai_format(agent_config):
    return {"model": "gpt-4", "messages": [{"role": "system", "content": agent_config['behavior']}]}