from refundflow_ai.agent import root_agent


def test_agent_is_configured():
    assert root_agent.name == "refundflow_ai_agent"
