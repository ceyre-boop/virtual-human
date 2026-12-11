"""Minimal CellML 1.0/1.1 -> Python translator for published models that libcellml cannot analyse.

Reads a CellML file, merges variables across connections, orders the algebraic equations by dependency and builds
`CellModel` with `rhs(t, y)`, named states, named constants and named algebraic variables. Units are ignored (the source units
are trusted). No parameter is altered here. Only the MathML subset used by the Physiome Korzeniewski/Cortassa files is supported;
anything else raises, so a model is never run with a silently dropped equation.
"""
from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

import numpy as np

_M = "{http://www.w3.org/1998/Math/MathML}"
_NS_CELLML = ("http://www.cellml.org/cellml/1.0#", "http://www.cellml.org/cellml/1.1#")


def _local(tag: str) -> str:
    return tag.split("}")[-1]


class _UF:
    def __init__(self):
        self.p: dict = {}

    def find(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        self.p[self.find(a)] = self.find(b)


def _expr(node, name_of) -> str:
    t = _local(node.tag)
    kids = list(node)
    if t == "ci":
        return name_of(node.text.strip())
    if t == "cn":
        if len(kids) and _local(kids[0].tag) == "sep":
            mant = (node.text or "").strip()
            exp = (kids[0].tail or "").strip()
            return f"({mant}e{exp})"
        return f"({(node.text or '').strip()})"
    if t == "pi":
        return "math.pi"
    if t == "exponentiale":
        return "math.e"
    if t == "true":
        return "True"
    if t == "false":
        return "False"
    if t == "piecewise":
        pieces, other = [], "float('nan')"
        for k in kids:
            if _local(k.tag) == "piece":
                v, c = list(k)
                pieces.append((_expr(c, name_of), _expr(v, name_of)))
            elif _local(k.tag) == "otherwise":
                other = _expr(list(k)[0], name_of)
        s = other
        for c, v in reversed(pieces):
            s = f"(({v}) if ({c}) else ({s}))"
        return s
    if t == "apply":
        op = _local(kids[0].tag)
        a = kids[1:]
        if op == "diff":
            raise ValueError("diff handled by the caller")
        e = lambda i: _expr(a[i], name_of)
        if op == "plus":
            return "(" + "+".join(e(i) for i in range(len(a))) + ")"
        if op == "minus":
            return f"(-{e(0)})" if len(a) == 1 else f"({e(0)}-{e(1)})"
        if op == "times":
            return "(" + "*".join(e(i) for i in range(len(a))) + ")"
        if op == "divide":
            return f"({e(0)}/{e(1)})"
        if op == "power":
            return f"_pow({e(0)},{e(1)})"
        if op == "root":
            if a and _local(a[0].tag) == "degree":
                return f"_pow({_expr(a[1], name_of)},1.0/{_expr(list(a[0])[0], name_of)})"
            return f"math.sqrt({e(0)})"
        if op == "exp":
            return f"math.exp({e(0)})"
        if op == "ln":
            return f"math.log({e(0)})"
        if op == "log":
            if a and _local(a[0].tag) == "logbase":
                return f"(math.log({_expr(a[1], name_of)})/math.log({_expr(list(a[0])[0], name_of)}))"
            return f"math.log10({e(0)})"
        if op == "abs":
            return f"abs({e(0)})"
        if op in ("sin", "cos", "tan", "sinh", "cosh", "tanh", "asin", "acos", "atan"):
            return f"math.{op}({e(0)})"
        if op == "floor":
            return f"math.floor({e(0)})"
        if op == "ceiling":
            return f"math.ceil({e(0)})"
        if op in ("eq", "neq", "gt", "lt", "geq", "leq"):
            sym = {"eq": "==", "neq": "!=", "gt": ">", "lt": "<", "geq": ">=", "leq": "<="}[op]
            return f"({e(0)}{sym}{e(1)})"
        if op in ("and", "or"):
            return "(" + f" {op} ".join(e(i) for i in range(len(a))) + ")"
        if op == "not":
            return f"(not {e(0)})"
        if op in ("max", "min"):
            return f"{op}(" + ",".join(e(i) for i in range(len(a))) + ")"
        raise ValueError(f"unsupported MathML operator {op}")
    raise ValueError(f"unsupported MathML element {t}")


def _pow(a, b):
    try:
        return a ** b
    except ZeroDivisionError:
        return float("inf")


@dataclass
class CellModel:
    states: list
    state_init: np.ndarray
    constants: dict
    algebraic: list = field(default_factory=list)
    _code: object = None
    _src: str = ""

    def evaluate(self, y, consts=None, want_alg=False):
        env = {"math": math, "_pow": _pow}
        c = self.constants if consts is None else consts
        local = {**c}
        for n, v in zip(self.states, y):
            local[n] = float(v)
        exec(self._code, env, local)
        if want_alg:
            return local
        return np.array([local["d__" + n] for n in self.states])


def load(path: str) -> CellModel:
    root = ET.parse(path).getroot()
    comps = {c.get("name"): c for c in root if _local(c.tag) == "component"}
    uf = _UF()
    for con in root:
        if _local(con.tag) != "connection":
            continue
        cc = [x for x in con if _local(x.tag) == "map_components"][0]
        c1, c2 = cc.get("component_1"), cc.get("component_2")
        for mv in con:
            if _local(mv.tag) == "map_variables":
                uf.union((c1, mv.get("variable_1")), (c2, mv.get("variable_2")))
    # canonical names: prefer the component that defines the variable (has math defining it) or an initial value
    members: dict = {}
    for cn, c in comps.items():
        for v in c:
            if _local(v.tag) == "variable":
                members.setdefault(uf.find((cn, v.get("name"))), []).append((cn, v.get("name"), v.get("initial_value")))
    canon = {}
    used = set()
    for rep, ms in members.items():
        ms_sorted = sorted(ms, key=lambda m: (m[2] is None, m[0]))
        base = re.sub(r"\W", "_", ms_sorted[0][1])
        nm = base
        k = 1
        while nm in used:
            k += 1
            nm = f"{base}_{k}"
        used.add(nm)
        canon[rep] = nm
    name_for = lambda cn, v: canon[uf.find((cn, v))]
    inits = {}
    for rep, ms in members.items():
        vals = [float(m[2]) for m in ms if m[2] is not None]
        if vals:
            inits[canon[rep]] = vals[0]
    eqs: dict = {}  # defined variable -> expression string
    odes: dict = {}  # state -> expression string
    for cn, c in comps.items():
        for m in c:
            if _local(m.tag) != "math":
                continue
            f = lambda tag_name, cn=cn: name_for(cn, tag_name)
            for ap in m:
                if _local(ap.tag) != "apply" or _local(list(ap)[0].tag) != "eq":
                    raise ValueError(f"top-level equation expected in {cn}")
                lhs, rhs = list(ap)[1], list(ap)[2]
                if _local(lhs.tag) == "apply" and _local(list(lhs)[0].tag) == "diff":
                    st = f(list(lhs)[2].text.strip())
                    odes[st] = _expr(rhs, f)
                else:
                    nm = f(lhs.text.strip())
                    if nm in eqs:
                        raise ValueError(f"variable {nm} defined twice")
                    eqs[nm] = _expr(rhs, f)
    states = sorted(odes)
    consts = {k: v for k, v in inits.items() if k not in eqs and k not in odes}
    # dependency order
    deps = {k: set(t for t in re.findall(r"[A-Za-z_]\w*", v) if t in eqs) for k, v in eqs.items()}
    order, seen, tmp = [], set(), set()

    def visit(k):
        if k in seen:
            return
        if k in tmp:
            raise ValueError(f"algebraic loop at {k}")
        tmp.add(k)
        for d in deps[k]:
            visit(d)
        tmp.discard(k)
        seen.add(k)
        order.append(k)

    import sys
    sys.setrecursionlimit(10000)
    for k in eqs:
        visit(k)
    lines = [f"{k} = {eqs[k]}" for k in order] + [f"d__{s} = {odes[s]}" for s in states]
    src = "\n".join(lines)
    unknown = set()
    for ex in list(eqs.values()) + list(odes.values()):
        for t in re.findall(r"[A-Za-z_]\w*", re.sub(r"math\.\w+", "", ex)):
            if t not in eqs and t not in odes and t not in consts and t not in ("math", "_pow", "abs", "max", "min", "float", "nan", "True", "False", "e", "pi"):
                unknown.add(t)
    unknown -= {"e", "pi"}
    if unknown:
        raise ValueError(f"undefined symbols (no equation or initial value): {sorted(unknown)[:12]}")
    model = CellModel(states=states, state_init=np.array([inits.get(s, np.nan) for s in states]), constants=consts, algebraic=order)
    model._src = src
    model._code = compile(src, "<cellml>", "exec")
    return model
