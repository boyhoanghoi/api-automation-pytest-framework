import json
from pathlib import Path
from typing import Any, Dict

from config.settings import TEST_DATA_DIR, SCHEMAS_DIR


def load_json_file(file_path: Path) -> Dict[str, Any]:
    if not file_path.exists():
        raise FileNotFoundError(f"JSON file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_test_data(file_name: str) -> Dict[str, Any]:
    return load_json_file(Path(TEST_DATA_DIR) / file_name)


def load_schema(file_name: str) -> Dict[str, Any]:
    return load_json_file(Path(SCHEMAS_DIR) / file_name)