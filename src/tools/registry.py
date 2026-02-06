from __future__ import annotations

from typing import Dict, Optional

from src.tools.base import Tool
from src.tools.calculator import CalculatorTool
from src.tools.file_reader import FileReaderTool
from src.tools.file_writer import FileWriterTool


class ToolRegistry:
    """
    Registre central des outils disponibles pour l'agent.
    """

    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {
            CalculatorTool.name: CalculatorTool(),
            FileReaderTool.name: FileReaderTool(),
            FileWriterTool.name: FileWriterTool(),
        }

    def get(self, name: str) -> Optional[Tool]:
        """
        Retourne un outil par son nom.
        """
        return self._tools.get(name)

    def describe(self) -> str:
        """
        Description textuelle des outils (injectée dans le prompt).
        """
        return "\n".join(
            f"- {tool.name}: {tool.description}"
            for tool in self._tools.values()
        )
