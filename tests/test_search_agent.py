from app.agents.search_agent import SearchAgent

def test_valid_topic():

    agent = SearchAgent()

    result = agent.search_topic("cloud computing")

    assert result is not None