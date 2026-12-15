# excel-to-json

CLI para convertir la primera hoja de un archivo Excel (`.xlsx` o `.xls`) en
un archivo JSON. Cada fila se convierte en un objeto con los nombres de las
columnas como claves; las filas completamente vacías se omiten.

## Instalar y usar como paquete de Python

Requiere Python 3.10 o superior. Se recomienda instalarlo dentro de un entorno
virtual:

```bash
python -m pip install git+https://github.com/ismaeldevmw/excel-to-json.git
```

Convertir un archivo desde la terminal. Si no se indica una salida, se crea un
JSON junto al Excel con el mismo nombre:

```bash
excel-to-json archivo.xlsx
excel-to-json archivo.xlsx --output resultado.json
```

También se puede usar desde otro programa Python:

```python
from excel_to_json import convert_excel

records = convert_excel("archivo.xlsx")
```

Para instalar la versión local del repositorio en modo editable:

```bash
python -m pip install -e .
```
