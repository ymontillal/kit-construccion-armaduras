# armadura.py: exact analysis of statically determinate plane trusses (SymPy).
# Convention: member forces positive in tension.
from __future__ import annotations

from dataclasses import dataclass, field
from itertools import combinations

import sympy as sp

# ======================================================================
# 1.- NUMERIC UTILITIES AND NAMES
# ======================================================================
# Input data are converted to exact numbers: 3.8 is treated as 19/5.
def exacto(v):
    if isinstance(v, sp.Basic):
        return v
    if isinstance(v, str):
        return sp.nsimplify(sp.sympify(v), rational=True)
    return sp.nsimplify(v, rational=True)

def limpio(v):
    return sp.radsimp(sp.simplify(v))

def mid(a, b):
    a, b = sorted((a, b))
    return a + b if len(a) == 1 and len(b) == 1 else f"{a}-{b}"

def partes(m):
    if isinstance(m, (tuple, list)):
        return tuple(m)
    return tuple(m.split("-")) if "-" in m else (m[0], m[1])

# ======================================================================
# 2.- PROCEDURE STEP AND TRUSS
# ======================================================================
@dataclass
class Paso:
    titulo: str
    ecuaciones: list = field(default_factory=list)
    resultados: dict = field(default_factory=dict)
    nodo: str | None = None
    nota: str = ""

