from app.tools.json_loader_tool import load_json_data

class SearchAgent:

    def search_topic(self, topic):

        data = load_json_data()

        if topic.lower() in data:
            return data[topic.lower()]

        return None