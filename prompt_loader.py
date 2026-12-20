from pathlib import Path

PROMPTS_PATH = Path(__file__).resolve().parent / "prompts"


def load_prompt(name):
    path = PROMPTS_PATH / f"{name}.txt"
    return path.read_text(encoding="utf-8").strip()