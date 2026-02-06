from __future__ import annotations

from typing import Any, Dict

from src.tools.base import Tool


class CalculatorTool(Tool):
    name = "calculator"
    description = "Effectue des calculs mathématiques sûrs."

    def run(self, args: Dict[str, Any]) -> str:
        expression = args.get("expression")

        if not expression:
            return "Erreur: argument 'expression' manquant."

        try:
            # Environnement d'évaluation ultra-restreint
            result = eval(expression, {"__builtins__": {}})
            return f"Résultat: {result}"
        except Exception as exc:
            return f"Erreur de calcul: {exc}"
