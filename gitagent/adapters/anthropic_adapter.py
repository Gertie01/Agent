def to_claude_format(agent_config):
    return {"system": agent_config['behavior'], "messages": []}