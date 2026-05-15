from app.agents.coordinator_agent import CoordinatorAgent

def main():

    agent = CoordinatorAgent()

    while True:

        topic = input("Enter research topic: ")

        if topic.lower() == "exit":
            break

        response = agent.process_request(topic)

        print("\n")
        print(response)

if __name__ == "__main__":
    main()