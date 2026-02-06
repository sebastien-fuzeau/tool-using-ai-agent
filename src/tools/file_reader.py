from __future__ import annotations

from typing import Any, Dict

from src.tools.base import Tool


class FileReaderTool(Tool):
    name = "file_reader"
    description = "Lit le contenu d'un fichier texte."

    def run(self, args: Dict[str, Any]) -> str:
        path = args.get("path")

        if not path:
            return "Erreur: argument 'path' manquant."

        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            return content
        except FileNotFoundError:
            return f"Erreur: fichier introuvable ({path})"
        except Exception as exc:
            return f"Erreur de lecture: {exc}"
