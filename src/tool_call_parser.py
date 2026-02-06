from __future__ import annotations

import re
from typing import Any, Dict, Optional

from src.types import ToolCall


_TOOL_CALL_HEADER = "TOOL_CALL"


def parse_tool_call(text: str) -> Optional[ToolCall]:
    """
    Parse un message LLM. Si c'est un TOOL_CALL valide, retourne ToolCall(tool, args).
    Sinon retourne None.

    Format attendu (exact):
    TOOL_CALL
    tool: calculator
    args:
      expression: "2+2"
    """
    if not text:
        return None

    stripped = text.strip()

    # Doit commencer par TOOL_CALL sur la première ligne
    lines = stripped.splitlines()
    if not lines or lines[0].strip() != _TOOL_CALL_HEADER:
        return None

    # Recherche "tool:" et "args:"
    tool_name = None
    args: Dict[str, Any] = {}

    # tool: <name>
    for i, line in enumerate(lines[1:], start=1):
        s = line.strip()
        if s.startswith("tool:"):
            tool_name = s.split("tool:", 1)[1].strip()
            continue
        if s == "args:":
            # Parse args en mode YAML-like minimal: "key: value" indenté
            for arg_line in lines[i + 1 :]:
                if not arg_line.strip():
                    continue
                # si la ligne n'est pas indentée, on stoppe (fin du bloc args)
                if not arg_line.startswith(" ") and not arg_line.startswith("\t"):
                    break

                kv = arg_line.strip()
                if ":" not in kv:
                    continue

                k, v = kv.split(":", 1)
                key = k.strip()
                val_raw = v.strip()

                # Nettoyage simple des guillemets
                if (val_raw.startswith('"') and val_raw.endswith('"')) or (
                        val_raw.startswith("'") and val_raw.endswith("'")
                ):
                    val_raw = val_raw[1:-1]

                args[key] = val_raw
            break

    if not tool_name:
        return None

    return ToolCall(tool=tool_name, args=args)
