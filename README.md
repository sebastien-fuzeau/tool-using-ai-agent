# tool-using-ai-agent

Agent IA avec boucle tool-using : le LLM décide d'appeler des outils réels, le code exécute, et l'agent observe.

## Setup (Windows Git Bash)
```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -U pip
pip install -e ".[dev]"
cp .env.example .env
