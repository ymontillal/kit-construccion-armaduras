# compara.py: solves the reference problems and stores each unknown as exact text.
# Usage: python compara.py   (writes resultados_nativos.json; in the browser it is run by navegador.html)
import json
import sys
from pathlib import Path

from problemas_referencia import TODOS

RES = json.dumps({f.__name__: {k: str(v) for k, v in sorted(f()[0].resolver().items())} for f in TODOS}, sort_keys=True)

if __name__ == "__main__" and "pyodide" not in sys.modules:
    (Path(__file__).resolve().parent / "resultados_nativos.json").write_text(RES, encoding="utf-8")
    print(sum(len(v) for v in json.loads(RES).values()), "values saved to resultados_nativos.json")
