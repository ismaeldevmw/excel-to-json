import json
from pathlib import Path
from typing import Any

import pandas as pd


SUPPORTED_EXTENSIONS = {".xls", ".xlsx"}


def convert_excel(input_file: str | Path) -> list[dict[str, Any]]:
    """Convert the first sheet of an Excel file to a list of records."""
    file_path = Path(input_file)
    if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError("El archivo debe ser un Excel (.xlsx o .xls)")
    if not file_path.is_file():
        raise FileNotFoundError(f"El archivo {file_path} no existe.")

    dataframe = pd.read_excel(file_path, sheet_name=0)
    dataframe.dropna(how="all", inplace=True)
    return json.loads(
        dataframe.to_json(orient="records", indent=4, force_ascii=False)
    )
