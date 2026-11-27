# Componentes de terceros / Third-party components

Las carpetas `py/` y `fuentes/` contienen, sin modificaciones, los siguientes componentes. Los paquetes de SymPy, mpmath y la
biblioteca estándar de Python se guardan codificados en base64 (`.b64.txt`) para que el servidor los entregue
como texto; el contenido es el de los archivos originales.

| Componente | Versión | Licencia | Sitio |
|---|---|---|---|
| Pyodide | 0.27.7 | Mozilla Public License 2.0 | https://pyodide.org |
| CPython (biblioteca estándar, dentro de Pyodide) | 3.12.7 | Python Software Foundation License | https://www.python.org |
| SymPy | 1.13.3 | BSD de 3 cláusulas | https://www.sympy.org |
| mpmath | 1.3.0 | BSD de 3 cláusulas | https://mpmath.org |
| Atkinson Hyperlegible (tipografía, en `fuentes/`) | 2020 | SIL Open Font License 1.1 (`fuentes/OFL.txt`) | https://www.brailleinstitute.org/freefont |

Los textos completos de esas licencias están en los sitios indicados y en el código fuente de cada proyecto.
