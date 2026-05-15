from app.agents.search_agent import SearchAgent
from app.agents.validation_agent import ValidationAgent
from app.agents.response_agent import ResponseAgent

class CoordinatorAgent:

    def process_request(self, topic):

        search_agent = SearchAgent()
        validation_agent = ValidationAgent()
        response_agent = ResponseAgent()

        result = search_agent.search_topic(topic)

        is_valid = validation_agent.validate(result)

        if not is_valid:
            return "No relevant information found."

        return response_agent.generate_response(topic, result)