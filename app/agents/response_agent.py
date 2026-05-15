class ResponseAgent:

    def generate_response(self, topic, result):

        response = f"Research summary for {topic}:\n"

        for item in result:
            response += f"- {item}\n"

        return response