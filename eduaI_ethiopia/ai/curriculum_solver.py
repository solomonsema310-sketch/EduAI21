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


def _solve_physics_or_geometry(query: str) -> Optional[str]:
    q = query.lower()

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
            if overlap < 3:
                continue
            ratio = overlap / max(len(q_tokens), len(item_tokens))
            score = ratio + subj_bonus
            if ratio >= 0.55 and score > best_score:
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
