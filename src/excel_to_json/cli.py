import argparse
import json
from pathlib import Path

from .converter import convert_excel


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Convierte la primera hoja de un archivo Excel a JSON."
    )
    parser.add_argument("input", type=Path, help="Archivo Excel (.xlsx o .xls)")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help="Archivo JSON de salida (por defecto, mismo nombre que el Excel)",
    )
    args = parser.parse_args()
    output_file = args.output or args.input.with_suffix(".json")

    try:
        records = convert_excel(args.input)
        output_file.write_text(
            json.dumps(records, indent=4, ensure_ascii=False),
            encoding="utf-8",
        )
    except (FileNotFoundError, ImportError, OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Datos convertidos y guardados en: {output_file}")


if __name__ == "__main__":
    main()