class Armadura:

    def __init__(self, nombre="Armadura", unidad_f="kN", unidad_l="m"):
        self.nombre = nombre
        self.uf, self.ul = unidad_f, unidad_l
        self.nodos: dict[str, tuple] = {}
        self.elementos: list[str] = []
        self.apoyos: dict[str, tuple] = {}
        self.cargas: dict[str, tuple] = {}
        self._sol = None

    # 2.1.- JOINTS, MEMBERS, SUPPORTS AND LOADS
    def nodo(self, n, x, y):
        self.nodos[n] = (exacto(x), exacto(y))
        return self

    def elemento(self, a, b):
        if a == b:
            raise ValueError("Un elemento une dos nodos distintos")
        m = mid(a, b)
        if m not in self.elementos:
            self.elementos.append(m)
        return self

    def elementos_desde(self, texto):
        for m in texto.replace(",", " ").split():
            self.elemento(*partes(m))
        return self

    def articulacion(self, n):
        self.apoyos[n] = ("articulacion",)
        return self

    def rodillo(self, n, direccion=(0, 1)):
        self.apoyos[n] = ("rodillo", tuple(exacto(d) for d in direccion))
        return self

    def carga(self, n, fx=0, fy=0):
        fx0, fy0 = self.cargas.get(n, (0, 0))
        self.cargas[n] = (fx0 + exacto(fx), fy0 + exacto(fy))
        self._sol = None
        return self

    def limpiar_cargas(self):
        self.cargas = {}
        self._sol = None
        return self

    # 2.2.- GEOMETRY
    def extremos(self, m):
        return partes(m)

    def longitud(self, m):
        a, b = self.extremos(m)
        (xa, ya), (xb, yb) = self.nodos[a], self.nodos[b]
        return sp.sqrt((xb - xa) ** 2 + (yb - ya) ** 2)

    # Unit vector pointing away from the joint: a positive member force is tension.
    def unitario(self, m, desde):
        a, b = self.extremos(m)
        otro = b if desde == a else a
        (x0, y0), (x1, y1) = self.nodos[desde], self.nodos[otro]
        L = self.longitud(m)
        return (limpio((x1 - x0) / L), limpio((y1 - y0) / L))

    def elementos_en(self, n):
        return [m for m in self.elementos if n in partes(m)]

    # 2.3.- UNKNOWNS AND DETERMINACY
    def F(self, m):
        return sp.Symbol(f"F_{m}")

    # Pin: Rx and Ry; roller: one reaction normal to its supporting surface.
    def reacciones(self):
        R = []
        for n, ap in self.apoyos.items():
            if ap[0] == "articulacion":
                R.append((sp.Symbol(f"{n}_x"), n, (1, 0)))
                R.append((sp.Symbol(f"{n}_y"), n, (0, 1)))
            else:
                d = ap[1]
                eje = "y" if d == (0, 1) else ("x" if d == (1, 0) else "")
                R.append((sp.Symbol(f"{n}{('_' + eje) if eje else ''}"), n, d))
        return R

    # Statically determinate and rigid if m + r = 2n and the system rank is 2n.
    def determinacion(self):
        n, m, r = len(self.nodos), len(self.elementos), len(self.reacciones())
        A, _, _ = self._sistema()
        rango = A.rank()
        if m + r < 2 * n or rango < 2 * n:
            estado = "inestable (mecanismo)"
        elif m + r > 2 * n:
            estado = "estáticamente indeterminada (hiperestática)"
        else:
            estado = "isostática y estable"
        return {"n": n, "m": m, "r": r, "m+r": m + r, "2n": 2 * n,
                "rango": rango, "estado": estado,
                "ok": m + r == 2 * n and rango == 2 * n}

    # 2.4.- EQUILIBRIUM EQUATIONS AND EXACT SOLUTION
    def ecuaciones_nodo(self, n):
        sx, sy = 0, 0
        for m in self.elementos_en(n):
            ux, uy = self.unitario(m, n)
            sx += self.F(m) * ux
            sy += self.F(m) * uy
        for s, nn, (dx, dy) in self.reacciones():
            if nn == n:
                sx += s * dx
                sy += s * dy
        fx, fy = self.cargas.get(n, (0, 0))
        return sp.Eq(sx + fx, 0, evaluate=False), sp.Eq(sy + fy, 0, evaluate=False)

    def _sistema(self):
        incog = [self.F(m) for m in self.elementos] + [s for s, _, _ in self.reacciones()]
        eqs = []
        for n in self.nodos:
            eqs.extend(self.ecuaciones_nodo(n))
        A, b = sp.linear_eq_to_matrix([e.lhs - e.rhs for e in eqs], incog)
        return A, b, incog

    def resolver(self):
        if self._sol is not None:
            return self._sol
        d = self.determinacion()
        if not d["ok"]:
            raise ValueError(f"La armadura es {d['estado']}: m + r = {d['m+r']}, 2n = {d['2n']}, rango = {d['rango']}.")
        A, b, incog = self._sistema()
        x = A.LUsolve(b)
        self._sol = {str(s): limpio(v) for s, v in zip(incog, x)}
        return self._sol

    def fuerza(self, m):
        return self.resolver()[f"F_{mid(*partes(m))}"]

    # 2.5.- STEP-BY-STEP PROCEDURE: REACTIONS AND METHOD OF JOINTS
    def pasos_reacciones(self):
        R = self.reacciones()
        if len(R) != 3:
            return None

        piv = next((n for n, a in self.apoyos.items() if a[0] == "articulacion"), R[0][1])
        x0, y0 = self.nodos[piv]

        def momento(n, fx, fy):
            x, y = self.nodos[n]
            return (x - x0) * fy - (y - y0) * fx

        sm = sum(momento(n, fx, fy) for n, (fx, fy) in self.cargas.items())
        sm += sum(momento(n, s * d[0], s * d[1]) for s, n, d in R)
        sfx = sum(fx for fx, _ in self.cargas.values()) + sum(s * d[0] for s, _, d in R)
        sfy = sum(fy for _, fy in self.cargas.values()) + sum(s * d[1] for s, _, d in R)
        eqs = [sp.Eq(sp.expand(sm), 0), sp.Eq(sp.expand(sfx), 0), sp.Eq(sp.expand(sfy), 0)]
        sol = sp.solve(eqs, [s for s, _, _ in R], dict=True)[0]
        return Paso(f"Cuerpo libre: armadura completa (momentos respecto a {piv})",
                    eqs, {str(k): limpio(v) for k, v in sol.items()})

    def secuencia_nodos(self):
        pasos, conocidas = [], {}
        pr = self.pasos_reacciones()
        if pr:
            pasos.append(pr)
            conocidas.update({sp.Symbol(k): v for k, v in pr.resultados.items()})
        pendientes = list(self.nodos)
        ultimo = None
        while pendientes:
            cand = []
            for n in pendientes:
                eqs = [e.subs(conocidas) for e in self.ecuaciones_nodo(n)]
                inc = set().union(*[e.free_symbols for e in eqs if e is not sp.true])
                cand.append((len(inc), n, eqs, inc))

            vecino = lambda n: 0 if ultimo and n != ultimo and mid(n, ultimo) in self.elementos else 1
            cand.sort(key=lambda t: (t[0] if t[0] else 3, vecino(t[1]), list(self.nodos).index(t[1])))
            if cand[0][0] > 2 and any(c[0] == 0 for c in cand):
                cand.sort(key=lambda t: t[0])
            k, n, eqs, inc = cand[0]
            if k > 2:
                pasos.append(Paso("Sin nodo con ≤ 2 incógnitas: se requiere el método de secciones",
                                  nota="armadura compuesta"))
                break
            eqs_reales = [e for e in eqs if e not in (sp.true, sp.false)]
            sol = sp.solve(eqs_reales, list(inc), dict=True)[0] if inc else {}
            conocidas.update(sol)
            nota = "comprobación (todas las fuerzas ya conocidas)" if not inc else ""
            pasos.append(Paso(f"Cuerpo libre: nodo {n}", [self.ecuaciones_nodo(n)[0], self.ecuaciones_nodo(n)[1]],
                              {str(s): limpio(v) for s, v in sol.items()}, nodo=n, nota=nota))
            pendientes.remove(n)
            ultimo = n
        return pasos

    # 2.6.- ZERO-FORCE MEMBERS BY INSPECTION
    def fuerza_cero_por_inspeccion(self):
        cero, razones = set(), {}
        cambio = True
        while cambio:
            cambio = False
            for n in self.nodos:
                if n in self.apoyos or any(self.cargas.get(n, (0, 0))):
                    continue
                act = [m for m in self.elementos_en(n) if m not in cero]
                if len(act) == 2:
                    u, v = self.unitario(act[0], n), self.unitario(act[1], n)
                    if sp.simplify(u[0] * v[1] - u[1] * v[0]) != 0:
                        for m in act:
                            cero.add(m); razones[m] = f"nodo {n}: dos elementos no colineales sin carga"
                        cambio = True
                elif len(act) == 3:
                    for a, b in combinations(act, 2):
                        u, v = self.unitario(a, n), self.unitario(b, n)
                        if sp.simplify(u[0] * v[1] - u[1] * v[0]) == 0:
                            (c,) = [m for m in act if m not in (a, b)]
                            cero.add(c); razones[c] = f"nodo {n}: {a} y {b} colineales, sin carga"
                            cambio = True
                            break
        return razones

    # 2.7.- METHOD OF SECTIONS
    def interseccion(self, m1, m2):
        (a1, b1), (a2, b2) = self.extremos(m1), self.extremos(m2)
        p1, p2 = sp.Point(*self.nodos[a1]), sp.Point(*self.nodos[b1])
        q1, q2 = sp.Point(*self.nodos[a2]), sp.Point(*self.nodos[b2])
        r = sp.Line(p1, p2).intersection(sp.Line(q1, q2))
        return r[0] if r and isinstance(r[0], sp.Point) else None

    # Moments about the intersection of the other two cut members; if they are parallel, ΣF perpendicular.
    def seccion(self, cortados, lado):
        cortados = [mid(*partes(m)) for m in cortados]
        lado = set(lado)
        sol = self.resolver()
        R = self.reacciones()

        ext = []
        for n in lado:
            fx, fy = self.cargas.get(n, (0, 0))
            if fx or fy:
                ext.append((n, fx, fy, "carga"))
        for s, n, d in R:
            if n in lado:
                v = sol[str(s)]
                if v != 0:
                    ext.append((n, v * d[0], v * d[1], str(s)))

        fuerzas = []
        for m in cortados:
            a, b = self.extremos(m)
            n_in = a if a in lado else b
            ux, uy = self.unitario(m, n_in)
            fuerzas.append((m, n_in, ux, uy))

        pasos = []
        for m, n_in, ux, uy in fuerzas:
            otros = [f for f in fuerzas if f[0] != m]
            punto = None
            if len(otros) == 2:
                punto = self.interseccion(otros[0][0], otros[1][0])
            if punto is not None:
                x0, y0 = punto.x, punto.y
                mom = 0
                for n, fx, fy, _ in ext:
                    x, y = self.nodos[n]
                    mom += (x - x0) * fy - (y - y0) * fx
                for mm, nn, vx, vy in fuerzas:
                    x, y = self.nodos[nn]
                    mom += self.F(mm) * ((x - x0) * vy - (y - y0) * vx)
                eq = sp.Eq(sp.expand(mom), 0)
                nom = next((k for k, v in self.nodos.items() if v == (x0, y0)), None)
                titulo = f"{self.F(m)}: ΣM respecto a {nom or f'({x0}, {y0})'} = 0"
            else:
                vx, vy = otros[0][2], otros[0][3]
                nx, ny = -vy, vx
                s = sum(fx * nx + fy * ny for _, fx, fy, _ in ext)
                s += sum(self.F(mm) * (wx * nx + wy * ny) for mm, _, wx, wy in fuerzas)
                eq = sp.Eq(sp.expand(s), 0)
                titulo = f"{self.F(m)}: ΣF perpendicular a {otros[0][0]} y {otros[1][0]} = 0"
            incog = [self.F(mm) for mm, *_ in fuerzas if eq.has(self.F(mm))]
            if incog == [self.F(m)]:
                v = limpio(sp.solve(eq, self.F(m))[0])
                pasos.append(Paso(titulo, [eq], {str(self.F(m)): v}))

        for p in pasos:
            for k, v in p.resultados.items():
                p.nota = "coincide con el método de los nodos" if sp.simplify(v - sol[k]) == 0 else "NO coincide"
        return pasos

# ======================================================================
# 3.- RESULT FORMATTING
# ======================================================================
def tc(v, uf="", dec=3):
    v = limpio(v)
    if v == 0:
        return "0"
    val = float(abs(v))
    txt = f"{val:.{dec}g}" if val < 1000 else f"{val:,.0f}".replace(",", " ")
    if "e" in txt:
        txt = f"{val:.0f}"
    return f"{txt} {uf} {'T' if v > 0 else 'C'}".replace("  ", " ")
