from __future__ import annotations

import logging
from typing import List

from src.llm import LLMClient
from src.memory import AgentMemory
from src.prompts import BASE_SYSTEM_PROMPT, make_final_prompt, make_planning_prompt, make_step_prompt
from src.tool_call_parser import parse_tool_call
from src.tools.registry import ToolRegistry
from src.types import AgentResult, AgentTraceStep

logger = logging.getLogger("agent")


class ToolUsingAgent:
    def __init__(self, llm: LLMClient) -> None:
        self.llm = llm
        self.tools = ToolRegistry()
        self.memory = AgentMemory()

    async def run(self, goal: str, max_steps: int = 5) -> AgentResult:
        logger.info("Agent run started", extra={"goal": goal})

        system_prompt = BASE_SYSTEM_PROMPT.format(tools=self.tools.describe())

        # ---- PLAN ----
        plan = await self.llm.chat(
            [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": make_planning_prompt(goal)},
            ]
        )

        trace: List[AgentTraceStep] = []

        # ---- EXECUTION LOOP ----
        for step_index in range(1, max_steps + 1):
            logger.info("Executing step %s", step_index)

            step_prompt = make_step_prompt(
                goal=goal,
                plan=plan,
                step_index=step_index,
                observations=self.memory.last(),
            )

            output = await self.llm.chat(
                [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": step_prompt},
                ]
            )

            tool_call = parse_tool_call(output)

            if tool_call:
                logger.info("Tool call detected", extra={"tool": tool_call.tool})
                tool = self.tools.get(tool_call.tool)

                if not tool:
                    observation = f"Erreur: outil inconnu {tool_call.tool}"
                else:
                    observation = tool.run(tool_call.args)

                self.memory.add(f"Observation: {observation}")

                trace.append(
                    AgentTraceStep(
                        step_index=step_index,
                        llm_output=output,
                        tool_call=tool_call,
                        observation=observation,
                    )
                )
                continue

            # Pas d'outil → réponse finale anticipée
            trace.append(
                AgentTraceStep(
                    step_index=step_index,
                    llm_output=output,
                    tool_call=None,
                    observation=None,
                )
            )
            break

        # ---- FINAL ANSWER ----
        final_answer = await self.llm.chat(
            [
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": make_final_prompt(goal, plan, self.memory.observations),
                },
            ]
        )

        logger.info("Agent run finished")

        return AgentResult(
            final_answer=final_answer,
            plan=plan,
            trace=trace,
        )
