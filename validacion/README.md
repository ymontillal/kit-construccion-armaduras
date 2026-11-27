# Validation

Checks of the kit's calculations. They can be repeated with Python 3.10 or later and SymPy (`pip install sympy`).

## 1. Engine versus published answers

```
python validar.py
```

Solves 9 problems from chapter 6 of Beer, Johnston, Mazurek and Eisenberg, *Mecánica vectorial para ingenieros:
Estática*, 9th ed. (McGraw-Hill, 2010), the Spanish edition of *Vector Mechanics for Engineers: Statics*, and
compares 44 member forces with the published answers (3 significant figures). The report is written to
[`validacion.md`](validacion.md), which also includes:

- the method of sections versus the method of joints in Sample Problems 6.2 and 6.3;
- zero-force members found by inspection versus those that are zero in the calculation;
- an erratum in the answer appendix (Problem 6.53);
- the step-by-step procedure the engine generates for Sample Problem 6.1.

**Result: 44 of 44 values match.**

## 2. Browser versus native Python

```
python compara.py                  # writes resultados_nativos.json
cd ..
python -m http.server 8000         # serves the repository
```

then open `http://localhost:8000/validacion/navegador.html`. The page solves the same 9 problems inside the
browser (Pyodide) and compares every unknown, as an exact expression, with those obtained on the computer.

**Result: 180 of 180 expressions identical.**

## 3. Moving load

Moving-load forces are computed in the page with floating-point numbers, by superposition of the solutions for a
unit load at each deck joint. During development they were compared with the exact engine on the 8 templates,
using the bottom deck and, where present, the top deck: **1 612 of 1 612 values match**.
