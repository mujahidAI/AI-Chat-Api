from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROMPT_DIR = BASE_DIR / "prompts"


def load_prompt(filename: str) -> str:
    path = PROMPT_DIR / filename
    with open(path) as f:
        return f.read()
