# kit_motor.py: link between the interface (JSON data) and the exact analysis in armadura.py.
import json
import re

import sympy as sp

from armadura import Armadura, exacto, limpio

RAICES = [sp.sqrt(k) for k in (2, 3, 5, 6, 7, 10, 13, 17)]

# ======================================================================
# 1.- CONVERSION OF DATA TO EXACT NUMBERS
# ======================================================================
def _ang(grados):
    g = float(grados)
    if abs(g - round(g)) < 1e-6 and round(g) % 15 == 0:
        a = sp.pi * sp.Integer(round(g)) / 180
        return sp.nsimplify(sp.cos(a)), sp.nsimplify(sp.sin(a))
    import math
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
    return _num(c), _num(s)

# Simple rational or combination with roots: 0.6 -> 3/5; 0.7071... -> √2/2.
def _num(v):
    v = float(v)
    if abs(v) < 1e-12:
        return sp.Integer(0)
    r = sp.nsimplify(round(v, 9), rational=True)
    if r.q <= 1000:
        return r
    e = sp.nsimplify(v, RAICES, tolerance=1e-9)
    return e if len(str(e)) < 24 else sp.nsimplify(round(v, 6), rational=True)

def texto(v):
    v = limpio(v)
    t = sp.sstr(v)
    t = re.sub(r"sqrt\((\d+)\)", r"√\1", t)
    t = re.sub(r"(\d)\*√", r"\1√", t)
    t = t.replace("*", "·").replace("-", "−")
    return t

# ======================================================================
# 2.- NUMERIC RANK OF THE SYSTEM
# ======================================================================
# Decides rigidity without symbolic computation (Gaussian elimination with pivoting).
def _rango(filas, ncol, tol=1e-9):
    M = [list(f) for f in filas]
    r = 0
    for c in range(ncol):
        p = max(range(r, len(M)), key=lambda i: abs(M[i][c]), default=None)
        if p is None or abs(M[p][c]) < tol:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and abs(M[i][c]) > 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M):
            break
    return r

# ======================================================================
# 3.- TRUSS CONSTRUCTION
# ======================================================================
# Roller on a surface rotated by an angle a: reaction along (-sin a, cos a).
def construir(d):
    t = Armadura("kit")
    nom = {n["id"]: n["name"] for n in d["nodes"]}
    for n in d["nodes"]:
        t.nodo(n["name"], _num(n["x"]), _num(n["y"]))
    for b in d["bars"]:
        t.elemento(nom[b["a"]], nom[b["b"]])
    for s in d["sup"]:
        if s["type"] == "pin":
            t.articulacion(nom[s["node"]])
        else:
            c, si = _ang(s.get("ang", 0))
            t.rodillo(nom[s["node"]], (limpio(-si), limpio(c)))
    for l in d["loads"]:
        c, si = _ang(l["ang"])
        m = _num(l["mag"])
        t.carga(nom[l["node"]], limpio(m * c), limpio(m * si))
    return t, nom

# ======================================================================
# 4.- INSTABILITY DIAGNOSIS
# ======================================================================
def diagnostico(t):
    out = []
    R = t.reacciones()
    dirs = [tuple(float(x) for x in d) for _, _, d in R]
    if len(R) >= 2 and all(abs(dirs[0][0] * d[1] - dirs[0][1] * d[0]) < 1e-9 for d in dirs):
        out.append("Todas las reacciones son paralelas: la armadura puede deslizarse en la dirección perpendicular a ellas.")
    elif len(R) == 3:
        P = [tuple(float(v) for v in t.nodos[n]) for _, n, _ in R]
        def corte(p, u, q, v):
            den = u[0] * v[1] - u[1] * v[0]
            if abs(den) < 1e-12:
                return None
            k = ((q[0] - p[0]) * v[1] - (q[1] - p[1]) * v[0]) / den
            return (p[0] + k * u[0], p[1] + k * u[1])
        X = corte(P[0], dirs[0], P[1], dirs[1]) if P[0] != P[1] else P[0]
        if X is not None:
            d3 = dirs[2]
            if abs((X[0] - P[2][0]) * d3[1] - (X[1] - P[2][1]) * d3[0]) < 1e-9:
                out.append("Las tres reacciones pasan por un mismo punto: la armadura puede girar alrededor de él.")
    for n in t.nodos:
        us = [tuple(float(x) for x in t.unitario(m, n)) for m in t.elementos_en(n)]
        us += [tuple(float(x) for x in d) for _, nn, d in R if nn == n]
        if len(us) >= 1 and all(abs(us[0][0] * u[1] - us[0][1] * u[0]) < 1e-9 for u in us):
            out.append(f"En el nodo {n} todas las barras (y reacciones) están en una misma recta: el nodo no puede equilibrar fuerzas perpendiculares a ella.")
    if not out:
        out.append("Alguna parte de la armadura forma un mecanismo (por ejemplo, un cuadrilátero sin diagonal).")
    return out

# ======================================================================
# 5.- SOLUTION FOR THE INTERFACE
# ======================================================================
def resolver_kit(entrada):
    d = json.loads(entrada) if isinstance(entrada, str) else entrada
    t, nom = construir(d)
    n, m, r = len(t.nodos), len(t.elementos), len(t.reacciones())
    A, b, incog = t._sistema()
    filas = [[float(v) for v in A.row(i)] for i in range(A.rows)]
    rango = _rango(filas, A.cols)
    res = {"n": n, "m": m, "r": r, "rango": rango}
    if m + r != 2 * n or rango < 2 * n:
        res["ok"] = False
        if m + r < 2 * n or rango < min(2 * n, m + r):
            res["estado"] = "inestable"
            res["motivos"] = diagnostico(t)
        else:
            res["estado"] = "hiperestática"
            res["motivos"] = [f"m + r = {m + r} > 2n = {2 * n}: hay más incógnitas que ecuaciones."]
        return json.dumps(res, ensure_ascii=False)
    x = A.LUsolve(b)
    sol = {str(s): limpio(v) for s, v in zip(incog, x)}
    t._sol = sol
    res["ok"] = True
    res["estado"] = "isostática y estable"
    res["reacciones"] = [{"nombre": str(s), "nodo": nn, "texto": texto(sol[str(s)]), "valor": float(sol[str(s)])}
                         for s, nn, _ in t.reacciones()]
    res["barras"] = {}
    for bb in d["bars"]:
        v = t.fuerza(f"{nom[bb['a']]}-{nom[bb['b']]}" if max(len(nom[bb['a']]), len(nom[bb['b']])) > 1 else nom[bb["a"]] + nom[bb["b"]])
        res["barras"][str(bb["id"])] = {"texto": texto(v), "valor": float(v)}
    return json.dumps(res, ensure_ascii=False)
