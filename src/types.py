from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Literal, Optional

Role = Literal["system", "user", "assistant"]
Message = Dict[str, Any]


@dataclass
class ToolCall:
    tool: str
    args: Dict[str, Any]


@dataclass
class AgentTraceStep:
    step_index: int
    llm_output: str
    tool_call: Optional[ToolCall]
    observation: Optional[str]


@dataclass
class AgentResult:
    final_answer: str
    plan: str
    trace: List[AgentTraceStep]
