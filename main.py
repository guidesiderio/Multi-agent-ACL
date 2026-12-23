import logging
import os
import sys

from langchain.agents import create_agent
from langchain.messages import HumanMessage

from agents import delegate_to_subagent1, delegate_to_subagent2
from models import get_openai_model
from prompts import USER_PROMPT_FOR_MAIN_AGENT, WEDDING_PLANNER_AGENT_PROMPT

# configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

REQUIRED_KEYS = ("OPENAI_API_KEY", "TAVILY_API_KEY")


def check_api_keys() -> None:
    """Exit with an error naming every missing key, never showing any value."""
    missing = [name for name in REQUIRED_KEYS if not os.getenv(name, "").strip()]
    if missing:
        sys.exit(f"Erro: defina {' e '.join(missing)} no ambiente ou no arquivo .env.")


def main() -> None:
    check_api_keys()

    # asking user for their requeriments for their wedding
    logging.info("Asking user for their wedding requirements...")
    user_requirements = input("Please provide your requirements for your wedding: ")

    # updating the system prompt
    update_system_prompt = WEDDING_PLANNER_AGENT_PROMPT.format(requirements=user_requirements)

    # creating the main agent
    logging.info("Creating the main agent...")
    main_wedding_planner_agent = create_agent(
        model=get_openai_model(),
        tools=[delegate_to_subagent1, delegate_to_subagent2],
        name="Wedding_Planner",
        system_prompt=update_system_prompt,
    )

    # invoking the main agent with the user prompt
    logging.info("Invoking the main agent with the user prompt...")
    response_main_agent = main_wedding_planner_agent.invoke(
        {"messages": [HumanMessage(content=USER_PROMPT_FOR_MAIN_AGENT)]}
    )

    # printing the final response from the main agent
    logging.info("Final response from the main agent:")
    print(response_main_agent["messages"][-1].content)


if __name__ == "__main__":
    main()
