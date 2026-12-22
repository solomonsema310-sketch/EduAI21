# -*- coding: utf-8 -*-
"""Deterministic step-by-step solver for math, physics, and curated Ethiopian Q&A."""

from __future__ import annotations

import ast
import math
import operator
import re
from typing import Any, Optional

_BINARY_OPS: dict[type[ast.operator], Any] = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY_OPS: dict[type[ast.unaryop], Any] = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _fmt_num(value: float) -> str:
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.4f}".rstrip("0").rstrip(".")


def _safe_eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _safe_eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPS:
        return float(_UNARY_OPS[type(node.op)](_safe_eval_node(node.operand)))
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPS:
        left = _safe_eval_node(node.left)
        right = _safe_eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 100:
            raise ValueError("Exponent too large")
        return float(_BINARY_OPS[type(node.op)](left, right))
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "sqrt"
        and len(node.args) == 1
    ):
        arg = _safe_eval_node(node.args[0])
        if arg < 0:
            raise ValueError("Square root of negative number")
        return math.sqrt(arg)
    raise ValueError("Unsupported expression")


def _parse_linear_side(expr: str, var: str) -> tuple[float, float]:
    """Return (coeff_of_var, constant) for a simple linear expression like '3x - 7'."""
    cleaned = expr.replace(" ", "").replace("−", "-")
    if not cleaned:
        return 0.0, 0.0
    if cleaned[0] not in "+-":
        cleaned = "+" + cleaned
    terms = re.findall(r"[+-][^+-]+", cleaned)
    if "".join(terms) != cleaned:
        raise ValueError("Unsupported linear term")

    a = 0.0
    b = 0.0
    for term in terms:
        if term.endswith(var):
            coeff_str = term[:-1]
            if coeff_str in ("+", ""):
                a += 1.0
            elif coeff_str == "-":
                a -= 1.0
            else:
                a += float(coeff_str)
        elif var in term:
            raise ValueError("Non-linear term")
        else:
            b += float(term)
    return a, b


def _solve_linear_equation(query: str) -> Optional[str]:
    match = re.search(
        r"(?<![a-zA-Z])([+-]?\s*(?:\d+(?:\.\d+)?\s*)?[a-zA-Z](?![a-zA-Z])(?:\s*[+-]\s*\d+(?:\.\d+)?(?:\s*[a-zA-Z](?![a-zA-Z]))?)*\s*=\s*[+-]?\s*(?:\d+(?:\.\d+)?(?:\s*[a-zA-Z](?![a-zA-Z]))?)(?:\s*[+-]\s*\d+(?:\.\d+)?(?:\s*[a-zA-Z](?![a-zA-Z]))?)*)(?![a-zA-Z])",
        query,
    )
    if not match or "^" in query or "²" in query:
        return None
    eq_str = match.group(1)
    vars_found = sorted(set(re.findall(r"[a-zA-Z]", eq_str)))
    if len(vars_found) != 1 or "=" not in eq_str:
        return None
    var = vars_found[0]
    lhs, rhs = eq_str.split("=", 1)
    try:
        a1, b1 = _parse_linear_side(lhs, var)
        a2, b2 = _parse_linear_side(rhs, var)
    except ValueError:
        return None

    net_a = a1 - a2
    net_b = b2 - b1
    if abs(net_a) < 1e-12:
        if abs(net_b) < 1e-12:
            return (
                f"**Step-by-Step Linear Equation Solution ({eq_str.strip()}):**\n\n"
                f"Both sides simplify identically, so **every real number** is a solution (infinitely many solutions)."
            )
        return (
            f"**Step-by-Step Linear Equation Solution ({eq_str.strip()}):**\n\n"
            f"The variable terms cancel out leaving `0 = {_fmt_num(net_b)}`, which is false. Therefore there is **no solution**."
        )

    ans = net_b / net_a
    ans_str = _fmt_num(ans)
    lhs_check = a1 * ans + b1
    steps = [
        f"**Step-by-Step Linear Equation Solution (`{eq_str.strip()}`):**",
        "",
        f"1. **Collect `{var}` terms on the left and constants on the right:**",
        f"   `({_fmt_num(a1)} − {_fmt_num(a2)}){var} = {_fmt_num(b2)} − ({_fmt_num(b1)})`",
        f"2. **Simplify both sides:**",
        f"   `{_fmt_num(net_a)}{var} = {_fmt_num(net_b)}`",
        f"3. **Divide both sides by `{_fmt_num(net_a)}`:**",
        f"   `{var} = {_fmt_num(net_b)} / {_fmt_num(net_a)} = `**`{ans_str}`**",
        "",
        f"• **Check:** Substituting `{var} = {ans_str}` into the left side gives `{_fmt_num(lhs_check)}` ✓",
    ]
    return "\n".join(steps)


