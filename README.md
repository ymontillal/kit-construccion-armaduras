# Kit de Construcción de Armaduras

*[English below](#truss-construction-kit)*

Recurso web interactivo para aprender estática de armaduras planas. El estudiante **construye** la armadura con barras, apoyos y cargas, comprueba si es isostática y estable (m + r = 2n), y luego la **analiza**: reacciones, método de los nodos, método de secciones y carga móvil con líneas de influencia.

**Usarlo:** abre la página en el navegador, sin instalar nada: `https://ymontillal.github.io/kit-construccion-armaduras/`

## Qué permite hacer

- **Construir:** arrastrar barras, apoyos (articulado y de rodillo) y cargas; unir nodos; editar longitudes, ángulos y coordenadas; partir de plantillas (Pratt, Howe, Fink, Warren, K, voladizo).
- **Contar:** nodos, barras y reacciones en vivo, con avisos sobre lo que falta o sobra.
- **Analizar · paso 1:** reacciones a partir del cuerpo libre de la armadura completa, con las ecuaciones planteadas.
- **Analizar · paso 2:**
  - *Método de los nodos:* todas las fuerzas, cuerpo libre de cada nodo con sus ecuaciones y polígono de fuerzas.
  - *Método de secciones:* el estudiante traza el corte, elige la parte y el punto de momentos; el kit verifica su elección.
  - *Supuesto | Resuelto:* compara lo planteado (todas las barras en tensión) con lo obtenido.
- **Carga móvil:** un vehículo recorre el tablero; fuerzas en vivo y línea de influencia de cada barra.
- **Idiomas:** español e inglés.
- **Copiar resultados:** tabla lista para pegar en Excel o Word.

Los resultados son **exactos**: el cálculo usa Python y SymPy, que se ejecutan en el propio navegador mediante Pyodide (fracciones y raíces, por ejemplo √481/16, en lugar de decimales redondeados).

## Validación

La carpeta [`validacion/`](validacion/) contiene las comprobaciones, que cualquiera puede repetir:

| Comprobación | Resultado |
|---|---|
| Motor frente a las respuestas publicadas de 9 problemas del cap. 6 de Beer y Johnston | 44 de 44 valores coinciden |
| Cálculo en el navegador (Pyodide) frente a Python nativo, expresión por expresión | 180 de 180 idénticos |

Detalles e instrucciones en [`validacion/README.md`](validacion/README.md).

## Contenido del repositorio

| Ruta | Contenido |
|---|---|
| `index.html` | La aplicación (HTML, SVG y JavaScript, sin dependencias externas) |
| `ingles.js` | Traducción al inglés de los textos de la interfaz |
| `motor-worker.js` | Motor de cálculo exacto; se genera con `motor/construir_worker.py` |
| `fuentes/` | Tipografía Atkinson Hyperlegible, diseñada para facilitar la lectura |
| `py/` | Pyodide 0.27.7 con SymPy 1.13.3 y mpmath 1.3.0, alojados aquí para funcionar sin servicios externos |
| `motor/` | Código fuente del motor (`armadura.py`, `kit_motor.py`) |
| `validacion/` | Comprobaciones del cálculo |

## Usarlo sin conexión

La página debe servirse desde un servidor web (el navegador no permite el cálculo si se abre `index.html` con doble clic):

```
python -m http.server 8000
```

y abrir `http://localhost:8000` en el navegador.

## Cómo citar

Montilla-López, Y. J., Rodriguez, R. O. y Linares Rodríguez, B. B. (2026). *Kit de Construcción de Armaduras* (versión 1.0.2) [Software]. Zenodo. https://doi.org/10.5281/zenodo.24670310

El archivo [`CITATION.cff`](CITATION.cff) contiene estos datos en formato estándar.

## Autores

- **Yomber José Montilla-López** ([ORCID 0000-0002-8592-248X](https://orcid.org/0000-0002-8592-248X)): Universidad Técnica Estatal de Quevedo, Facultad de Ciencias de la Ingeniería, Quevedo, Ecuador. Contacto: ymontillal@uteq.edu.ec
- **Rafael Omar Rodriguez** ([ORCID 0009-0004-5856-1860](https://orcid.org/0009-0004-5856-1860)): Decanato de Ciencias y Tecnología, Universidad Centroccidental Lisandro Alvarado, Barquisimeto, Venezuela.
- **Brexys Baumaris Linares Rodríguez** ([ORCID 0009-0003-0423-4971](https://orcid.org/0009-0003-0423-4971)): Universidad Técnica de Manabí, Facultad de Posgrado, Portoviejo, Ecuador.

## Licencia

- Código: [MIT](LICENSE).
- Textos, documentación y figuras: [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- Componentes de terceros (Pyodide, SymPy, mpmath y la tipografía Atkinson Hyperlegible): sus propias licencias, en [`TERCEROS.md`](TERCEROS.md).

---

# Truss Construction Kit

An interactive web resource for learning the statics of plane trusses. Students **build** a truss from members, supports and loads, check whether it is statically determinate and rigid (m + r = 2n), and then **analyze** it: support reactions, method of joints, method of sections, and moving load with influence lines.

**Use it:** open the page in a browser, nothing to install: `https://ymontillal.github.io/kit-construccion-armaduras/`

## Features

- **Build:** drag members, supports (pin and roller) and loads; join joints; edit lengths, angles and coordinates; start from templates (Pratt, Howe, Fink, Warren, K, cantilever).
- **Count:** joints, members and reactions, live, with hints on what is missing or extra.
- **Analyze · step 1:** reactions from the free-body diagram of the entire truss, with the equations written out.
- **Analyze · step 2:**
  - *Method of joints:* all member forces, free-body diagram of each joint with its equations and force polygon.
  - *Method of sections:* students draw the cut and choose the part and the moment point; the kit checks their choice.
  - *Assumed | Solved:* compares the set-up (all members in tension) with the results.
- **Moving load:** a vehicle crosses the deck; live forces and the influence line of each member.
- **Languages:** Spanish and English.
- **Copy results:** a table ready to paste into Excel or Word.

Results are **exact**: calculations use Python and SymPy running inside the browser through Pyodide (fractions and roots such as √481/16 instead of rounded decimals).

## Validation

The [`validacion/`](validacion/) folder holds reproducible checks: the engine matches 44 of 44 published answers from 9 problems in chapter 6 of Beer and Johnston, and the in-browser calculation is identical to native Python in 180 of 180 exact expressions.

## Running offline

Serve the folder with a web server (browsers block the calculation when `index.html` is opened directly): `python -m http.server 8000`, then open `http://localhost:8000`.

## How to cite

Montilla-López, Y. J., Rodriguez, R. O., & Linares Rodríguez, B. B. (2026). *Truss Construction Kit* (Version 1.0.2) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24670310

## License

Code under [MIT](LICENSE); texts, documentation and figures under [CC BY 4.0](LICENSE-CC-BY-4.0.md); third-party components (Pyodide, SymPy, mpmath, Atkinson Hyperlegible font) under their own licenses ([`TERCEROS.md`](TERCEROS.md)).
