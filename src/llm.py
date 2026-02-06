from __future__ import annotations

import logging
import os
from typing import Any, Dict, List, Optional

import httpx

logger = logging.getLogger("llm")


class LLMClient:
    """
    LLM client avec deux modes :
    - mock : réponses déterministes déclenchant des TOOL_CALL
    - real : appel API OpenAI-compatible
    """

    def __init__(
            self,
            api_key: Optional[str] = None,
            model: Optional[str] = None,
            base_url: Optional[str] = None,
            timeout_seconds: Optional[float] = None,
            mode: Optional[str] = None,
    ) -> None:
        self.mode = (mode or os.getenv("LLM_MODE", "mock")).lower()
        self.model = model or os.getenv("MODEL", "gpt-4.1-mini")
        self.base_url = base_url or os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

        if self.mode == "mock":
            logger.info("LLM initialized in MOCK mode")
            self.api_key = "mock"
            self.timeout_seconds = 0.0
            return

        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OPENAI_API_KEY manquant")

        timeout_env = os.getenv("REQUEST_TIMEOUT_SECONDS", "30")
        self.timeout_seconds = timeout_seconds if timeout_seconds is not None else float(timeout_env)

        logger.info("LLM initialized", extra={"mode": self.mode, "model": self.model})

    async def chat(self, messages: List[Dict[str, Any]]) -> str:
        if self.mode == "mock":
            return self._mock_response(messages)

        url = f"{self.base_url.rstrip('/')}/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}"}
        payload = {"model": self.model, "messages": messages}

        async with httpx.AsyncClient(timeout=self.timeout_seconds) as client:
            res = await client.post(url, headers=headers, json=payload)
            if res.status_code >= 400:
                raise RuntimeError(f"LLM API error {res.status_code}")
            data = res.json()

        return data["choices"][0]["message"]["content"]

    # -------- MOCK INTELLIGENT --------

    def _mock_response(self, messages: List[Dict[str, Any]]) -> str:
        """
        Mock déterministe qui déclenche des TOOL_CALL
        selon le contenu du prompt.
        """
        last_user = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "")

        # Si on demande un calcul
        if "calcule" in last_user.lower() or "calcul" in last_user.lower():
            return """TOOL_CALL
tool: calculator
args:
  expression: "12 * (5 + 3)"
"""

        # Si on a déjà une observation, produire une réponse finale
        if "Observation:" in last_user or "Trace" in last_user:
            return (
                "Résultat final obtenu à partir des observations.\n"
                "Conclusion: le calcul est correct et vérifié."
            )

        # Par défaut : plan simple
        return (
            "1) Identifier le besoin\n"
            "2) Utiliser l'outil approprié\n"
            "3) Vérifier le résultat\n"
            "4) Fournir la réponse finale\n"
        )