def _solve_quadratic_equation(query: str) -> Optional[str]:
    norm = query.replace("²", "^2").replace("−", "-")
    m = re.search(
        r"([+-]?\s*\d*(?:\.\d+)?)\s*([a-zA-Z])\s*\^\s*2\s*([+-]\s*\d*(?:\.\d+)?\s*[a-zA-Z])?\s*([+-]\s*\d+(?:\.\d+)?)?\s*=\s*0",
        norm.replace(" ", ""),
    )
    if not m:
        return None
    a_raw, var, bx_raw, c_raw = m.groups()
    try:
        a = 1.0 if a_raw in ("", "+") else (-1.0 if a_raw == "-" else float(a_raw))
        b = 0.0
        if bx_raw:
            b_part = bx_raw[:-1]
            b = 1.0 if b_part in ("", "+") else (-1.0 if b_part == "-" else float(b_part))
        c = float(c_raw) if c_raw else 0.0
    except ValueError:
        return None
    if abs(a) < 1e-12:
        return None

    disc = b * b - 4 * a * c
    lines = [
        f"**Step-by-Step Quadratic Solution (`{_fmt_num(a)}{var}² + {_fmt_num(b)}{var} + {_fmt_num(c)} = 0`):**",
        "",
        f"1. **Identify coefficients:** `a = {_fmt_num(a)}`, `b = {_fmt_num(b)}`, `c = {_fmt_num(c)}`",
        f"2. **Compute discriminant (`Δ = b² − 4ac`):**",
        f"   `Δ = ({_fmt_num(b)})² − 4({_fmt_num(a)})({_fmt_num(c)}) = {_fmt_num(disc)}`",
    ]
    if disc > 1e-12:
        root_d = math.sqrt(disc)
        r1 = (-b + root_d) / (2 * a)
        r2 = (-b - root_d) / (2 * a)
        lines.extend([
            "3. **Apply the quadratic formula (`x = [-b ± √Δ] / 2a`):**",
            f"   `{var}₁ = ({_fmt_num(-b)} + {_fmt_num(root_d)}) / {_fmt_num(2 * a)} = `**`{_fmt_num(r1)}`**",
            f"   `{var}₂ = ({_fmt_num(-b)} − {_fmt_num(root_d)}) / {_fmt_num(2 * a)} = `**`{_fmt_num(r2)}`**",
        ])
    elif abs(disc) <= 1e-12:
        r = -b / (2 * a)
        lines.append(f"3. **Repeated real root (`Δ = 0`):** `{var} = `**`{_fmt_num(r)}`**")
    else:
        lines.append("3. **No real roots (`Δ < 0`):** The discriminant is negative, so solutions are complex.")
    return "\n".join(lines)


def _solve_arithmetic(query: str) -> Optional[str]:
    cleaned = (
        query.replace("×", "*")
        .replace("÷", "/")
        .replace("−", "-")
        .replace("^", "**")
    )
    # Find candidate arithmetic spans (numbers, operators, parentheses, optional sqrt)
    for m in re.finditer(r"(?:sqrt\s*\(|[\d\+\-\*\/\%\(\)\s\.])+", cleaned):
        expr = m.group(0).strip()
        if len(expr) < 3 or not re.search(r"\d", expr):
            continue
        if not any(op in expr for op in ("+", "-", "*", "/", "%", "sqrt")):
            continue
        try:
            tree = ast.parse(expr, mode="eval")
            val = _safe_eval_node(tree)
        except Exception:
            continue
        display_expr = expr.replace("**", "^")
        return (
            f"**Step-by-Step Arithmetic Evaluation:**\n\n"
            f"• **Expression:** `{display_expr}`\n"
            f"• **Order of Operations (BODMAS/PEMDAS):** Evaluate parentheses and exponents/roots first, then multiplication/division, then addition/subtraction.\n"
            f"• **Result:** **`{_fmt_num(val)}`**"
        )
    return None


