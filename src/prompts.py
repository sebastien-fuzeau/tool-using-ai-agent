from __future__ import annotations


BASE_SYSTEM_PROMPT = """Tu es un agent IA avec accès à des outils.

Outils disponibles:
{tools}

RÈGLES STRICTES:
- Si tu dois utiliser un outil, tu réponds UNIQUEMENT au format suivant (exactement):
TOOL_CALL
tool: <nom_outil>
args:
  <clé>: <valeur>

- Sinon, réponds normalement (texte), sans préfixe TOOL_CALL.
- Ne fabrique jamais un résultat d’outil. Les résultats proviennent uniquement des observations.
- Si tu ne sais pas, dis-le clairement.

Conseils:
- Utilise les outils quand le résultat doit être exact (calcul, lecture/écriture).
"""


def make_planning_prompt(goal: str) -> str:
    return (
        "Objectif:\n"
        f"{goal}\n\n"
        "1) Donne un plan de 3 à 6 étapes maximum, numérotées.\n"
        "2) À la fin, dis si tu penses devoir utiliser un outil (oui/non) et lequel.\n"
    )


def make_step_prompt(goal: str, plan: str, step_index: int, observations: list[str]) -> str:
    obs_block = "\n".join(f"- {o}" for o in observations) if observations else "(aucune)"
    return (
        f"Objectif:\n{goal}\n\n"
        f"Plan:\n{plan}\n\n"
        f"Étape en cours: {step_index}\n\n"
        f"Observations disponibles:\n{obs_block}\n\n"
        "Exécute cette étape.\n"
        "Si un outil est nécessaire, utilise le format TOOL_CALL strict.\n"
    )


def make_final_prompt(goal: str, plan: str, trace: list[str]) -> str:
    trace_block = "\n".join(f"- {t}" for t in trace) if trace else "(aucune)"
    return (
        f"Objectif:\n{goal}\n\n"
        f"Plan:\n{plan}\n\n"
        f"Trace / Observations:\n{trace_block}\n\n"
        "Donne la réponse finale claire et structurée.\n"
        "Si des limites existent, mentionne-les.\n"
    )
