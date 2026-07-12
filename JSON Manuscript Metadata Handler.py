import json
from pathlib import Path

def save_manuscript_metadata(ms_id: int, data: dict) -> None:
    folder = Path(f"manuscripts/{ms_id}")
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "metadata.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def load_manuscript_metadata(ms_id: int) -> dict:
    filepath = Path(f"manuscripts/{ms_id}/metadata.json")
    if not filepath.exists():
        raise FileNotFoundError(f"Metadata not found for manuscript {ms_id}")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

if __name__ == "__main__":
    sample = {"title": "Test Paper"}
    save_manuscript_metadata(99, sample)
    print(load_manuscript_metadata(99))
