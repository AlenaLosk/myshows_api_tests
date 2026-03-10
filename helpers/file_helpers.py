from pathlib import Path
import yaml


def load_yaml(filename: str) -> dict:
    path = Path(__file__).parent.parent / "schemas" / filename
    with path.open(mode="r", encoding="utf-8") as file:
        return yaml.safe_load(file)


def load_sql(filename: str):
    current_dir = Path(__file__).parent
    file_path = current_dir.parent / "data" / "SQL" / filename
    return file_path.read_text(encoding="utf-8")