def _solve_percentage(query: str) -> Optional[str]:
    q = query.lower().strip()
    m1 = re.search(r"(\d+(?:\.\d+)?)\s*%\s*(?:of)\s*(\d+(?:\.\d+)?)", q)
    if m1:
        pct, base = float(m1.group(1)), float(m1.group(2))
        ans = (pct / 100.0) * base
        return (
            f"**Step-by-Step Percentage Calculation (`{_fmt_num(pct)}% of {_fmt_num(base)}`):**\n\n"
            f"1. **Convert percentage to decimal/fraction:** `{_fmt_num(pct)}% = {_fmt_num(pct)} / 100 = {_fmt_num(pct / 100.0)}`\n"
            f"2. **Multiply by the total:** `{_fmt_num(pct / 100.0)} × {_fmt_num(base)} = `**`{_fmt_num(ans)}`**"
        )
    m2 = re.search(r"(?:what\s+(?:percent|%)\s+is\s+)(\d+(?:\.\d+)?)\s*(?:out\s+of|of|/)\s*(\d+(?:\.\d+)?)", q)
    if m2:
        part, whole = float(m2.group(1)), float(m2.group(2))
        if whole != 0:
            pct = (part / whole) * 100.0
            return (
                f"**Step-by-Step Percentage Ratio (`{_fmt_num(part)} out of {_fmt_num(whole)}`):**\n\n"
                f"1. **Divide part by whole:** `{_fmt_num(part)} / {_fmt_num(whole)} = {_fmt_num(part / whole)}`\n"
                f"2. **Multiply by 100%:** `{_fmt_num(part / whole)} × 100% = `**`{_fmt_num(pct)}%`**"
            )
    return None


