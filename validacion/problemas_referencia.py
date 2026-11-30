# problemas_referencia.py: problems from chapter 6 of Beer, Johnston, Mazurek and Eisenberg,
# Mecánica vectorial para ingenieros: Estática, 9th ed. (McGraw-Hill, 2010), the Spanish edition of
# Vector Mechanics for Engineers: Statics, with their published answers. Page numbers refer to that edition.
# Convention: + tension (T), − compression (C).
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "motor"))
from armadura import Armadura

# ======================================================================
# 1.- SAMPLE AND PROPOSED PROBLEMS
# ======================================================================

def pr_6_1():
    t = Armadura("Sample Problem 6.1", "lb", "ft")
    for n, x, y in [("A", 0, 8), ("B", 12, 8), ("C", 24, 8), ("D", 6, 0), ("E", 18, 0)]:
        t.nodo(n, x, y)
    t.elementos_desde("AB BC AD BD BE DE CE")
    t.articulacion("C"); t.rodillo("E")
    t.carga("A", 0, -2000); t.carga("B", 0, -1000)
    libro = {"AB": 1500, "AD": -2500, "BD": 2500, "DE": -3000,
             "BE": -3750, "BC": 5250, "CE": -8750}
    return t, libro, "p. 295-296 (full solution)"

def pr_6_2():
    t = Armadura("Sample Problem 6.2", "kips", "ft")
    for i, n in enumerate("ACEGIK"):
        t.nodo(n, 8 * i, 10)
    for i, n in enumerate("BDFHJ"):
        t.nodo(n, 8 * i, 0)
    t.elementos_desde("AC CE EG GI IK BD DF FH HJ AB CD EF GH IJ BC DE FG HI JK")
    t.articulacion("B"); t.rodillo("J")
    t.carga("C", 0, -28); t.carga("G", 0, -28); t.carga("K", 16, 0)
    libro = {"EF": -5, "GI": -10.4}
    return t, libro, "p. 307 (method of sections)"

def pr_6_3():
    t = Armadura("Sample Problem 6.3", "kN", "m")
    for i, n in enumerate("ACEGIKL"):
        t.nodo(n, 5 * i, 0)
    h = 8
    for x, n in [(5, "B"), (10, "D"), (15, "F"), (20, "H"), (25, "J")]:
        t.nodo(n, x, h * (x if x <= 15 else 30 - x) / 15)
    t.elementos_desde("AB BD DF FH HJ JL AC CE EG GI IK KL BC DE FG HI JK BE DG GH IJ")
    t.articulacion("A"); t.rodillo("L")
    for n in "BDFHJ":
        t.carga(n, 0, -1)
    for n in "CEG":
        t.carga(n, 0, -5)
    libro = {"GI": 13.13, "FH": -13.81, "GH": -1.371}
    return t, libro, "p. 308 (method of sections)"

def p_6_9():
    t = Armadura("Problem 6.9 (Pratt roof truss)", "kN", "m")
    t.nodo("A", 0, 0).nodo("C", 3.8, 0).nodo("E", 7, 0).nodo("G", 10.2, 0).nodo("H", 14, 0)
    t.nodo("D", 7, 2.4)
    t.nodo("B", 3.8, "2.4*3.8/7").nodo("F", 10.2, "2.4*3.8/7")
    t.elementos_desde("AB BD DF FH AC CE EG GH BC DE FG CD DG")
    t.articulacion("A"); t.rodillo("H")
    for n, P in [("A", 5.7), ("B", 10.5), ("D", 9.6), ("F", 10.5), ("H", 5.7)]:
        t.carga(n, 0, -P)
    libro = {"AB": -47.2, "AC": 44.6, "BC": -10.5, "BD": -47.2,
             "CD": 17.5, "CE": 30.6, "DE": 0}
    return t, libro, "appendix p. 619"

def p_6_11():
    t = Armadura("Problem 6.11 (Howe roof truss)", "lb", "ft")
    for n, x, y in [("A", 0, 0), ("C", 8, 0), ("E", 16, 0), ("G", 24, 0), ("H", 32, 0),
                    ("B", 8, 6), ("D", 16, 12), ("F", 24, 6)]:
        t.nodo(n, x, y)
    t.elementos_desde("AB BD DF FH AC CE EG GH BC DE FG BE EF")
    t.rodillo("A"); t.articulacion("H")
    for n, P in [("A", 300), ("B", 600), ("D", 600), ("F", 600), ("H", 300)]:
        t.carga(n, 0, -P)
    libro = {"AB": -1500, "FH": -1500, "AC": 1200, "CE": 1200, "EG": 1200, "GH": 1200,
             "BC": 0, "FG": 0, "BD": -1000, "DF": -1000, "BE": -500, "EF": -500, "DE": 600}
    return t, libro, "appendix p. 619"

def _warren():
    t = Armadura("Warren bridge truss (P6.43-6.44)", "lb", "ft")
    for i, n in enumerate("ACEGIK"):
        t.nodo(n, 12.5 * i, 0)
    for i, n in enumerate("BDFHJ"):
        t.nodo(n, 6.25 + 12.5 * i, 15)
    t.elementos_desde("AC CE EG GI IK BD DF FH HJ AB BC CD DE EF FG GH HI IJ JK")
    t.rodillo("A"); t.articulacion("K")   # as in the book's figure: roller at A, pin at K
    t.carga("C", 0, -6000); t.carga("E", 0, -6000)
    return t

def p_6_43():
    t = _warren(); t.nombre = "Problem 6.43 (Warren bridge truss)"
    return t, {"CE": 8000, "DE": 2600, "DF": -9000}, "appendix p. 620"

def p_6_44():
    t = _warren(); t.nombre = "Problem 6.44 (Warren bridge truss)"
    return t, {"EG": 7500, "FG": -3900, "FH": -6000}, "appendix p. 620"

def _pratt_653():
    t = Armadura("Pratt roof truss (P6.53-6.54)", "kN", "m")
    for i, n in enumerate("ACEGIKL"):
        t.nodo(n, 3 * i, 0)
    for x, n in [(3, "B"), (6, "D"), (9, "F"), (12, "H"), (15, "J")]:
        t.nodo(n, x, 6.75 * (x if x <= 9 else 18 - x) / 9)
    t.elementos_desde("AB BD DF FH HJ JL AC CE EG GI IK KL BC DE FG HI JK CD EF FI HK")
    t.articulacion("A"); t.rodillo("L")
    for n, P in [("A", 1.5), ("B", 3), ("D", 3), ("F", 3), ("H", 3), ("J", 3), ("L", 1.5)]:
        t.carga(n, 0, -P)
    return t

def p_6_53():
    t = _pratt_653(); t.nombre = "Problem 6.53 (Pratt roof truss)"
    # ERRATUM found: the statement asks for CD, DE and DF, but the appendix prints
    # "FCE 8.00 kN T". The exact calculation gives F_CE = 8 kN T (matching the
    # appendix) and F_CD = sqrt(13) = 3.61 kN T (not published).
    return t, {"CE": 8.00, "DE": -4.50, "DF": -10.00}, "appendix p. 620 (erratum CD/CE)"

def p_6_54():
    t = _pratt_653(); t.nombre = "Problem 6.54 (Pratt roof truss)"
    return t, {"FH": -10.00, "FI": 4.92, "GI": 6.00}, "appendix p. 620"

# ======================================================================
# 2.- PROBLEM LIST
# ======================================================================
TODOS = [pr_6_1, pr_6_2, pr_6_3, p_6_9, p_6_11, p_6_43, p_6_44, p_6_53, p_6_54]
