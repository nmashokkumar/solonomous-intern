from pathlib import Path

instructions = Path(r"prompts/extraction_v1.md").read_text(encoding="utf-8")

print(instructions)