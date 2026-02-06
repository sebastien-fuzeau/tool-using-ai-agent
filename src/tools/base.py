from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class Tool(ABC):
    """
    Interface de base pour tous les outils.
    """

    name: str
    description: str

    @abstractmethod
    def run(self, args: Dict[str, Any]) -> str:
        """
        Exécute l'outil avec des arguments structurés.
        Retourne toujours une chaîne (observation).
        """
        raise NotImplementedError
