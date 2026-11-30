# validar.py: compares the exact engine with the published answers and writes validacion.md.
# Usage: python validar.py   (requires Python 3.10+ and SymPy)
import time
from pathlib import Path

import sympy as sp

from problemas_referencia import TODOS, pr_6_1, pr_6_2, pr_6_3
from armadura import tc

AQUI = Path(__file__).resolve().parent

# ======================================================================
# 1.- MATCHING CRITERION
# ======================================================================
# The book publishes 3 significant figures: differences explained by that rounding are accepted.
def tres_cifras(v):
    v = float(v)
    return 0.0 if v == 0 else float(f"{v:.3g}")

def coincide(calc, libro):
    if libro == 0:
        return abs(calc) < 1e-12, 0.0
    err = abs(calc - libro) / abs(libro) * 100
    return abs(tres_cifras(calc) - libro) <= 0.0051 * abs(libro) or err < 0.5, err

# The engine writes its step titles in Spanish (they feed the Spanish interface); the report shows them in English.
def en_ingles(t):
    for es, en in [("Cuerpo libre: armadura completa", "Free body: entire truss"), ("Cuerpo libre: nodo", "Free body: joint"),
                   ("momentos respecto a", "moments about"), ("respecto a", "about"), ("perpendicular a", "perpendicular to"),
                   (" y ", " and "), ("comprobación (todas las fuerzas ya conocidas)", "check (all forces already known)")]:
        t = t.replace(es, en)
    return t

# ======================================================================
# 2.- VALIDATION
# ======================================================================
def main():
    L = ["# Validation of the calculation engine", "",
         "Reference: Beer, Johnston, Mazurek and Eisenberg, *Mecánica vectorial para ingenieros: Estática*, 9th ed., "
         "McGraw-Hill, 2010 (Spanish edition of *Vector Mechanics for Engineers: Statics*), chapter 6. "
         "Convention: + tension (T), − compression (C).", "",
         "| Problem | Member | Book | Computed (exact) | Decimal | Rel. error | Match? |",
         "|---|---|---|---|---|---|---|"]
    ok_total = n_total = 0
    tiempos = []

    # 2.1.- MEMBER FORCES
    for f in TODOS:
        t, libro, _ = f()
        t0 = time.time(); sol = t.resolver(); tiempos.append(time.time() - t0)
        for m, vb in libro.items():
            c = sol["F_" + m]
            ok, err = coincide(float(c), vb)
            ok_total += ok; n_total += 1
            exacto = sp.sstr(c).replace("sqrt", "√").replace("*", "")
            L.append(f"| {t.nombre} | {m} | {tc(sp.nsimplify(vb), t.uf)} | {exacto} | {float(c):.4f} | "
                     f"{err:.2f} % | {'Yes' if ok else 'NO'} |")
    L += ["", f"**Result: {ok_total} of {n_total} values match the book.** "
          f"Exact solution time per truss: {min(tiempos):.2f}–{max(tiempos):.2f} s.", ""]

    # 2.2.- METHOD OF SECTIONS VERSUS METHOD OF JOINTS
    L += ["## Method of sections versus method of joints", "",
          "| Problem | Cut | Equation used | Result | Same as by joints? |", "|---|---|---|---|---|"]
    for f, cortes in [(pr_6_2, [("EG EF DF", "ABCDE"), ("GI HI HJ", "IJK")]),
                      (pr_6_3, [("FH GH GI", "HIJKL")])]:
        t, _, _ = f()
        for c, lado in cortes:
            for p in t.seccion(c.split(), lado):
                (k, v), = p.resultados.items()
                igual = "coincide" in p.nota and "NO" not in p.nota
                L.append(f"| {t.nombre} | {c} | {en_ingles(p.titulo.split(': ', 1)[1])} | "
                         f"{k} = {sp.sstr(v)} ({tc(v, t.uf)}) | {'Yes' if igual else 'NO'} |")

    # 2.3.- ZERO-FORCE MEMBERS
    L += ["", "## Zero-force members: inspection versus calculation", "",
          "| Problem | Found by inspection | Zero in the calculation |", "|---|---|---|"]
    for f in TODOS:
        t, _, _ = f()
        insp = t.fuerza_cero_por_inspeccion()
        nulas = [m for m in t.elementos if t.fuerza(m) == 0]
        L.append(f"| {t.nombre} | {', '.join(sorted(insp)) or '—'} | {', '.join(sorted(nulas)) or '—'} |")
    L += ["", "Inspection only anticipates the zero-force members that follow from geometry and the absence of load; "
          "a member can carry zero force because of the particular loading (for example HJ and JK in Sample "
          "Problem 6.2).", ""]

    # 2.4.- NOTE ON THE BOOK
    L += ["## Note on the book", "",
          "In Problem 6.53 the statement asks for the forces in CD, DE and DF, but the answer appendix (p. 620) "
          "prints “F_CE 8.00 kN T”. The engine gives F_CE = 8 kN T (the printed value) and "
          "F_CD = √13 ≈ 3.61 kN T: the appendix reports CE instead of CD.", "",
          "Two more misprints were found while testing the kit with other problems of the chapter (not part of this table): "
          "in Problem 6.20 the appendix gives F_HJ = F_JL = 4.42 kN C, while equilibrium of joint L gives 3√2 ≈ 4.24 kN C; "
          "in Problem 6.52 the appendix labels the member GI as “OI” (13.02 kips T).", ""]

    # 2.5.- PROCEDURE FOR SAMPLE PROBLEM 6.1
    t, _, _ = pr_6_1()
    L += ["## Procedure generated for Sample Problem 6.1", "", "```"]
    for p in t.secuencia_nodos():
        L.append(en_ingles(p.titulo) + (f"  [{en_ingles(p.nota)}]" if p.nota else ""))
        L += [f"    {sp.sstr(e.lhs)} = 0" for e in p.ecuaciones]
        if p.resultados:
            L.append("    → " + "; ".join(f"{k} = {tc(v, t.uf) if k.startswith('F_') else sp.sstr(v) + ' ' + t.uf}"
                                         for k, v in p.resultados.items()))
    L += ["```", ""]

    (AQUI / "validacion.md").write_text("\n".join(L), encoding="utf-8")
    print(f"{ok_total} of {n_total} values match the book. Report: validacion.md")

if __name__ == "__main__":
    main()
