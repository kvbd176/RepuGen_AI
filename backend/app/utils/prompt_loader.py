from pathlib import Path


PROMPT_DIR = Path(__file__).resolve().parent.parent / "prompts"


def load_prompt(name: str):

    file_path = PROMPT_DIR / f"{name}.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        return file.read().strip()