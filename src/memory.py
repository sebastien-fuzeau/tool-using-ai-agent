from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class AgentMemory:
    """
    Mémoire simple : liste d'observations (résultats d'outils / retours d'exécution).
    Utilisée pour alimenter le prompt de l'étape suivante.
    """
    observations: List[str] = field(default_factory=list)

    def add(self, obs: str) -> None:
        self.observations.append(obs)

    def last(self, n: int = 5) -> List[str]:
        """
        Retourne les n dernières observations pour limiter la taille du prompt.
        """
        return self.observations[-n:]
