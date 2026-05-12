from llm_processor.agents import DeepSeekAgent


def main():

    agent = DeepSeekAgent()

    response = agent.chat("介绍一下你自己")

    print(response)


if __name__ == "__main__":
    main()