def _solve_statistics(query: str) -> Optional[str]:
    q = query.lower()
    if not any(k in q for k in ("mean", "average", "median")):
        return None
    nums = [float(x) for x in re.findall(r"(?<![a-zA-Z])-?\d+(?:\.\d+)?", query)]
    if len(nums) < 2:
        return None
    sorted_nums = sorted(nums)
    total = sum(nums)
    n = len(nums)
    mean_val = total / n
    mid = n // 2
    median_val = sorted_nums[mid] if n % 2 == 1 else (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0
    return (
        "**Step-by-Step Statistics Solution:**\n\n"
        f"• **Data values ({n} items):** `{', '.join(_fmt_num(x) for x in nums)}`\n"
        f"• **Sorted order:** `{', '.join(_fmt_num(x) for x in sorted_nums)}`\n"
        f"1. **Mean (Average):** `Sum / Count = {_fmt_num(total)} / {n} = `**`{_fmt_num(mean_val)}`**\n"
        f"2. **Median (Middle value):** **`{_fmt_num(median_val)}`**"
    )


def _solve_physics_or_geometry(query: str) -> Optional[str]:
    q = query.lower()

    # Percentage & statistics
    for stat_fn in (_solve_percentage, _solve_statistics):
        hit = stat_fn(query)
        if hit:
            return hit

    # Speed / velocity: v = d / t
    if any(k in q for k in ("speed", "velocity")) and "kinetic" not in q and "wave" not in q:
        d_m = re.search(r"(?:d|distance)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:m|km)?", q)
        t_m = re.search(r"(?:t|time)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:s|sec|seconds|h|hr|hours)?", q)
        if d_m and t_m:
            d_val, t_val = float(d_m.group(1)), float(t_m.group(1))
            if t_val != 0:
                return (
                    "**Physics Solution — Average Speed (`v = d / t`):**\n\n"
                    f"1. **Given:** Distance `d = {_fmt_num(d_val)}`, Time `t = {_fmt_num(t_val)}`\n"
                    f"2. **Calculation:** `v = {_fmt_num(d_val)} / {_fmt_num(t_val)} = `**`{_fmt_num(d_val / t_val)}`** (m/s or km/h)"
                )

    # Density: rho = m / V
    if "density" in q:
        m_m = re.search(r"(?:m|mass)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        v_m = re.search(r"(?:v|volume)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        if m_m and v_m:
            m_val, v_val = float(m_m.group(1)), float(v_m.group(1))
            if v_val != 0:
                return (
                    "**Science Solution — Density (`ρ = m / V`):**\n\n"
                    f"1. **Given:** Mass `m = {_fmt_num(m_val)}`, Volume `V = {_fmt_num(v_val)}`\n"
                    f"2. **Calculation:** `ρ = {_fmt_num(m_val)} / {_fmt_num(v_val)} = `**`{_fmt_num(m_val / v_val)}`**"
                )

    # Potential Energy: PE = m * g * h
    if "potential energy" in q:
        m_m = re.search(r"(?:m|mass)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        h_m = re.search(r"(?:h|height)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        if m_m and h_m:
            m_val, h_val = float(m_m.group(1)), float(h_m.group(1))
            g_m = re.search(r"(?:g|gravity)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
            g_val = float(g_m.group(1)) if g_m else 9.8
            pe = m_val * g_val * h_val
            return (
                "**Physics Solution — Gravitational Potential Energy (`PE = m · g · h`):**\n\n"
                f"1. **Given:** `m = {_fmt_num(m_val)} kg`, `h = {_fmt_num(h_val)} m`, `g = {_fmt_num(g_val)} m/s²`\n"
                f"2. **Calculation:** `PE = {_fmt_num(m_val)} × {_fmt_num(g_val)} × {_fmt_num(h_val)} = `**`{_fmt_num(pe)} J`**"
            )

    # Molarity: M = n / V
    if "molarity" in q:
        n_m = re.search(r"(?:n|moles?)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        v_m = re.search(r"(?:v|volume)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        if n_m and v_m:
            n_val, v_val = float(n_m.group(1)), float(v_m.group(1))
            if v_val != 0:
                return (
                    "**Chemistry Solution — Molarity (`M = n / V`):**\n\n"
                    f"1. **Given:** Moles `n = {_fmt_num(n_val)} mol`, Volume `V = {_fmt_num(v_val)} L`\n"
                    f"2. **Calculation:** `M = {_fmt_num(n_val)} / {_fmt_num(v_val)} = `**`{_fmt_num(n_val / v_val)} mol/L (M)`**"
                )

    # Circle area / circumference
    if "circle" in q and any(k in q for k in ("area", "circumference", "perimeter")):
        r_m = re.search(r"(?:r|radius)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        d_m = re.search(r"(?:d|diameter)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        r_val = float(r_m.group(1)) if r_m else (float(d_m.group(1)) / 2.0 if d_m else None)
        if r_val is not None:
            area = math.pi * (r_val**2)
            circ = 2 * math.pi * r_val
            return (
                f"**Geometry Solution — Circle (`r = {_fmt_num(r_val)}`):**\n\n"
                f"• **Area (`A = πr²`):** `π × ({_fmt_num(r_val)})² ≈ `**`{_fmt_num(area)}`**\n"
                f"• **Circumference (`C = 2πr`):** `2 × π × {_fmt_num(r_val)} ≈ `**`{_fmt_num(circ)}`**"
            )

    # Triangle area
    if "triangle" in q and "area" in q:
        b_m = re.search(r"(?:b|base)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        h_m = re.search(r"(?:h|height)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        if b_m and h_m:
            b_val, h_val = float(b_m.group(1)), float(h_m.group(1))
            return (
                "**Geometry Solution — Triangle Area (`A = ½ · b · h`):**\n\n"
                f"1. **Given:** Base `b = {_fmt_num(b_val)}`, Height `h = {_fmt_num(h_val)}`\n"
                f"2. **Calculation:** `A = 0.5 × {_fmt_num(b_val)} × {_fmt_num(h_val)} = `**`{_fmt_num(0.5 * b_val * h_val)}`**"
            )

    # Rectangle area / perimeter
    if "rectangle" in q and any(k in q for k in ("area", "perimeter")):
        l_m = re.search(r"(?:l|length)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        w_m = re.search(r"(?:w|width)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        if l_m and w_m:
            l_val, w_val = float(l_m.group(1)), float(w_m.group(1))
            return (
                f"**Geometry Solution — Rectangle (`l = {_fmt_num(l_val)}, w = {_fmt_num(w_val)}`):**\n\n"
                f"• **Area (`l × w`):** **`{_fmt_num(l_val * w_val)}`**\n"
                f"• **Perimeter (`2(l + w)`):** **`{_fmt_num(2 * (l_val + w_val))}`**"
            )

    # Force: F = m * a
    if "force" in q or "newton" in q:
        m_match = re.search(r"(?:m|mass)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:kg)?", q)
        a_match = re.search(r"(?:a|acceleration)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:m/s|m/s\^2|m/s2)?", q)
        if m_match and a_match:
            m_val = float(m_match.group(1))
            a_val = float(a_match.group(1))
            force = m_val * a_val
            return (
                "**Physics Solution — Newton's Second Law (`F = m · a`):**\n\n"
                f"1. **Given:** Mass `m = {_fmt_num(m_val)} kg`, Acceleration `a = {_fmt_num(a_val)} m/s²`\n"
                "2. **Formula:** `F = m × a`\n"
                f"3. **Calculation:** `F = {_fmt_num(m_val)} × {_fmt_num(a_val)} = `**`{_fmt_num(force)} N`**"
            )

    # Ohm's Law: V = I * R
    if any(k in q for k in ("ohm", "voltage", "current", "resistance")):
        i_match = re.search(r"(?:i|current)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:a|amp|amps|amperes)?", q)
        r_match = re.search(r"(?:r|resistance)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:ohm|ohms|ω)?", q)
        v_match = re.search(r"(?:v|voltage)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)\s*(?:v|volt|volts)?", q)
        if i_match and r_match and not v_match:
            i_val, r_val = float(i_match.group(1)), float(r_match.group(1))
            return (
                "**Physics Solution — Ohm's Law (`V = I · R`):**\n\n"
                f"1. **Given:** Current `I = {_fmt_num(i_val)} A`, Resistance `R = {_fmt_num(r_val)} Ω`\n"
                f"2. **Calculation:** `V = {_fmt_num(i_val)} × {_fmt_num(r_val)} = `**`{_fmt_num(i_val * r_val)} V`**"
            )
        if v_match and r_match and not i_match:
            v_val, r_val = float(v_match.group(1)), float(r_match.group(1))
            if r_val != 0:
                return (
                    "**Physics Solution — Ohm's Law (`I = V / R`):**\n\n"
                    f"1. **Given:** Voltage `V = {_fmt_num(v_val)} V`, Resistance `R = {_fmt_num(r_val)} Ω`\n"
                    f"2. **Calculation:** `I = {_fmt_num(v_val)} / {_fmt_num(r_val)} = `**`{_fmt_num(v_val / r_val)} A`**"
                )

    # Kinetic energy: KE = 0.5 * m * v^2
    if "kinetic energy" in q:
        m_match = re.search(r"(?:m|mass)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        v_match = re.search(r"(?:v|velocity|speed)\s*(?:=|is|of)?\s*(\d+(?:\.\d+)?)", q)
        if m_match and v_match:
            m_val, v_val = float(m_match.group(1)), float(v_match.group(1))
            ke = 0.5 * m_val * (v_val**2)
            return (
                "**Physics Solution — Kinetic Energy (`KE = ½mv²`):**\n\n"
                f"1. **Given:** Mass `m = {_fmt_num(m_val)} kg`, Speed `v = {_fmt_num(v_val)} m/s`\n"
                f"2. **Calculation:** `KE = 0.5 × {_fmt_num(m_val)} × ({_fmt_num(v_val)})² = `**`{_fmt_num(ke)} J`**"
            )

    # Pythagorean theorem
    if "pythagor" in q:
        nums = [float(x) for x in re.findall(r"\b\d+(?:\.\d+)?\b", q)]
        if len(nums) >= 2:
            a_val, b_val = nums[0], nums[1]
            c_val = math.sqrt(a_val**2 + b_val**2)
            return (
                "**Geometry Solution — Pythagorean Theorem (`a² + b² = c²`):**\n\n"
                f"1. **Given legs:** `a = {_fmt_num(a_val)}`, `b = {_fmt_num(b_val)}`\n"
                f"2. **Substitute:** `c² = {_fmt_num(a_val)}² + {_fmt_num(b_val)}² = {_fmt_num(a_val**2 + b_val**2)}`\n"
                f"3. **Hypotenuse:** `c = √{_fmt_num(a_val**2 + b_val**2)} = `**`{_fmt_num(c_val)}`**"
            )
        return (
            "**The Pythagorean Theorem (`a² + b² = c²`):**\n\n"
            "In any **right-angled triangle**, the square of the hypotenuse `c` (the side opposite the 90° angle) equals the sum of the squares of the other two sides (`a` and `b`).\n\n"
            "• **Formula:** `c = √(a² + b²)`\n"
            "• **Worked Example:** If a right triangle has legs `a = 3 cm` and `b = 4 cm`, then `c² = 3² + 4² = 9 + 16 = 25`, so `c = 5 cm`.\n"
            "• **Exam Tip:** Common Ethiopian exam Pythagorean triples are **(3, 4, 5)**, **(5, 12, 13)**, and **(8, 15, 17)**."
        )

    return None


def solve_math_or_science_problem(query: str) -> Optional[str]:
    """Solve linear/quadratic equations, arithmetic expressions, and physics/geometry formulas."""
    text = (query or "").strip()
    if not text:
        return None
    for solver in (
        _solve_physics_or_geometry,
        _solve_quadratic_equation,
        _solve_linear_equation,
        _solve_arithmetic,
    ):
        ans = solver(text)
        if ans:
            return ans
    return None


def search_exam_question_bank(query: str, subject: Optional[str] = None) -> Optional[str]:
    """Match a student's question against the curated 13-subject Ethiopian exam bank."""
    raw = (query or "").strip()
    if len(raw) < 10:
        return None
    # Extract quoted question text when present (e.g. from Quiz Me 'Explain why the answer to "..."')
    quoted = re.search(r'"([^"]{10,})"', raw)
    target = quoted.group(1) if quoted else raw
    target_lower = target.lower()

    stop = {
        "what", "which", "where", "when", "why", "how", "does", "explain", "answer",
        "following", "true", "false", "that", "this", "with", "from", "about",
    }
    q_tokens = {
        tok for tok in re.findall(r"[a-z0-9\u1200-\u137F]+", target_lower)
        if len(tok) >= 3 and tok not in stop
    }
    if len(q_tokens) < 2 and not quoted:
        return None

    try:
        from exam_banks import COMPREHENSIVE_60_EXAMS
    except Exception:
        return None

    best_score = 0.0
    best_item: Optional[tuple[str, dict[str, Any]]] = None

    for exam in COMPREHENSIVE_60_EXAMS:
        ex_subj = str(exam.get("subject") or "")
        subj_bonus = 0.15 if subject and ex_subj.lower() == subject.lower() else 0.0
        for q in exam.get("questions", []):
            q_text = str(q.get("text") or "")
            q_low = q_text.lower()
            if quoted and target_lower in q_low:
                best_score = 2.0
                best_item = (ex_subj, q)
                break
            item_tokens = {
                tok for tok in re.findall(r"[a-z0-9\u1200-\u137F]+", q_low)
                if len(tok) >= 3 and tok not in stop
            }
            if not item_tokens or not q_tokens:
                continue
            overlap = len(q_tokens & item_tokens)
            if overlap < 2:
                continue
            recall = overlap / max(1, len(q_tokens))
            jaccard = overlap / max(1, len(q_tokens | item_tokens))
            score = max(recall, jaccard) + subj_bonus
            if (recall >= 0.45 or jaccard >= 0.45 or overlap >= 3) and score > best_score:
                best_score = score
                best_item = (ex_subj, q)
        if best_score >= 2.0:
            break

    if not best_item:
        return None

    ex_subj, q_obj = best_item
    correct_id = str(q_obj.get("correct") or "a").strip().lower()
    correct_text = ""
    options_lines = []
    for opt in q_obj.get("options", []):
        oid = str(opt.get("id") or "").strip().lower()
        otxt = str(opt.get("text") or "").strip()
        if oid == correct_id:
            correct_text = otxt
        options_lines.append(f"• {oid.upper()}) {otxt}")

    answer_line = (
        f"{correct_id.upper()}) {correct_text}" if correct_text else correct_id.upper()
    )
    explanation = str(q_obj.get("explanation") or "").strip()
    lines = [
        f"**Curated {ex_subj} Solution:**",
        "",
        f"• **Question:** {q_obj.get('text', '')}",
        *options_lines,
        "",
        f"• **Correct Answer:** **{answer_line}**",
    ]
    if explanation:
        lines.append(f"• **Why It Is Correct:** {explanation}")
    return "\n".join(lines)


_CURATED_TOPICS: tuple[tuple[tuple[str, ...], str], ...] = (
    (
        ("mitosis", "meiosis", "cell division"),
        "**Cell Division — Mitosis vs. Meiosis:**\n\n"
        "• **Mitosis:** Produces **2 genetically identical diploid (2n) daughter cells** for growth, tissue repair, and asexual reproduction (Stages: Prophase, Metaphase, Anaphase, Telophase).\n"
        "• **Meiosis:** Produces **4 genetically unique haploid (n) gametes** (sperm/egg) through two divisions (Meiosis I & II), involving crossing-over in Prophase I for genetic variation.\n"
        "• **Exam Tip:** Remember **M**itosis = **M**ake identical cells (2n → 2n); **Me**iosis = ha**lf** chromosome number for reproduction (2n → n).",
    ),
    (
        ("dna", "rna", "replication", "transcription", "translation", "nucleic"),
        "**Nucleic Acids — DNA, RNA & Protein Synthesis:**\n\n"
        "• **DNA (Deoxyribonucleic Acid):** Double-stranded helix storing genetic instructions; bases **A–T** and **G–C**.\n"
        "• **RNA (Ribonucleic Acid):** Single-stranded molecule with Uracil (**U**) instead of Thymine (**T**); includes mRNA, tRNA, and rRNA.\n"
        "• **Central Dogma:** `DNA --(Transcription in nucleus)--> mRNA --(Translation at ribosome)--> Protein`.",
    ),
    (
        ("osmosis", "diffusion", "active transport", "tonicity", "hypertonic", "hypotonic"),
        "**Cell Transport — Diffusion, Osmosis & Active Transport:**\n\n"
        "• **Diffusion:** Passive movement of particles from **high to low concentration** (no ATP needed).\n"
        "• **Osmosis:** Diffusion of **water molecules** across a selectively permeable membrane from high water potential (hypotonic) to low water potential (hypertonic).\n"
        "• **Active Transport:** Movement **against** a concentration gradient (low → high) using **ATP energy** and carrier proteins.",
    ),
    (
        ("enzyme", "substrate", "catalyst", "active site", "denature"),
        "**Enzymes in Biology:**\n\n"
        "• **Definition:** Biological protein catalysts that speed up metabolic reactions by lowering **activation energy** without being consumed.\n"
        "• **Mechanism:** The substrate binds specifically to the enzyme's **active site** (*lock-and-key* / *induced-fit* model).\n"
        "• **Factors:** Rate increases with temperature up to the **optimum** (~37 °C in humans), after which extreme heat or pH **denatures** the active site.",
    ),
    (
        ("respiration", "atp", "glycolysis", "krebs", "aerobic", "anaerobic"),
        "**Cellular Respiration (`C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + ATP`):**\n\n"
        "• **Aerobic Respiration:** Occurs in cytoplasm (Glycolysis → 2 ATP) and **mitochondria** (Krebs Cycle + Electron Transport Chain → ~36–38 ATP total).\n"
        "• **Anaerobic Respiration (Fermentation):** Occurs without O₂, yielding **2 ATP** plus **lactic acid** (in muscles) or **ethanol + CO₂** (in yeast, e.g., fermenting *teff* batter for injera).",
    ),
    (
        ("bond", "ionic", "covalent", "metallic", "electronegativity"),
        "**Chemical Bonding:**\n\n"
        "• **Ionic Bond:** **Transfer** of valence electrons between a metal and non-metal forming oppositely charged ions (e.g., Na⁺Cl⁻). High melting point; conducts electricity when molten or dissolved.\n"
        "• **Covalent Bond:** **Sharing** of electron pairs between non-metals (e.g., H₂O, CO₂, CH₄).\n"
        "• **Metallic Bond:** Positive metal cations held together by a sea of delocalized electrons (explains conductivity and malleability).",
    ),
    (
        ("acid", "base", "alkali", "ph ", "neutralization", "buffer", "titration"),
        "**Acids, Bases & the pH Scale (0–14):**\n\n"
        "• **Acids (`pH < 7`):** Proton (H⁺) donors (Brønsted–Lowry); turn blue litmus red (e.g., HCl, H₂SO₄, citric acid).\n"
        "• **Bases (`pH > 7`):** Proton (H⁺) acceptors / OH⁻ donors; turn red litmus blue (e.g., NaOH, NH₃).\n"
        "• **Formula & Neutralization:** `pH = −log₁₀[H⁺]`; `Acid + Base → Salt + Water`.",
    ),
    (
        ("periodic table", "atom", "proton", "neutron", "electron", "isotope", "valence"),
        "**Atomic Structure & Periodic Table:**\n\n"
        "• **Subatomic Particles:** Protons (`+1`, in nucleus), Neutrons (`0`, in nucleus), Electrons (`−1`, in shells).\n"
        "• **Atomic Number (`Z`):** Number of protons (defines the element). **Mass Number (`A`):** Protons + Neutrons.\n"
        "• **Isotopes:** Atoms of the same element with equal protons (`Z`) but different neutrons (`A`).\n"
        "• **Periodic Trends:** Across a period (left → right), atomic radius decreases and electronegativity/ionization energy increase.",
    ),
    (
        ("trigonometry", "sine", "cosine", "tangent", "sin ", "cos ", "tan ", "sohcahtoa"),
        "**Right-Triangle Trigonometry (`SOH-CAH-TOA`):**\n\n"
        "• `sin θ = Opposite / Hypotenuse`\n"
        "• `cos θ = Adjacent / Hypotenuse`\n"
        "• `tan θ = Opposite / Adjacent = sin θ / cos θ`\n"
        "• **Fundamental Identity:** `sin²θ + cos²θ = 1`.",
    ),
    (
        ("derivative", "integral", "calculus", "differentiation", "chain rule", "limit"),
        "**Calculus — Derivatives & Integrals:**\n\n"
        "• **Power Rule (Derivative):** `d/dx (xⁿ) = n·xⁿ⁻¹` (measures instantaneous rate of change / slope).\n"
        "• **Chain Rule:** `d/dx [f(g(x))] = f'(g(x)) · g'(x)`.\n"
        "• **Power Rule (Integral):** `∫ xⁿ dx = xⁿ⁺¹ / (n + 1) + C` (`n ≠ −1`), finding area under a curve.",
    ),
    (
        ("logarithm", "log ", "exponential"),
        "**Logarithms & Exponents (`log_b(x) = y ⇔ bʸ = x`):**\n\n"
        "• **Product Rule:** `log_b(AB) = log_b(A) + log_b(B)`\n"
        "• **Quotient Rule:** `log_b(A/B) = log_b(A) − log_b(B)`\n"
        "• **Power Rule:** `log_b(Aᵏ) = k · log_b(A)`\n"
        "• **Base Rules:** `log_b(1) = 0` and `log_b(b) = 1`.",
    ),
    (
        ("supply", "demand", "inflation", "gdp", "fiscal", "monetary", "elasticity", "multiplier"),
        "**Economics Core Principles:**\n\n"
        "• **Law of Demand & Supply:** As price rises, quantity demanded falls (inverse) while quantity supplied rises (direct); **equilibrium** occurs where `Q_d = Q_s`.\n"
        "• **GDP (`Y = C + I + G + (X − M)`):** Total market value of final goods and services produced within a country in one year.\n"
        "• **Fiscal vs. Monetary Policy:** Fiscal uses government spending (`G`) & taxes (`T`); Monetary uses central bank interest rates & money supply to stabilize prices and inflation.",
    ),
    (
        ("rift valley", "tectonic", "agro-ecological", "climate", "gis", "raster", "vector", "population"),
        "**Geography Essentials (Ethiopian & Global Context):**\n\n"
        "• **East African Rift Valley:** A divergent plate boundary splitting Ethiopia northeast-to-southwest (Afar Triangle down through Lake Ziway, Hawassa, and Chamo).\n"
        "• **Ethiopia's Traditional Agro-Ecological Zones (by altitude):** **Bereha** (`<500 m`), **Kolla** (`500–1,500 m`), **Woina Dega** (`1,500–2,300 m` — main cereal belt), **Dega** (`2,300–3,200 m`), and **Wurch** (`>3,200 m`).\n"
        "• **GIS Models:** **Vector** uses points, lines, and polygons (boundaries/roads); **Raster** uses grid pixels (elevation/satellite imagery).",
    ),
    (
        ("sql", "database", "normalization", "1nf", "2nf", "3nf", "python", "inheritance", "algorithm", "osi"),
        "**Information Technology & Computer Science:**\n\n"
        "• **Database Normalization:** **1NF** (atomic values, no repeating groups) → **2NF** (no partial dependency on composite key) → **3NF** (no transitive non-key dependencies).\n"
        "• **SQL Filtering:** `WHERE` filters individual rows **before** grouping; `HAVING` filters grouped aggregates **after** `GROUP BY`.\n"
        "• **Python OOP:** Classes group data + methods; **inheritance** (`class Child(Parent):`) reuses and extends parent behavior.",
    ),
    (
        ("conditional", "relative clause", "inversion", "passive voice", "tense", "grammar", "simile", "metaphor"),
        "**English Grammar & Writing Skills:**\n\n"
        "• **Zero / 1st / 2nd / 3rd Conditionals:**\n"
        "  • 1st (real future): `If + Present Simple, will + V₁`\n"
        "  • 2nd (unreal present): `If + Past Simple, would + V₁`\n"
        "  • 3rd (unreal past): `If + had + V₃, would have + V₃`\n"
        "• **Active vs. Passive:** Active puts the doer first (*The student solved the problem*); Passive puts the receiver first (*The problem was solved by the student*).\n"
        "• **Defining vs. Non-Defining Relative Clauses:** Defining clauses give essential info without commas; non-defining clauses add extra info inside commas.",
    ),
    (
        ("aksum", "lalibela", "oau", "african union", "tewodros", "menelik", "wuchale", "1931 constitution"),
        "**Ethiopian & African History:**\n\n"
        "• **Aksumite Kingdom:** Ancient Red Sea trade empire (Adulis port, Ge'ez script, King Ezana, obelisks/stelae).\n"
        "• **Lalibela (12th–13th c.):** Famous rock-hewn monolithic churches built under King Gebre Mesqel Lalibela (Zagwe dynasty).\n"
        "• **Battle of Adwa (1896):** Emperor Menelik II & Empress Taytu defeated Italy after the Treaty of Wuchale dispute, safeguarding independence.\n"
        "• **OAU / AU:** Organization of African Unity founded in **Addis Ababa in May 1963** (succeeded by the African Union in 2002).",
    ),
)


def search_general_knowledge(query: str) -> Optional[str]:
    """Match common Grades 8–12 academic concepts across all curriculum subjects."""
    q = f" {(query or '').lower()} "
    if len(q.strip()) < 3:
        return None
    for keywords, answer in _CURATED_TOPICS:
        if any(kw in q for kw in keywords):
            return answer
    return None
