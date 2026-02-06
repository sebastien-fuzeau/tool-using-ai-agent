import asyncio

from src.agent import ToolUsingAgent
from src.llm import LLMClient


def test_agent_uses_calculator_tool_e2e():
    agent = ToolUsingAgent(llm=LLMClient())

    result = asyncio.run(
        agent.run("Calcule 12 * (5 + 3)")
    )

    assert result.plan
    assert result.trace
    assert any(step.tool_call for step in result.trace)
    assert "Résultat" in result.trace[0].observation
    assert result.final_answer
