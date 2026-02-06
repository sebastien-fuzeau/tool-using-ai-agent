from __future__ import annotations

from typing import Any, Dict

from src.tools.base import Tool


class FileWriterTool(Tool):
    name = "file_writer"
    description = "Écrit un contenu texte dans un fichier."

    def run(self, args: Dict[str, Any]) -> str:
        path = args.get("path")
        content = args.get("content")

        if not path or content is None:
            return "Erreur: arguments 'path' ou 'content' manquants."

        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            return f"Fichier écrit avec succès: {path}"
        except Exception as exc:
            return f"Erreur d'écriture: {exc}"
