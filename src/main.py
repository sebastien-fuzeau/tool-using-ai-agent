from __future__ import annotations

import asyncio
import logging

from dotenv import load_dotenv

from src.agent import ToolUsingAgent
from src.llm import LLMClient
from src.logging_config import setup_logging


async def main() -> None:
    load_dotenv()
    setup_logging()

    logger = logging.getLogger("main")
    logger.info("Tool-using agent started")

    goal = input("Objectif: ").strip()
    if not goal:
        print("Objectif vide.")
        return

    agent = ToolUsingAgent(llm=LLMClient())
    result = await agent.run(goal)

    print("\n=== PLAN ===\n")
    print(result.plan)

    print("\n=== TRACE ===\n")
    for step in result.trace:
        print(f"Step {step.step_index}")
        print(step.llm_output)
        if step.observation:
            print("->", step.observation)
        print()

    print("\n=== REPONSE FINALE ===\n")
    print(result.final_answer)


if __name__ == "__main__":
    asyncio.run(main())
