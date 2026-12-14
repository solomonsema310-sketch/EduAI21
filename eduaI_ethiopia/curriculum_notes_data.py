# -*- coding: utf-8 -*-
"""
Structured, curriculum-aligned study notes for EduAI Ethiopia (Grades 8–12).

Each lesson entry contains:
- overview: clear introduction & curriculum context
- key_concepts: bulleted core principles
- definitions: key terms with bilingual Amharic (Ge'ez) equivalents where helpful
- formulas_or_rules: formula/rule callout boxes using clean Unicode notation
- examples: step-by-step worked examples with final answers
- summary: concise recap paragraph
- takeaways: exam-focused bullet points
"""

from __future__ import annotations

from typing import Any


def _note(
    overview: str,
    key_concepts: list[str],
    definitions: list[dict[str, str]],
    formulas_or_rules: list[dict[str, str]],
    examples: list[dict[str, Any]],
    summary: str,
    takeaways: list[str],
) -> dict[str, Any]:
    return {
        "overview": overview,
        "key_concepts": key_concepts,
        "definitions": definitions,
        "formulas_or_rules": formulas_or_rules,
        "examples": examples,
        "summary": summary,
        "takeaways": takeaways,
    }


# Topic notes keyed by normalized lesson title (lowercase).
# Every seeded curriculum lesson maps cleanly to a rich, structured note entry.
LESSON_NOTES_CATALOG: dict[str, dict[str, Any]] = {
    # =========================================================================
    # GRADE 8 – GRADE 12 MATHEMATICS
    # =========================================================================
    "rational numbers and operations": _note(
        overview=(
            "Rational numbers form the backbone of Grade 8 arithmetic and algebra. "
            "In this lesson, you learn how fractions, terminating decimals, repeating decimals, and integers "
            "fit into the rational number system ℚ and how to perform exact operations using common denominators."
        ),
        key_concepts=[
            "A rational number can always be written as a ratio a/b of two integers a and b with b ≠ 0.",
            "Every integer n is rational because n = n/1; every terminating or repeating decimal is also rational.",
            "To add or subtract fractions with unlike denominators, convert both to equivalent fractions over their Least Common Multiple (LCM).",
            "To divide by a non-zero rational number c/d, multiply by its multiplicative inverse (reciprocal) d/c.",
        ],
        definitions=[
            {
                "term": "Rational Number",
                "amharic": "ንጽጽራዊ ቁጥር",
                "definition": "Any number expressible as a/b where a, b ∈ ℤ and b ≠ 0.",
            },
            {
                "term": "Reciprocal (Multiplicative Inverse)",
                "amharic": "ተገልባጭ ብዜት",
                "definition": "For any non-zero a/b, its reciprocal is b/a because (a/b) × (b/a) = 1.",
            },
            {
                "term": "Least Common Denominator (LCD)",
                "amharic": "አነስተኛ የጋራ መካፈያ",
                "definition": "The smallest positive integer divisible by each denominator in a sum or difference.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Addition & Subtraction",
                "expression": "a/b ± c/d = (ad ± bc) / bd   (b ≠ 0, d ≠ 0)",
                "note": "Prefer the LCD of b and d to keep numbers smaller before simplifying.",
            },
            {
                "title": "Multiplication & Division",
                "expression": "(a/b) × (c/d) = (ac) / (bd)   |   (a/b) ÷ (c/d) = (a/b) × (d/c)",
                "note": "Always simplify common factors across numerators and denominators before multiplying.",
            },
        ],
        examples=[
            {
                "title": "Worked Example 1: Unlike Denominators",
                "problem": "Evaluate (3/4) − (2/5) + (1/2).",
                "steps": [
                    "Find the LCD of 4, 5, and 2: LCM(4, 5, 2) = 20.",
                    "Convert each term: 3/4 = 15/20, 2/5 = 8/20, and 1/2 = 10/20.",
                    "Combine numerators left to right: (15 − 8 + 10) / 20 = 17/20.",
                ],
                "answer": "17/20",
            },
            {
                "title": "Worked Example 2: Dividing Mixed Fractions",
                "problem": "Compute (−2 1/3) ÷ (7/6).",
                "steps": [
                    "Rewrite −2 1/3 as an improper fraction: −7/3.",
                    "Multiply by the reciprocal of 7/6, which is 6/7: (−7/3) × (6/7).",
                    "Cancel 7 with 7 and simplify 6/3 = 2, keeping the negative sign.",
                ],
                "answer": "−2",
            },
        ],
        summary=(
            "Rational numbers unify integers, fractions, and repeating decimals under four consistent arithmetic rules. "
            "Using the LCD for addition/subtraction and reciprocals for division keeps every calculation exact."
        ),
        takeaways=[
            "Denominator can never be zero (division by 0 is undefined).",
            "Negative × Negative = Positive; Negative ÷ Positive = Negative.",
            "Always reduce final fractional answers to lowest terms using the GCD.",
        ],
    ),
    "linear equations in one variable": _note(
        overview=(
            "Linear equations model constant-rate situations in science, budgeting, and geometry. "
            "Solving them cleanly relies on maintaining balance by applying identical inverse operations to both sides."
        ),
        key_concepts=[
            "Standard form in one variable is ax + b = c where a ≠ 0 and x has exponent 1.",
            "Adding, subtracting, multiplying, or dividing both sides by the same non-zero number preserves equality.",
            "Clear fractions first by multiplying every term by the LCD of all denominators.",
            "Always verify your solution by substituting x back into the original equation.",
        ],
        definitions=[
            {
                "term": "Linear Equation",
                "amharic": "ቀጥተኛ እኩልዮሽ",
                "definition": "An algebraic equation of degree 1 whose graph is a straight line.",
            },
            {
                "term": "Solution Set",
                "amharic": "የመፍትሄ ስብስብ",
                "definition": "All values of the variable that make the left-hand side equal the right-hand side.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "General One-Variable Solution",
                "expression": "ax + b = c  ⇒  ax = c − b  ⇒  x = (c − b) / a   (a ≠ 0)",
                "note": "Undo addition/subtraction before undoing multiplication/division.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Multi-Step Linear Equation",
                "problem": "Solve 5(x − 2) = 2x + 8.",
                "steps": [
                    "Expand the brackets on the left side: 5x − 10 = 2x + 8.",
                    "Subtract 2x from both sides: 3x − 10 = 8.",
                    "Add 10 to both sides: 3x = 18.",
                    "Divide both sides by 3: x = 6. Check: 5(6 − 2) = 20 and 2(6) + 8 = 20 ✓.",
                ],
                "answer": "x = 6",
            }
        ],
        summary=(
            "Solving linear equations systematically—expand, combine like terms, isolate the variable, and check—prevents sign errors."
        ),
        takeaways=[
            "Expand parentheses carefully using the distributive property a(b + c) = ab + ac.",
            "Keep variable terms on one side and constants on the other.",
            "Verify every answer in the original equation before finalizing.",
        ],
    ),
    "plane geometry: angles and triangles": _note(
        overview=(
            "Plane geometry explores relationships between lines, angles, and triangles—essential for Grade 8 Ministry examinations and engineering reasoning."
        ),
        key_concepts=[
            "The sum of the three interior angles of any Euclidean triangle is always 180°.",
            "An exterior angle of a triangle equals the sum of the two opposite (remote) interior angles.",
            "Triangles are classified by sides (equilateral, isosceles, scalene) and by angles (acute, right, obtuse).",
            "In an isosceles triangle, the angles opposite the two equal sides are equal.",
        ],
        definitions=[
            {
                "term": "Supplementary Angles",
                "amharic": "ተሟይ ማዕዘናት (180°)",
                "definition": "Two angles whose measures add up to 180° (e.g., a linear pair on a straight line).",
            },
            {
                "term": "Equilateral Triangle",
                "amharic": "እኩል ጎን ሦስት ማዕዘን",
                "definition": "A triangle with three equal sides and three 60° interior angles.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Triangle Angle Sum & Exterior Angle Theorems",
                "expression": "α + β + γ = 180°   |   Exterior θ = α + β",
                "note": "Triangle inequality rule: sum of any two side lengths > third side length.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Finding Unknown Triangle Angles",
                "problem": "In △ABC, ∠A = 2x°, ∠B = (3x − 10)°, and ∠C = 40°. Find x and ∠B.",
                "steps": [
                    "Set the sum of interior angles equal to 180°: 2x + (3x − 10) + 40 = 180.",
                    "Combine like terms: 5x + 30 = 180 ⇒ 5x = 150 ⇒ x = 30.",
                    "Calculate ∠B = 3(30) − 10 = 80°. Check: 60° + 80° + 40° = 180° ✓.",
                ],
                "answer": "x = 30, ∠B = 80°",
            }
        ],
        summary=(
            "Angle-sum and exterior-angle theorems turn geometric diagrams into clean linear equations."
        ),
        takeaways=[
            "Interior angles of any triangle sum to 180°; quadrilateral interior angles sum to 360°.",
            "Base angles of an isosceles triangle are congruent.",
            "Always verify geometric constraints (all angles > 0°).",
        ],
    ),
    "data handling and basic statistics": _note(
        overview=(
            "Statistics helps summarize raw observations from surveys, exam scores, and scientific measurements into single representative values."
        ),
        key_concepts=[
            "Arithmetic mean (x̄) sums all observations and divides by the total count n.",
            "Median is the middle data value after sorting observations in ascending or descending order.",
            "Mode is the value appearing with the highest frequency; data sets can be unimodal, bimodal, or have no mode.",
            "Range (Max − Min) provides a quick measure of data spread.",
        ],
        definitions=[
            {
                "term": "Arithmetic Mean",
                "amharic": "አማካይ ዋጋ",
                "definition": "Sum of all data entries divided by the number of entries: x̄ = (Σx) / n.",
            },
            {
                "term": "Median",
                "amharic": "መካከለኛ ዋጋ",
                "definition": "The middle entry of an ordered list (or average of the two middle entries when n is even).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Measures of Central Tendency & Spread",
                "expression": "Mean = (x₁ + x₂ + … + xₙ) / n   |   Range = x_max − x_min",
                "note": "Always sort the data in ascending order before finding the median!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Mean, Median, and Mode",
                "problem": "Find the mean, median, and mode of quiz scores: 14, 18, 12, 18, 20, 14, 16.",
                "steps": [
                    "Sort the scores: 12, 14, 14, 16, 18, 18, 20 (n = 7).",
                    "Mean = (12 + 14 + 14 + 16 + 18 + 18 + 20) / 7 = 112 / 7 = 16.",
                    "Median = 4th value = 16. Mode = 14 and 18 (bimodal, each appears twice).",
                ],
                "answer": "Mean = 16, Median = 16, Modes = 14 & 18",
            }
        ],
        summary=(
            "Choosing between mean, median, and mode depends on outliers: the median resists extreme scores better than the mean."
        ),
        takeaways=[
            "Sort values before computing the median.",
            "When n is even, average the two middle positions (n/2 and n/2 + 1).",
            "Outliers pull the mean strongly toward the extreme tail.",
        ],
    ),
    "introduction to algebraic expressions": _note(
        overview=(
            "Algebra generalizes arithmetic using symbols (variables) to represent unknown or changing quantities across physics, finance, and mathematics."
        ),
        key_concepts=[
            "An algebraic expression combines numbers, variables, and operations without an equals sign.",
            "Like terms share the exact same variables raised to the exact same exponents and can be combined.",
            "The distributive law a(b + c) = ab + ac expands products cleanly.",
        ],
        definitions=[
            {
                "term": "Variable & Coefficient",
                "amharic": "ተለዋዋጭ እና አባዥ",
                "definition": "A variable is a letter representing a number; its numerical multiplier is the coefficient.",
            },
            {
                "term": "Like Terms",
                "amharic": "ተመሳሳይ ቃላት",
                "definition": "Terms having identical variable parts, such as 4x²y and −7x²y.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Distributive & Commutative Identities",
                "expression": "a(b + c) = ab + ac   |   a(b − c) = ab − ac",
                "note": "Pay special attention to negative signs in front of parentheses: −(x − 3) = −x + 3.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Simplifying Expressions",
                "problem": "Simplify 3(2x − 5) − 2(x − 4).",
                "steps": [
                    "Distribute 3 across (2x − 5): 6x − 15.",
                    "Distribute −2 across (x − 4): −2x + 8.",
                    "Combine like terms: (6x − 2x) + (−15 + 8) = 4x − 7.",
                ],
                "answer": "4x − 7",
            }
        ],
        summary=(
            "Simplifying expressions reduces complexity while keeping values identical for every input."
        ),
        takeaways=[
            "Only combine like terms (never merge 3x and 3x²).",
            "Distribute negative multipliers carefully to every term inside brackets.",
        ],
    ),
    "solving linear equations": _note(
        overview=(
            "Building on Grade 8 balance techniques, Grade 9 linear equations introduce fractional coefficients, parameters, and word-problem modeling."
        ),
        key_concepts=[
            "Clear fractional denominators immediately by multiplying every term on both sides by the LCD.",
            "Equations can have a unique solution, infinitely many solutions (identity, 0 = 0), or no solution (contradiction, e.g., 2 = 5).",
        ],
        definitions=[
            {
                "term": "Identity",
                "amharic": "ማንነት እኩልዮሽ",
                "definition": "An equation satisfied by all real numbers (reduces to 0 = 0).",
            },
            {
                "term": "Contradiction",
                "amharic": "ተቃራኒ እኩልዮሽ",
                "definition": "An equation with empty solution set ∅ (reduces to a false statement like 3 = 7).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Fraction Clearing Strategy",
                "expression": "Multiply all terms by LCD(denominators) before collecting variable terms.",
                "note": "Remember to multiply integer terms too, not just the fractions!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Fractional Linear Equation",
                "problem": "Solve (x + 1)/3 − (x − 2)/4 = 2.",
                "steps": [
                    "Multiply every term by LCD(3, 4) = 12: 4(x + 1) − 3(x − 2) = 24.",
                    "Expand carefully: 4x + 4 − 3x + 6 = 24.",
                    "Simplify: x + 10 = 24 ⇒ x = 14.",
                ],
                "answer": "x = 14",
            }
        ],
        summary=(
            "Clearing denominators and checking for special cases (identities vs. no-solution equations) guarantees full accuracy on exams."
        ),
        takeaways=[
            "Always wrap numerators in parentheses when clearing fractions.",
            "Multiply constant terms on the right-hand side by the LCD as well.",
        ],
    ),
    "inequalities and number lines": _note(
        overview=(
            "Linear inequalities describe constraints and ranges (<, >, ≤, ≥) and appear frequently in Ethiopian national examinations and optimization."
        ),
        key_concepts=[
            "Adding or subtracting the same value preserves inequality direction.",
            "Multiplying or dividing both sides by a NEGATIVE number reverses the inequality sign.",
            "Open circles (○) on a number line denote strict inequalities (<, >); filled circles (●) denote inclusive inequalities (≤, ≥).",
        ],
        definitions=[
            {
                "term": "Compound Inequality",
                "amharic": "ድርብ አለመመጣጠን",
                "definition": "Two inequalities combined with AND (intersection) or OR (union), e.g., −2 ≤ x < 5.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Sign Reversal Rule",
                "expression": "If a < b and c < 0, then ac > bc   and   a/c > b/c.",
                "note": "Flipping the inequality sign when dividing by a negative is the #1 exam check!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Inequality with Negative Coefficient",
                "problem": "Solve −3x + 7 ≥ 16 and write the solution interval.",
                "steps": [
                    "Subtract 7 from both sides: −3x ≥ 9.",
                    "Divide both sides by −3 and REVERSE ≥ to ≤: x ≤ −3.",
                ],
                "answer": "x ≤ −3, interval (−∞, −3]",
            }
        ],
        summary=(
            "Inequalities obey all linear balancing steps except one vital rule: multiplying or dividing by a negative flips the inequality symbol."
        ),
        takeaways=[
            "Flip < ↔ > and ≤ ↔ ≥ whenever multiplying/dividing by a negative number.",
            "Use brackets [ ] for ≤, ≥ and parentheses ( ) for <, > and ±∞.",
        ],
    ),
    "sets, subsets and venn diagrams": _note(
        overview=(
            "Set theory provides a universal language for organizing collections, logic, and probability across Grade 9–12 Mathematics."
        ),
        key_concepts=[
            "Union (A ∪ B) includes elements in A, in B, or in both.",
            "Intersection (A ∩ B) includes only elements common to both A and B.",
            "Complement (A′) includes elements in the universal set U that are not in A.",
            "A set with n elements has exactly 2ⁿ subsets (and 2ⁿ − 1 proper subsets).",
        ],
        definitions=[
            {
                "term": "Disjoint Sets",
                "amharic": "የማይገናኙ ስብስቦች",
                "definition": "Two sets whose intersection is empty: A ∩ B = ∅.",
            },
            {
                "term": "Cardinality n(A)",
                "amharic": "የስብስብ አባላት ብዛት",
                "definition": "The number of distinct elements belonging to set A.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Inclusion–Exclusion & Subset Count",
                "expression": "n(A ∪ B) = n(A) + n(B) − n(A ∩ B)   |   Subsets = 2ⁿ",
                "note": "De Morgan's Laws: (A ∪ B)′ = A′ ∩ B′ and (A ∩ B)′ = A′ ∪ B′.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Venn Diagram Survey",
                "problem": "Out of 50 students, 30 study Physics (P), 25 study Chemistry (C), and 10 study both. How many study neither?",
                "steps": [
                    "Compute n(P ∪ C) = 30 + 25 − 10 = 45 students studying at least one.",
                    "Subtract from total universal set n(U) = 50: neither = 50 − 45 = 5.",
                ],
                "answer": "5 students",
            }
        ],
        summary=(
            "Venn diagrams and the inclusion-exclusion formula prevent double-counting overlapping groups."
        ),
        takeaways=[
            "Always subtract n(A ∩ B) once when finding n(A ∪ B).",
            "Total subsets of an n-element set is 2ⁿ.",
        ],
    ),
    "real number system and radicals": _note(
        overview=(
            "Real numbers ℝ unite rational numbers ℚ and irrational numbers ℚ′ so every point on the continuous number line is represented."
        ),
        key_concepts=[
            "Irrational numbers (such as √2, √3, π) have non-terminating, non-repeating decimal expansions.",
            "Product and quotient laws simplify radicals by extracting perfect square factors.",
            "Rationalizing the denominator removes square roots from denominators using conjugates.",
        ],
        definitions=[
            {
                "term": "Conjugate Pair",
                "amharic": "ተጣማሪ ራዲካል",
                "definition": "Expressions (a + √b) and (a − √b) whose product a² − b eliminates the radical.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Laws of Radicals (a ≥ 0, b > 0)",
                "expression": "√(ab) = √a · √b   |   √(a/b) = √a / √b   |   (a + √b)(a − √b) = a² − b",
                "note": "Warning: √(a + b) ≠ √a + √b in general!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Simplify & Rationalize",
                "problem": "Simplify √50 + √18 and rationalize 6 / (√5 − √2).",
                "steps": [
                    "√50 + √18 = √(25×2) + √(9×2) = 5√2 + 3√2 = 8√2.",
                    "Multiply numerator & denominator by conjugate (√5 + √2): 6(√5 + √2) / (5 − 2) = 2(√5 + √2).",
                ],
                "answer": "8√2 and 2√5 + 2√2",
            }
        ],
        summary=(
            "Factoring out largest perfect squares and multiplying by conjugates keeps radical expressions in simplest exact form."
        ),
        takeaways=[
            "Only like radicals (same radicand and index) can be added directly.",
            "Use (a − √b)(a + √b) = a² − b to rationalize binomial denominators.",
        ],
    ),
    "quadratic equations and factoring": _note(
        overview=(
            "Quadratic equations model parabolic trajectories, area optimization, and equilibrium problems in Grade 9–10 Mathematics."
        ),
        key_concepts=[
            "Standard quadratic form is ax² + bx + c = 0 where a ≠ 0.",
            "The discriminant Δ = b² − 4ac reveals whether there are 2 distinct real roots (Δ > 0), 1 repeated root (Δ = 0), or no real roots (Δ < 0).",
            "Roots satisfy Vieta's relations: r₁ + r₂ = −b/a and r₁ · r₂ = c/a.",
        ],
        definitions=[
            {
                "term": "Discriminant (Δ)",
                "amharic": "መለያ (ዲስክሪሚናንት)",
                "definition": "The value Δ = b² − 4ac inside the square root of the quadratic formula.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Quadratic Formula & Vieta's Formulas",
                "expression": "x = (−b ± √(b² − 4ac)) / (2a)   |   r₁ + r₂ = −b/a,  r₁r₂ = c/a",
                "note": "Check factoring first when a, b, c are small integers; otherwise use the quadratic formula.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Factoring & Formula",
                "problem": "Solve 2x² − 5x − 3 = 0.",
                "steps": [
                    "Find two numbers multiplying to ac = −6 and summing to b = −5: −6 and +1.",
                    "Rewrite and factor by grouping: 2x² − 6x + x − 3 = 2x(x − 3) + 1(x − 3) = (2x + 1)(x − 3) = 0.",
                    "Set each factor to 0: x = −1/2 or x = 3.",
                ],
                "answer": "x = −1/2, 3",
            }
        ],
        summary=(
            "Factoring is fastest when roots are rational, while Δ = b² − 4ac and the quadratic formula solve every quadratic case."
        ),
        takeaways=[
            "Δ > 0 ⇒ 2 real roots; Δ = 0 ⇒ 1 double root; Δ < 0 ⇒ no real roots.",
            "Always move all terms to one side (= 0) before reading a, b, c.",
        ],
    ),
    "relations and functions": _note(
        overview=(
            "Functions establish predictable input-output mappings across algebra, calculus, and physics."
        ),
        key_concepts=[
            "A relation R from set A to set B is a set of ordered pairs (x, y) ∈ A × B.",
            "A function f: A → B assigns each domain input x to ONE unique output f(x).",
            "On a Cartesian graph, a curve represents a function if and only if every vertical line intersects it at most once.",
        ],
        definitions=[
            {
                "term": "Domain & Range",
                "amharic": "ግብዓት (Domain) እና ውጤት (Range)",
                "definition": "Domain is the set of valid inputs x; range is the set of actual outputs y = f(x).",
            },
            {
                "term": "One-to-One Function",
                "amharic": "አንድ-ለአንድ ተግባር",
                "definition": "A function where distinct inputs produce distinct outputs (f(x₁) = f(x₂) ⇒ x₁ = x₂), meaning an inverse f⁻¹ exists.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Domain Restrictions in ℝ",
                "expression": "Denominator ≠ 0   |   Even-root radicand ≥ 0",
                "note": "To find inverse f⁻¹(x), swap x and y in y = f(x) and solve for y.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Domain & Inverse",
                "problem": "Find the domain and inverse of f(x) = (2x + 3) / (x − 4).",
                "steps": [
                    "Denominator x − 4 ≠ 0 ⇒ Domain = {x ∈ ℝ : x ≠ 4}.",
                    "Set y = (2x + 3)/(x − 4) and swap x, y: x = (2y + 3)/(y − 4).",
                    "Solve for y: xy − 4x = 2y + 3 ⇒ y(x − 2) = 4x + 3 ⇒ f⁻¹(x) = (4x + 3)/(x − 2).",
                ],
                "answer": "Domain: ℝ \\ {4}; f⁻¹(x) = (4x + 3)/(x − 2)",
            }
        ],
        summary=(
            "Check denominator and square-root restrictions first when finding a function's domain."
        ),
        takeaways=[
            "Each x maps to at most one y (Vertical Line Test).",
            "A function has an inverse function only if it passes the Horizontal Line Test (one-to-one).",
        ],
    ),
    "polynomial and quadratic functions": _note(
        overview=(
            "Polynomial functions extend quadratics to higher degrees and power curves used in modeling growth, area, and physics."
        ),
        key_concepts=[
            "Vertex form f(x) = a(x − h)² + k immediately gives vertex (h, k) and axis of symmetry x = h.",
            "End behavior of a polynomial depends on its degree n and leading coefficient aₙ.",
            "Every polynomial of degree n has at most n real zeros (x-intercepts).",
        ],
        definitions=[
            {
                "term": "Vertex of a Parabola",
                "amharic": "የፓራቦላ ጫፍ",
                "definition": "The minimum point (if a > 0) or maximum point (if a < 0) at x = −b / (2a).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Vertex & Turning Point",
                "expression": "h = −b / (2a)   |   k = f(h) = c − b² / (4a)",
                "note": "If a > 0 the parabola opens upward (minimum k); if a < 0 it opens downward (maximum k).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Maximum Height Problem",
                "problem": "Find the vertex and maximum value of f(x) = −2x² + 8x + 5.",
                "steps": [
                    "Compute h = −b / (2a) = −8 / (2 × −2) = 2.",
                    "Compute k = f(2) = −2(4) + 8(2) + 5 = −8 + 16 + 5 = 13.",
                    "Since a = −2 < 0, the parabola opens downward with maximum 13 at x = 2.",
                ],
                "answer": "Vertex (2, 13), maximum value = 13",
            }
        ],
        summary=(
            "Finding the vertex (−b/2a, f(−b/2a)) unlocks quadratic optimization problems cleanly."
        ),
        takeaways=[
            "Axis of symmetry is the vertical line x = −b / (2a).",
            "Zeros of P(x) correspond directly to linear factors (x − r).",
        ],
    ),
    "polynomial functions and remainder theorem": _note(
        overview=(
            "The Remainder and Factor Theorems allow fast evaluation and factorization of higher-degree polynomials without full long division."
        ),
        key_concepts=[
            "Remainder Theorem: dividing polynomial P(x) by (x − c) leaves remainder r = P(c).",
            "Factor Theorem: (x − c) is a factor of P(x) if and only if P(c) = 0.",
            "Rational Root Theorem tests candidate roots ±(factor of constant a₀)/(factor of leading aₙ).",
        ],
        definitions=[
            {
                "term": "Zero (Root) of P(x)",
                "amharic": "የፖሊኖሚያል ዜሮ",
                "definition": "A value c satisfying P(c) = 0; visually an x-intercept on the graph.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Division Algorithm & Remainder Theorem",
                "expression": "P(x) = (x − c)Q(x) + P(c)   |   (x − c) | P(x) ⇔ P(c) = 0",
                "note": "For divisor (x + c), evaluate P(−c)!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Applying the Remainder Theorem",
                "problem": "Find k if P(x) = x³ − 2x² + kx − 6 has a remainder of 4 when divided by (x − 2).",
                "steps": [
                    "By the Remainder Theorem, remainder equals P(2) = 4.",
                    "Substitute x = 2: (2)³ − 2(2)² + 2k − 6 = 8 − 8 + 2k − 6 = 2k − 6.",
                    "Set 2k − 6 = 4 ⇒ 2k = 10 ⇒ k = 5.",
                ],
                "answer": "k = 5",
            }
        ],
        summary=(
            "Evaluating P(c) immediately yields remainders and tests whether (x − c) divides P(x) evenly."
        ),
        takeaways=[
            "Check sign carefully: dividing by (x − c) evaluates at +c; dividing by (x + c) evaluates at −c.",
            "Always combine Factor Theorem with synthetic or long division to factor cubics completely.",
        ],
    ),
    "exponential and logarithmic functions": _note(
        overview=(
            "Exponentials and logarithms model compound interest, population growth, radioactive half-life, and pH scales in chemistry."
        ),
        key_concepts=[
            "Exponential function f(x) = bˣ (b > 0, b ≠ 1) has domain ℝ and range (0, ∞).",
            "Logarithm y = log_b(x) is the inverse of x = bʸ, defined only for positive arguments x > 0.",
            "Change-of-base formula converts any base b into base 10 or natural base e.",
        ],
        definitions=[
            {
                "term": "Logarithm",
                "amharic": "ሎጋሪዝም",
                "definition": "The exponent to which base b must be raised to produce a given number: log_b(bˣ) = x.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Core Laws of Logarithms (M, N > 0)",
                "expression": "log_b(MN) = log_b(M) + log_b(N)   |   log_b(M/N) = log_b(M) − log_b(N)   |   log_b(Mᵖ) = p·log_b(M)",
                "note": "Base identities: log_b(1) = 0 and log_b(b) = 1. Logarithms of 0 or negative numbers are undefined in ℝ.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Solving a Logarithmic Equation",
                "problem": "Solve log₂(x) + log₂(x − 2) = 3.",
                "steps": [
                    "Combine logs via product rule: log₂(x(x − 2)) = 3 (domain requires x > 2).",
                    "Convert to exponential form: x(x − 2) = 2³ = 8 ⇒ x² − 2x − 8 = 0.",
                    "Factor: (x − 4)(x + 2) = 0 ⇒ x = 4 or x = −2. Reject x = −2 since x > 2.",
                ],
                "answer": "x = 4",
            }
        ],
        summary=(
            "Always check domain restrictions (argument > 0) after solving logarithmic equations."
        ),
        takeaways=[
            "Exponential graphs always pass through (0, 1); log graphs always pass through (1, 0).",
            "Never accept extraneous negative roots inside a logarithm.",
        ],
    ),
    "trigonometric functions and right triangles": _note(
        overview=(
            "Trigonometry connects angles to triangle side ratios and periodic wave phenomena in physics and surveying."
        ),
        key_concepts=[
            "In a right triangle, sin θ = opp/hyp, cos θ = adj/hyp, and tan θ = opp/adj.",
            "Special angles (30°, 45°, 60°) have exact surd values frequently tested without calculators.",
            "Co-function identities link sine and cosine of complementary angles: sin(90° − θ) = cos θ.",
        ],
        definitions=[
            {
                "term": "Radian",
                "amharic": "ራዲያን",
                "definition": "Angle subtended at a circle's center by an arc equal in length to the radius (π rad = 180°).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Pythagorean & Quotient Identities",
                "expression": "sin²θ + cos²θ = 1   |   tan θ = sin θ / cos θ   |   1 + tan²θ = sec²θ",
                "note": "Exact values: sin 30° = 1/2, sin 45° = √2/2, sin 60° = √3/2.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Finding Exact Trig Ratios",
                "problem": "If sin θ = 5/13 and θ is acute (0° < θ < 90°), find cos θ and tan θ.",
                "steps": [
                    "Use sin²θ + cos²θ = 1: cos²θ = 1 − (5/13)² = 1 − 25/169 = 144/169.",
                    "Since θ is acute, cos θ > 0 ⇒ cos θ = 12/13.",
                    "Compute tan θ = sin θ / cos θ = (5/13) ÷ (12/13) = 5/12.",
                ],
                "answer": "cos θ = 12/13, tan θ = 5/12",
            }
        ],
        summary=(
            "SOH–CAH–TOA combined with sin²θ + cos²θ = 1 resolves every right-triangle problem."
        ),
        takeaways=[
            "Convert degrees ↔ radians using θ_rad = θ_deg × (π / 180°).",
            "Remember CAST rule for signs by quadrant: All, Sin, Tan, Cos positive.",
        ],
    ),
    "matrices and determinants": _note(
        overview=(
            "Matrices organize linear data and solve systems of simultaneous equations in Grade 11 Mathematics and computer science."
        ),
        key_concepts=[
            "Matrix addition requires identical dimensions (m × n); matrix multiplication A(m × p) × B(p × n) yields an (m × n) matrix.",
            "Matrix multiplication is NOT generally commutative (AB ≠ BA).",
            "A square matrix A is invertible if and only if its determinant det(A) ≠ 0.",
        ],
        definitions=[
            {
                "term": "Determinant (det A)",
                "amharic": "ዲተርሚናንት",
                "definition": "A scalar value measuring scaling factor and invertibility of a square matrix.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "2×2 Determinant & Inverse",
                "expression": "det([a, b; c, d]) = ad − bc   |   A⁻¹ = (1 / (ad − bc)) · [d, −b; −c, a]",
                "note": "Swap main diagonal entries (a ↔ d) and negate off-diagonal entries (−b, −c).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Inverse of a 2×2 Matrix",
                "problem": "Find the inverse of A = [[4, 3], [2, 2]].",
                "steps": [
                    "Calculate det(A) = (4)(2) − (3)(2) = 8 − 6 = 2 ≠ 0.",
                    "Form adjugate [[2, −3], [−2, 4]] and divide each entry by 2.",
                ],
                "answer": "A⁻¹ = [[1, −1.5], [−1, 2]]",
            }
        ],
        summary=(
            "Always check det(A) ≠ 0 before computing A⁻¹ or solving AX = B."
        ),
        takeaways=[
            "Singular matrices have det(A) = 0 and no inverse.",
            "Check A · A⁻¹ = I to confirm your inverse.",
        ],
    ),
    "vectors in two and three dimensions": _note(
        overview=(
            "Vectors represent quantities possessing both magnitude and direction across 2D geometry, 3D space, and mechanics."
        ),
        key_concepts=[
            "A 3D vector v = ⟨x, y, z⟩ = xi + yj + zk uses orthonormal unit vectors i, j, k.",
            "Dot product u · v yields a scalar and checks perpendicularity.",
            "Unit vector û in the direction of v scales v by 1 / ‖v‖.",
        ],
        definitions=[
            {
                "term": "Orthogonal Vectors",
                "amharic": "ቀጥተኛ (90°) ቬክተሮች",
                "definition": "Two vectors meeting at 90°, characterized by u · v = 0.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Magnitude & Dot Product",
                "expression": "‖v‖ = √(x² + y² + z²)   |   u · v = u₁v₁ + u₂v₂ + u₃v₃ = ‖u‖‖v‖cos θ",
                "note": "cos θ = (u · v) / (‖u‖‖v‖) gives the exact angle between two vectors.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Dot Product & Angle Check",
                "problem": "Test whether u = ⟨2, −3, 1⟩ and v = ⟨4, 2, −2⟩ are orthogonal.",
                "steps": [
                    "Compute u · v = (2)(4) + (−3)(2) + (1)(−2) = 8 − 6 − 2 = 0.",
                    "Because u · v = 0 and neither vector is zero, θ = 90°.",
                ],
                "answer": "Yes, u and v are orthogonal (perpendicular).",
            }
        ],
        summary=(
            "Dot products make angle calculation and perpendicularity checks algebraic and exact."
        ),
        takeaways=[
            "Dot product produces a scalar; cross product (in 3D) produces an orthogonal vector.",
            "Unit vector û = v / ‖v‖ always has length 1.",
        ],
    ),
    "vectors in three dimensions": _note(
        overview=(
            "Three-dimensional vector geometry extends dot products with the cross product u × v for torque, magnetic forces, and plane normals."
        ),
        key_concepts=[
            "Standard basis vectors satisfy i × j = k, j × k = i, k × i = j.",
            "Cross product magnitude ‖u × v‖ equals the area of the parallelogram spanned by u and v.",
            "u × v is perpendicular to both u and v (Right-Hand Rule) and anti-commutative: u × v = −(v × u).",
        ],
        definitions=[
            {
                "term": "Cross Product (Vector Product)",
                "amharic": "መስቀለኛ የቬክተር ብዜት",
                "definition": "A vector orthogonal to the plane of two 3D vectors with magnitude ‖u‖‖v‖sin θ.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "3D Cross Product Determinant & Area",
                "expression": "u × v = ⟨u₂v₃ − u₃v₂, u₃v₁ − u₁v₃, u₁v₂ − u₂v₁⟩   |   Area = ‖u × v‖",
                "note": "Parallel vectors have u × v = 0 (since sin 0° = 0).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Area via Cross Product",
                "problem": "Find u × v for u = ⟨1, 0, 2⟩ and v = ⟨0, 3, 1⟩.",
                "steps": [
                    "x-component: (0)(1) − (2)(3) = −6.",
                    "y-component: (2)(0) − (1)(1) = −1.",
                    "z-component: (1)(3) − (0)(0) = 3.",
                ],
                "answer": "u × v = ⟨−6, −1, 3⟩ (parallelogram area √46)",
            }
        ],
        summary=(
            "Cross products compute surface normals and areas in 3D space."
        ),
        takeaways=[
            "u × v = 0 iff u and v are parallel.",
            "Triangle area = ½ ‖u × v‖.",
        ],
    ),
    "sequences and series": _note(
        overview=(
            "Sequences model discrete step-by-step patterns (savings, population growth, amortizations) central to Grade 11–12 Mathematics."
        ),
        key_concepts=[
            "An Arithmetic Progression (AP) adds a constant common difference d each step.",
            "A Geometric Progression (GP) multiplies by a constant common ratio r each step.",
            "An infinite geometric series converges to a finite sum if and only if |r| < 1.",
        ],
        definitions=[
            {
                "term": "Common Difference (d) & Ratio (r)",
                "amharic": "የጋራ ልዩነት እና የጋራ ጥምርታ",
                "definition": "d = aₙ₊₁ − aₙ for arithmetic sequences; r = aₙ₊₁ / aₙ for geometric sequences.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Arithmetic & Geometric Series Formulas",
                "expression": "AP: aₙ = a₁ + (n−1)d,  Sₙ = (n/2)(a₁ + aₙ)   |   GP: aₙ = a₁rⁿ⁻¹,  S_∞ = a₁/(1 − r) (|r| < 1)",
                "note": "Finite GP sum: Sₙ = a₁(1 − rⁿ) / (1 − r) for r ≠ 1.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Infinite Geometric Series",
                "problem": "Find the sum 12 + 4 + 4/3 + 4/9 + …",
                "steps": [
                    "Identify first term a₁ = 12 and common ratio r = 4/12 = 1/3.",
                    "Verify |r| = 1/3 < 1 (series converges).",
                    "Apply S_∞ = 12 / (1 − 1/3) = 12 / (2/3) = 18.",
                ],
                "answer": "18",
            }
        ],
        summary=(
            "Distinguish additive AP growth from multiplicative GP growth first, then match the closed-form sum formula."
        ),
        takeaways=[
            "If |r| ≥ 1 (and a₁ ≠ 0), an infinite geometric series diverges.",
            "AP sum equals average of first and last terms multiplied by n.",
        ],
    ),
    "limits and continuity": _note(
        overview=(
            "Limits form the foundation of Grade 12 Calculus, describing how f(x) behaves arbitrarily close to a point x = c."
        ),
        key_concepts=[
            "A two-sided limit exists iff left-hand limit lim(x→c⁻) f(x) equals right-hand limit lim(x→c⁺) f(x).",
            "Indeterminate form 0/0 can be resolved by factoring, rationalizing conjugates, or L'Hôpital's Rule.",
            "A function is continuous at x = c iff f(c) is defined, lim(x→c) f(x) exists, and they are equal.",
        ],
        definitions=[
            {
                "term": "Continuity at a Point",
                "amharic": "ቀጣይነት",
                "definition": "No holes, jumps, or vertical asymptotes at x = c: lim(x→c) f(x) = f(c).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Key Trigonometric & Exponential Limits",
                "expression": "lim(x→0) (sin x)/x = 1   |   lim(x→∞) (1 + 1/x)ˣ = e",
                "note": "Always try direct substitution first; only simplify if you obtain 0/0 or ∞/∞.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Resolving 0/0 Indeterminate Form",
                "problem": "Evaluate lim(x→3) (x² − 9) / (x − 3).",
                "steps": [
                    "Direct substitution gives (9 − 9)/(3 − 3) = 0/0.",
                    "Factor numerator: (x − 3)(x + 3) / (x − 3) = x + 3 for x ≠ 3.",
                    "Evaluate limit as x → 3: 3 + 3 = 6.",
                ],
                "answer": "6",
            }
        ],
        summary=(
            "Direct substitution solves continuous points, while algebraic factoring and special trig limits unlock 0/0 expressions."
        ),
        takeaways=[
            "A limit cares about values NEAR c, not necessarily AT c.",
            "Three conditions must all hold for continuity at c.",
        ],
    ),
    "differential calculus and applications": _note(
        overview=(
            "Derivatives measure instantaneous rates of change, slopes of tangent lines, velocity, and optimization extrema."
        ),
        key_concepts=[
            "The derivative f′(x) = lim(h→0) [f(x + h) − f(x)] / h gives the slope of the tangent line at x.",
            "Critical points occur where f′(x) = 0 or f′(x) is undefined.",
            "First Derivative Test and Second Derivative Test (f″(c)) distinguish local maxima from local minima.",
        ],
        definitions=[
            {
                "term": "Instantaneous Rate of Change",
                "amharic": "ቅጽበታዊ የለውጥ መጠን",
                "definition": "Derivative dy/dx measuring change at an exact instant rather than over an interval.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Essential Differentiation Rules",
                "expression": "(xⁿ)′ = nxⁿ⁻¹   |   (uv)′ = u′v + uv′   |   (u/v)′ = (u′v − uv′)/v²   |   [f(g(x))]′ = f′(g(x))·g′(x)",
                "note": "Also: (eˣ)′ = eˣ, (ln x)′ = 1/x, (sin x)′ = cos x, (cos x)′ = −sin x.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Tangent Line & Extremum",
                "problem": "Find the local minimum of f(x) = x³ − 3x + 2.",
                "steps": [
                    "Differentiate: f′(x) = 3x² − 3 = 3(x − 1)(x + 1).",
                    "Set f′(x) = 0 ⇒ critical points at x = 1 and x = −1.",
                    "Second derivative f″(x) = 6x. Since f″(1) = 6 > 0, x = 1 is a local minimum with value f(1) = 0.",
                ],
                "answer": "Local minimum (1, 0)",
            }
        ],
        summary=(
            "Differentiation transforms curves into slope functions for tangent geometry and optimization."
        ),
        takeaways=[
            "f′ > 0 ⇒ function increasing; f′ < 0 ⇒ decreasing.",
            "f″ > 0 ⇒ concave up (local min); f″ < 0 ⇒ concave down (local max).",
        ],
    ),
    "differentiation rules and curve sketching": _note(
        overview=(
            "Combining first and second derivatives reveals intervals of monotonicity, concavity, and inflection points for sketching curves accurately."
        ),
        key_concepts=[
            "Use product, quotient, and chain rules systematically on composite functions.",
            "Inflection points happen where concavity changes sign (commonly f″(x) = 0).",
        ],
        definitions=[
            {
                "term": "Inflection Point",
                "amharic": "የመታጠፊያ ነጥብ",
                "definition": "A point on a continuous curve where concavity shifts from upward to downward or vice versa.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Curve Sketching Checklist",
                "expression": "Domain & Intercepts → Asymptotes → Critical Points (f′ = 0) → Inflection (f″ = 0)",
                "note": "Always verify f″ actually changes sign across a candidate inflection point!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Chain Rule Derivative",
                "problem": "Differentiate y = (3x² + 1)⁴.",
                "steps": [
                    "Outer derivative: 4(3x² + 1)³.",
                    "Multiply by inner derivative d/dx(3x² + 1) = 6x.",
                    "Simplify: y′ = 24x(3x² + 1)³.",
                ],
                "answer": "y′ = 24x(3x² + 1)³",
            }
        ],
        summary=(
            "First derivatives locate peaks/valleys; second derivatives shape curvature."
        ),
        takeaways=[
            "Never forget the inner derivative multiplier in the Chain Rule.",
            "Test sign intervals around critical points before classifying extrema.",
        ],
    ),
    "integral calculus and area": _note(
        overview=(
            "Integration reverses differentiation and computes exact signed area under curves, displacement, and total accumulation."
        ),
        key_concepts=[
            "Indefinite integral ∫ f(x) dx = F(x) + C includes the arbitrary constant C.",
            "The Fundamental Theorem of Calculus evaluates definite integrals via antiderivatives.",
            "Area between two curves y = f(x) ≥ g(x) over [a, b] equals ∫ₐᵇ [f(x) − g(x)] dx.",
        ],
        definitions=[
            {
                "term": "Antiderivative",
                "amharic": "ተገልባጭ ተዋጽኦ",
                "definition": "A function F(x) whose derivative equals f(x): F′(x) = f(x).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Power Rule & Fundamental Theorem of Calculus",
                "expression": "∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C  (n ≠ −1)   |   ∫ₐᵇ f(x) dx = F(b) − F(a)",
                "note": "Special case n = −1: ∫ (1/x) dx = ln|x| + C.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Definite Integral Area",
                "problem": "Find the area under y = 3x² + 2 from x = 1 to x = 3.",
                "steps": [
                    "Find antiderivative F(x) = x³ + 2x.",
                    "Evaluate F(3) − F(1) = (3³ + 2·3) − (1³ + 2·1) = 33 − 3 = 30.",
                ],
                "answer": "30 square units",
            }
        ],
        summary=(
            "Integration turns velocity back into displacement and curves into exact geometric areas."
        ),
        takeaways=[
            "Always add + C for indefinite integrals.",
            "Area beneath the x-axis gives a negative definite integral; take |f(x)| for total geometric area.",
        ],
    ),
    "integral calculus and fundamental theorem": _note(
        overview=(
            "The Fundamental Theorem of Calculus unifies differential and integral calculus into one inverse pair of operations."
        ),
        key_concepts=[
            "Part 1: d/dx ∫ₐˣ f(t) dt = f(x) for continuous f.",
            "Part 2: ∫ₐᵇ f(x) dx = F(b) − F(a) where F′ = f.",
            "u-Substitution reverses the Chain Rule for integrals of composite products.",
        ],
        definitions=[
            {
                "term": "u-Substitution",
                "amharic": "በ u መተካት",
                "definition": "Changing integration variable via u = g(x), du = g′(x) dx to simplify ∫ f(g(x))g′(x) dx.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "FTC Part 1 & Substitution",
                "expression": "d/dx ∫ₐˣ f(t) dt = f(x)   |   ∫ f(g(x))g′(x) dx = ∫ f(u) du",
                "note": "When doing definite integrals by substitution, update limits x = a, b to u = g(a), g(b).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Definite Integral by u-Substitution",
                "problem": "Evaluate ∫₀¹ 2x(x² + 1)³ dx.",
                "steps": [
                    "Let u = x² + 1, so du = 2x dx.",
                    "Change limits: x = 0 ⇒ u = 1; x = 1 ⇒ u = 2.",
                    "Integrate ∫₁² u³ du = [u⁴/4]₁² = 16/4 − 1/4 = 15/4.",
                ],
                "answer": "15/4",
            }
        ],
        summary=(
            "Recognizing f(g(x))·g′(x) makes u-substitution fast and clean."
        ),
        takeaways=[
            "Reversing integral limits flips the sign: ∫ₐᵇ f(x) dx = −∫_b^a f(x) dx.",
            "Differentiate your antiderivative mentally to verify correctness.",
        ],
    ),

    # =========================================================================
    # GRADE 8 – GRADE 12 PHYSICS & GENERAL SCIENCE
    # =========================================================================
    "physical quantities and si units": _note(
        overview=(
            "Physics begins with accurate measurement. The International System (SI) establishes seven universal base units so measurements in Ethiopia match laboratories worldwide."
        ),
        key_concepts=[
            "Base SI units: length (meter, m), mass (kilogram, kg), time (second, s), electric current (ampere, A), temperature (kelvin, K), amount of substance (mole, mol), luminous intensity (candela, cd).",
            "Derived quantities (velocity m/s, force N = kg·m/s², energy J = kg·m²/s²) combine base units.",
            "Dimensional analysis verifies whether an equation is physically consistent.",
        ],
        definitions=[
            {
                "term": "SI Unit System",
                "amharic": "ዓለም አቀፍ የመለኪያ ሥርዓት",
                "definition": "The modern metric system built on 7 fundamental base units.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Common Metric Prefixes",
                "expression": "kilo (k) = 10³  |  centi (c) = 10⁻²  |  milli (m) = 10⁻³  |  micro (μ) = 10⁻⁶",
                "note": "Always convert cm, km, g, or minutes into SI base units (m, kg, s) before plugging into equations!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Unit Conversion",
                "problem": "Convert a car speed of 72 km/h into m/s.",
                "steps": [
                    "Multiply by 1000 m/km and divide by 3600 s/h: 72 × (1000 / 3600).",
                    "Shortcut: divide km/h by 3.6 ⇒ 72 / 3.6 = 20 m/s.",
                ],
                "answer": "20 m/s",
            }
        ],
        summary=(
            "Consistent SI conversions (km/h ÷ 3.6 = m/s) eliminate unit-mismatch mistakes."
        ),
        takeaways=[
            "72 km/h = 20 m/s and 36 km/h = 10 m/s are useful benchmarks.",
            "Mass is measured in kg (scalar); weight is a force in Newtons (vector).",
        ],
    ),
    "physical quantities and vectors": _note(
        overview=(
            "Understanding scalars vs. vectors is crucial before studying kinematics, forces, and electric fields."
        ),
        key_concepts=[
            "Scalar quantities require only magnitude and unit (mass, speed, time, energy, temperature).",
            "Vector quantities require both magnitude AND direction (displacement, velocity, acceleration, force, momentum).",
            "Collinear vectors add algebraically by sign; perpendicular vectors combine via Pythagoras.",
        ],
        definitions=[
            {
                "term": "Resultant Vector",
                "amharic": "ውጤት ቬክተር",
                "definition": "A single vector representing the combined effect of two or more vectors.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Perpendicular Vector Addition",
                "expression": "R = √(A² + B²)   |   tan θ = B / A",
                "note": "Zero displacement occurs whenever an object returns to its exact starting point, even if distance > 0.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Distance vs. Displacement",
                "problem": "A student walks 300 m East, then 400 m North. Find distance traveled and displacement.",
                "steps": [
                    "Distance is scalar total path: 300 m + 400 m = 700 m.",
                    "Displacement magnitude: √(300² + 400²) = √250,000 = 500 m.",
                    "Direction: θ = arctan(400/300) ≈ 53.1° North of East.",
                ],
                "answer": "Distance = 700 m; Displacement = 500 m at 53.1° N of E",
            }
        ],
        summary=(
            "Distance tracks total ground covered; displacement tracks the shortest straight vector from start to finish."
        ),
        takeaways=[
            "Speed ≥ |velocity|; distance ≥ |displacement|.",
            "Always specify direction alongside vector magnitudes.",
        ],
    ),
    "motion in one dimension": _note(
        overview=(
            "One-dimensional kinematics analyzes straight-line motion using position, velocity, and acceleration."
        ),
        key_concepts=[
            "Average velocity equals displacement divided by elapsed time: v_avg = Δx / Δt.",
            "Acceleration measures how rapidly velocity changes in magnitude or direction.",
            "On a velocity–time graph, slope equals acceleration and area under the curve equals displacement.",
        ],
        definitions=[
            {
                "term": "Acceleration",
                "amharic": "ፍጥነት ለውጥ (Acceleration)",
                "definition": "Rate of change of velocity per unit time, measured in m/s².",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Average Velocity & Acceleration",
                "expression": "v_avg = Δs / Δt   |   a = (v − u) / t",
                "note": "Constant velocity means acceleration a = 0.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Stopping Deceleration",
                "problem": "A bus traveling at 24 m/s brakes uniformly to a stop in 6 s. Find its acceleration.",
                "steps": [
                    "Identify u = 24 m/s, v = 0 m/s, t = 6 s.",
                    "Compute a = (0 − 24) / 6 = −4 m/s² (deceleration).",
                ],
                "answer": "a = −4 m/s²",
            }
        ],
        summary=(
            "Negative acceleration opposite to initial velocity indicates slowing down (deceleration)."
        ),
        takeaways=[
            "Slope of s–t graph = velocity; slope of v–t graph = acceleration.",
            "Area under v–t graph = displacement.",
        ],
    ),
    "uniform acceleration and kinematic equations": _note(
        overview=(
            "When acceleration is constant (including free fall near Earth with g ≈ 9.8 m/s²), four SUVAT kinematic equations solve every 1D motion question."
        ),
        key_concepts=[
            "Five kinematic variables: s (displacement), u (initial velocity), v (final velocity), a (acceleration), t (time).",
            "Each SUVAT equation omits one of the five variables—pick the equation matching your 3 knowns and 1 unknown.",
            "In free fall downward near Addis Ababa / Earth surface, a = g ≈ 9.8 m/s² (or 10 m/s² when stated).",
        ],
        definitions=[
            {
                "term": "Free Fall",
                "amharic": "ነፃ ውድቀት",
                "definition": "Motion under gravity alone with negligible air resistance, having constant downward acceleration g.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "The 4 SUVAT Equations (Constant a)",
                "expression": "1) v = u + at   2) s = ut + ½at²   3) v² = u² + 2as   4) s = ½(u + v)t",
                "note": "At the highest point of a vertical throw, instantaneous velocity v = 0 while a = −g!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Free Fall from Rest",
                "problem": "A stone is dropped from rest (u = 0) off a bridge and hits water after 3 s (use g = 10 m/s²). Find bridge height and impact speed.",
                "steps": [
                    "Height s = ut + ½gt² = 0 + ½(10)(3)² = 5 × 9 = 45 m.",
                    "Impact speed v = u + gt = 0 + (10)(3) = 30 m/s.",
                ],
                "answer": "Height = 45 m, Impact speed = 30 m/s",
            }
        ],
        summary=(
            "Choosing the right SUVAT equation reduces multi-step kinematics to one substitution."
        ),
        takeaways=[
            "'Dropped from rest' ⇒ u = 0; 'comes to rest' ⇒ v = 0.",
            "Check vertical sign convention (+ up, −g down) consistently.",
        ],
    ),
    "newton's laws of motion": _note(
        overview=(
            "Isaac Newton's three laws explain why objects maintain motion, accelerate under net forces, and interact in equal-and-opposite pairs."
        ),
        key_concepts=[
            "1st Law (Inertia): An object stays at rest or moves at constant velocity unless acted upon by a net external force.",
            "2nd Law: Net force equals mass times acceleration (F_net = ma).",
            "3rd Law: For every action force F_AB, there is an equal and opposite reaction force F_BA = −F_AB on the OTHER body.",
        ],
        definitions=[
            {
                "term": "Inertia",
                "amharic": "ግትርነት (ኢነርሺያ)",
                "definition": "The natural resistance of any body to changes in its state of motion, measured by mass.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Newton's 2nd Law & Weight",
                "expression": "F_net = m · a   |   Weight W = m · g   (1 N = 1 kg·m/s²)",
                "note": "Action and reaction forces act on DIFFERENT objects, so they never cancel on a single free-body diagram.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Net Force & Acceleration",
                "problem": "A 5 kg crate is pushed right with 35 N against 15 N of friction. Find its acceleration.",
                "steps": [
                    "Net force F_net = 35 N − 15 N = 20 N right.",
                    "Apply a = F_net / m = 20 N / 5 kg = 4 m/s².",
                ],
                "answer": "4 m/s² to the right",
            }
        ],
        summary=(
            "Always sum forces to find F_net first before dividing by mass m."
        ),
        takeaways=[
            "Constant velocity ⇒ F_net = 0 (forces are balanced).",
            "Mass stays constant everywhere; weight varies with gravitational field g.",
        ],
    ),
    "newton's laws of motion and friction": _note(
        overview=(
            "Friction opposes relative sliding between surfaces and makes walking, braking, and vehicle traction possible."
        ),
        key_concepts=[
            "Static friction f_s prevents motion up to a maximum value f_s,max = μ_s N.",
            "Kinetic friction f_k = μ_k N acts during sliding and is typically slightly smaller than μ_s N.",
            "On a flat horizontal surface with no vertical acceleration, normal force N = mg.",
        ],
        definitions=[
            {
                "term": "Coefficient of Friction (μ)",
                "amharic": "የግጭት ቅንጅት (μ)",
                "definition": "A dimensionless ratio comparing frictional force to normal contact force.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Frictional Force Laws",
                "expression": "f_k = μ_k · N   |   f_s ≤ μ_s · N   |   On incline θ: N = mg cos θ",
                "note": "Dry sliding friction depends on surface materials and normal force N—not contact area!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Box with Kinetic Friction",
                "problem": "A 10 kg box is pulled across a horizontal floor (μ_k = 0.25, g = 10 m/s²) with a 45 N horizontal force. Find acceleration.",
                "steps": [
                    "Normal force N = mg = 10 × 10 = 100 N.",
                    "Friction force f_k = μ_k N = 0.25 × 100 = 25 N.",
                    "F_net = 45 − 25 = 20 N ⇒ a = 20 / 10 = 2 m/s².",
                ],
                "answer": "2 m/s²",
            }
        ],
        summary=(
            "Compute normal force N first (mg on level ground, mg cos θ on ramps) before computing friction f = μN."
        ),
        takeaways=[
            "f_k always points opposite to the direction of velocity.",
            "Static friction exceeds kinetic friction (μ_s > μ_k).",
        ],
    ),
    "vectors in two dimensions": _note(
        overview=(
            "Real forces, projectiles, and bridges act at angles in two dimensions—requiring orthogonal x and y vector resolution."
        ),
        key_concepts=[
            "Every 2D vector A at angle θ above the +x axis splits into horizontal A_x = A cos θ and vertical A_y = A sin θ.",
            "Sum all x-components (R_x = ΣA_x) and y-components (R_y = ΣA_y) independently.",
            "Reconstruct resultant magnitude R = √(R_x² + R_y²) and direction θ = arctan(R_y / R_x).",
        ],
        definitions=[
            {
                "term": "Vector Resolution",
                "amharic": "ቬክተርን ወደ አቅጣጫዎች መከፋፈል",
                "definition": "Breaking one angled vector into perpendicular horizontal and vertical components.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Component Method Formulas",
                "expression": "A_x = A cos θ   |   A_y = A sin θ   |   R = √(R_x² + R_y²)",
                "note": "Note whether θ is measured from the horizontal (x) or vertical (y) axis before assigning sin/cos!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Force Resolution",
                "problem": "A rope pulls a sled with 100 N at 37° above the horizontal (cos 37° ≈ 0.8, sin 37° ≈ 0.6). Find horizontal and vertical force components.",
                "steps": [
                    "Horizontal pull F_x = 100 × cos 37° = 100 × 0.8 = 80 N.",
                    "Upward pull F_y = 100 × sin 37° = 100 × 0.6 = 60 N.",
                ],
                "answer": "F_x = 80 N, F_y = 60 N",
            }
        ],
        summary=(
            "Decomposing angled forces into x and y axes converts 2D problems into two clean 1D equations."
        ),
        takeaways=[
            "Verify R² = A_x² + A_y² as a sanity check.",
            "Upward force components reduce the normal force N = mg − F_y.",
        ],
    ),
    "thermal energy, heat transfer & specific heat": _note(
        overview=(
            "Thermal physics explains temperature, calorimetry, cooking, climate systems, and thermal engineering across Grade 10 Physics."
        ),
        key_concepts=[
            "Temperature measures average kinetic energy per molecule (T_K = T_°C + 273.15); heat Q is thermal energy transferred due to ΔT.",
            "Three heat transfer modes: Conduction (solids/direct contact), Convection (fluids), Radiation (electromagnetic waves through vacuum).",
            "Specific heat capacity c measures joules required to warm 1 kg of a material by 1 K (water has very high c ≈ 4186 J/kg·K).",
        ],
        definitions=[
            {
                "term": "Specific Heat Capacity (c)",
                "amharic": "ልዩ የሙቀት አቅም",
                "definition": "Heat needed to raise 1 kg of a substance by 1 °C (or 1 K), in J/(kg·°C).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Calorimetry & Phase Change Equations",
                "expression": "Q = m · c · ΔT   |   Q_latent = m · L   |   T_K = T_°C + 273.15",
                "note": "During melting or boiling, temperature remains constant (ΔT = 0) while latent heat Q = mL breaks intermolecular bonds!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Heating Water",
                "problem": "How much heat is needed to raise 2 kg of water (c = 4200 J/kg·°C) from 20 °C to 70 °C?",
                "steps": [
                    "Compute temperature rise ΔT = 70 − 20 = 50 °C.",
                    "Apply Q = mcΔT = 2 × 4200 × 50 = 420,000 J = 420 kJ.",
                ],
                "answer": "420 kJ (420,000 J)",
            }
        ],
        summary=(
            "Use Q = mcΔT when temperature changes and Q = mL during isothermal phase transitions."
        ),
        takeaways=[
            "Notice ΔT in °C equals ΔT in Kelvin!",
            "Conservation in calorimetry: Q_lost + Q_gained = 0.",
        ],
    ),
    "thermal physics: heat and temperature": _note(
        overview=(
            "Thermal expansion, phase transitions, and heat transfer connect everyday temperature changes to energy conservation."
        ),
        key_concepts=[
            "Most solids expand when heated according to linear expansion ΔL = α L₀ ΔT.",
            "Latent heat of fusion (L_f) melts solids; latent heat of vaporization (L_v) boils liquids at constant temperature.",
            "In an insulated calorimeter, heat lost by the hot object equals heat gained by the cooler substance.",
        ],
        definitions=[
            {
                "term": "Latent Heat",
                "amharic": "ስውር ሙቀት",
                "definition": "Thermal energy absorbed or released per kilogram during a phase change at constant temperature.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Thermal Expansion & Equilibrium",
                "expression": "ΔL = α · L₀ · ΔT   |   m₁c₁(T_hot − T_eq) = m₂c₂(T_eq − T_cold)",
                "note": "Bridge expansion joints leave small gaps so summer heat does not buckle steel beams.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Melting Ice",
                "problem": "Calculate the heat required to melt 0.5 kg of ice at 0 °C (L_f = 334,000 J/kg).",
                "steps": [
                    "Identify phase change at constant 0 °C: use Q = m L_f.",
                    "Substitute values: Q = 0.5 × 334,000 = 167,000 J.",
                ],
                "answer": "167 kJ",
            }
        ],
        summary=(
            "Separate heating segments (Q = mcΔT) from flat phase-change plateaus (Q = mL) on heating curves."
        ),
        takeaways=[
            "Water reaches maximum density at 4 °C, allowing ice to float and insulate aquatic life.",
            "Steam burns carry extra latent heat compared to 100 °C liquid water.",
        ],
    ),
    "electrostatics and coulomb's law": _note(
        overview=(
            "Electrostatics examines stationary electric charges, Coulomb's inverse-square force law, and electric fields."
        ),
        key_concepts=[
            "Charge is conserved and quantized in multiples of elementary charge e = 1.6 × 10⁻¹⁹ C.",
            "Like charges repel; unlike charges attract along the line joining their centers.",
            "Coulomb force obeys an inverse-square relationship with distance r: doubling r reduces force by a factor of 4.",
        ],
        definitions=[
            {
                "term": "Electric Field (E)",
                "amharic": "የኤሌክትሪክ መስክ",
                "definition": "Force per unit positive test charge at a point: E = F / q, measured in N/C or V/m.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Coulomb's Law & Point-Charge Field",
                "expression": "F = k · |q₁q₂| / r²   |   E = k · |Q| / r²   (k ≈ 9.0 × 10⁹ N·m²/C²)",
                "note": "Use magnitudes |q₁q₂| in Coulomb's formula, then assign attractive/repulsive direction separately!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Electrostatic Force",
                "problem": "Find the force between charges q₁ = +4 μC and q₂ = −2 μC separated by r = 0.3 m.",
                "steps": [
                    "Convert microcoulombs: q₁ = 4 × 10⁻⁶ C, q₂ = 2 × 10⁻⁶ C.",
                    "Substitute: F = (9×10⁹)(4×10⁻⁶)(2×10⁻⁶) / (0.3)² = 0.072 / 0.09 = 0.8 N.",
                    "Because signs are opposite (+ and −), the force is attractive.",
                ],
                "answer": "0.8 N (attractive)",
            }
        ],
        summary=(
            "Coulomb's Law mirrors Newton's Law of Gravitation in inverse-square form, except electric forces can both attract and repel."
        ),
        takeaways=[
            "1 μC = 10⁻⁶ C; 1 nC = 10⁻⁹ C.",
            "Electric field lines start on positive charges and terminate on negative charges.",
        ],
    ),
    "direct current circuits and ohm's law": _note(
        overview=(
            "Direct Current (DC) circuits govern batteries, household electronics, lighting, and Grade 10–12 electrical physics."
        ),
        key_concepts=[
            "Ohm's Law links potential difference V (volts), current I (amperes), and resistance R (ohms): V = I R.",
            "Series circuits carry the SAME current through every resistor while voltages add: R_eq = R₁ + R₂ + …",
            "Parallel circuits share the SAME voltage across each branch while currents divide: 1/R_eq = 1/R₁ + 1/R₂ + …",
        ],
        definitions=[
            {
                "term": "Electrical Power (P)",
                "amharic": "የኤሌክትሪክ ኃይል",
                "definition": "Rate at which electrical energy is transferred or dissipated: P = VI = I²R = V²/R (Watts).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Ohm's Law & Circuit Combinations",
                "expression": "V = I · R   |   Series: R_eq = R₁ + R₂   |   Parallel: R_eq = (R₁R₂)/(R₁ + R₂)",
                "note": "Adding resistors in parallel ALWAYS lowers the total equivalent resistance!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Parallel Resistors",
                "problem": "A 6 Ω and a 3 Ω resistor are connected in parallel across a 12 V battery. Find R_eq and total current.",
                "steps": [
                    "1/R_eq = 1/6 + 1/3 = 3/6 = 1/2 ⇒ R_eq = 2 Ω.",
                    "Total current I = V / R_eq = 12 V / 2 Ω = 6 A (4 A through 3 Ω, 2 A through 6 Ω).",
                ],
                "answer": "R_eq = 2 Ω, Total current = 6 A",
            }
        ],
        summary=(
            "Reduce series/parallel sub-networks step-by-step first, then use V = IR to find total and branch currents."
        ),
        takeaways=[
            "Ammeters connect in series (low R); voltmeters connect in parallel (high R).",
            "P = I²R explains heating losses in power transmission cables.",
        ],
    ),
    "two-dimensional kinematics: projectile motion": _note(
        overview=(
            "Projectile motion models thrown objects, water jets, and sports trajectories moving solely under gravity in two dimensions."
        ),
        key_concepts=[
            "Horizontal and vertical motions occur independently and share only flight time t.",
            "Horizontal velocity remains constant (v_x = v₀ cos θ, a_x = 0) when air drag is ignored.",
            "Vertical motion obeys free fall (a_y = −g) with initial vertical speed v₀y = v₀ sin θ.",
            "On level ground, maximum range occurs at launch angle θ = 45°.",
        ],
        definitions=[
            {
                "term": "Horizontal Range (R)",
                "amharic": "አግድም ርቀት",
                "definition": "Total horizontal distance covered when a projectile lands back at its launch elevation.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Level-Ground Projectile Formulas",
                "expression": "H_max = (v₀² sin²θ)/(2g)   |   T_total = (2v₀ sin θ)/g   |   R = (v₀² sin 2θ)/g",
                "note": "Complementary launch angles (e.g., 30° and 60°) achieve the exact same horizontal range R!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Kicked Football Trajectory",
                "problem": "A ball is kicked at 20 m/s at 30° above level ground (g = 10 m/s²). Find time of flight and range.",
                "steps": [
                    "v₀x = 20 cos 30° = 10√3 ≈ 17.32 m/s; v₀y = 20 sin 30° = 10 m/s.",
                    "Total time T = 2 v₀y / g = 2(10) / 10 = 2 s.",
                    "Range R = v₀x · T = 17.32 × 2 ≈ 34.64 m.",
                ],
                "answer": "T = 2 s, Range ≈ 34.64 m",
            }
        ],
        summary=(
            "Analyze x and y axes separately: constant speed horizontally, constant −g vertically."
        ),
        takeaways=[
            "At peak height, v_y = 0, NOT total speed (v = v₀ cos θ ≠ 0).",
            "Time to reach peak equals half the symmetric level-ground flight time.",
        ],
    ),
    "circular motion and gravitation": _note(
        overview=(
            "Uniform circular motion and Newton's Universal Gravitation explain vehicle turns, planetary orbits, and communication satellites."
        ),
        key_concepts=[
            "An object moving at constant speed v in a circle of radius r accelerates continuously toward the center (centripetal acceleration).",
            "Centripetal force F_c is NOT a new fundamental force—it is supplied by tension, gravity, or friction.",
            "Gravitational attraction varies inversely with r² between centers of mass.",
        ],
        definitions=[
            {
                "term": "Centripetal Force",
                "amharic": "ወደ መሃል የሚስብ ኃይል",
                "definition": "Net inward force required to keep an object following a circular path of radius r.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Circular Dynamics & Universal Gravitation",
                "expression": "a_c = v²/r = ω²r   |   F_c = mv²/r   |   F_g = G(m₁m₂)/r²",
                "note": "Universal gravitational constant G = 6.67 × 10⁻¹¹ N·m²/kg².",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Car Rounding a Curve",
                "problem": "A 1000 kg car rounds a flat curve of radius 40 m at 20 m/s. What minimum friction force keeps it from skidding?",
                "steps": [
                    "Friction supplies the required centripetal force: F_c = mv² / r.",
                    "Compute F_c = 1000 × (20)² / 40 = 400,000 / 40 = 10,000 N.",
                ],
                "answer": "10,000 N inward",
            }
        ],
        summary=(
            "Circular paths always require inward net force mv²/r directed perpendicular to instantaneous velocity."
        ),
        takeaways=[
            "Tangential velocity is always tangent to the circle and perpendicular to radius r.",
            "Doubling distance between two planets cuts gravitational pull to 1/4.",
        ],
    ),
    "rotational kinematics and dynamics": _note(
        overview=(
            "Rotational mechanics adapts linear kinematics and F = ma to spinning wheels, levers, turbines, and planetary spin."
        ),
        key_concepts=[
            "Torque τ = r F sin θ measures the turning effectiveness of a force around a pivot.",
            "Moment of inertia I depends on BOTH mass and how far that mass sits from the rotation axis.",
            "Angular momentum L = Iω remains conserved whenever net external torque is zero.",
        ],
        definitions=[
            {
                "term": "Torque (τ)",
                "amharic": "የማዞሪያ ኃይል (ቶርክ)",
                "definition": "Rotational equivalent of force: product of lever arm and perpendicular force component (N·m).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Rotational Analogues",
                "expression": "τ = rF sin θ = Iα   |   L = Iω   |   KE_rot = ½Iω²",
                "note": "Just as linear F_net = ma, rotational equilibrium requires both ΣF = 0 and Στ = 0.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Wrench Torque",
                "problem": "A mechanic pulls with 60 N perpendicular to a 0.35 m wrench. Find the applied torque.",
                "steps": [
                    "Since force is perpendicular, θ = 90° and sin 90° = 1.",
                    "τ = rF = 0.35 m × 60 N = 21 N·m.",
                ],
                "answer": "21 N·m",
            }
        ],
        summary=(
            "Bringing rotating mass closer to the spin axis decreases I and increases angular speed ω to conserve L = Iω."
        ),
        takeaways=[
            "Force applied right through the pivot (r = 0) produces zero torque.",
            "θ must be measured in radians for s = rθ and v = rω.",
        ],
    ),
    "simple harmonic motion (shm)": _note(
        overview=(
            "Simple Harmonic Motion describes periodic back-and-forth oscillations around an equilibrium position, forming the basis of sound, light, and AC signals."
        ),
        key_concepts=[
            "SHM requires a restoring force proportional and opposite to displacement (F = −kx).",
            "Total mechanical energy E = ½kA² alternates smoothly between kinetic and elastic potential energy.",
            "Note that a simple pendulum's period depends ONLY on length L and gravity g—NOT on bob mass!",
        ],
        definitions=[
            {
                "term": "Period (T) & Frequency (f)",
                "amharic": "ጊዜ ዑደት እና ድግግሞሽ",
                "definition": "T (seconds) is time for one full oscillation; f = 1/T (Hertz) is cycles per second.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Oscillator Periods & Max Speed",
                "expression": "Spring: T = 2π√(m/k)   |   Pendulum: T = 2π√(L/g)   |   v_max = ωA = (2π/T)A",
                "note": "At equilibrium (x = 0): speed is maximum and acceleration is 0; at endpoints (±A): speed = 0 and |a| is max.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Mass–Spring Period",
                "problem": "A 0.4 kg block attaches to a spring of constant k = 160 N/m. Find its period T.",
                "steps": [
                    "Compute m/k = 0.4 / 160 = 0.0025 s².",
                    "√(0.0025) = 0.05 s.",
                    "T = 2π(0.05) = 0.1π ≈ 0.314 s.",
                ],
                "answer": "T ≈ 0.314 s (f ≈ 3.18 Hz)",
            }
        ],
        summary=(
            "Restoring force opposite to displacement creates sinusoidal oscillations whose period stays independent of small amplitudes."
        ),
        takeaways=[
            "Pendulum period is independent of bob mass.",
            "Quadrupling pendulum length L doubles its period T.",
        ],
    ),
    "wave properties and optics": _note(
        overview=(
            "Waves transfer energy and information without net transport of matter; geometric and wave optics govern lenses, mirrors, and optical fibers."
        ),
        key_concepts=[
            "Transverse waves oscillate perpendicular to propagation (light); longitudinal waves oscillate parallel (sound).",
            "Frequency f is fixed by the source; entering a denser medium slows wave speed v and shrinks wavelength λ.",
            "Snell's Law describes light bending across transparent interfaces of different refractive indices n.",
        ],
        definitions=[
            {
                "term": "Refractive Index (n)",
                "amharic": "የብርሃን መታጠፍ መጠን",
                "definition": "Ratio of light speed in vacuum c to its speed in a medium v: n = c / v ≥ 1.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Wave Equation & Snell's Law",
                "expression": "v = f · λ   |   n₁ sin θ₁ = n₂ sin θ₂   |   1/f_lens = 1/d_o + 1/d_i",
                "note": "Total Internal Reflection occurs when light goes from higher n₁ to lower n₂ beyond critical angle sin θ_c = n₂/n₁.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Sound Wavelength",
                "problem": "Find the wavelength of a 680 Hz sound wave traveling in air at 340 m/s.",
                "steps": [
                    "Rearrange v = fλ to solve for λ = v / f.",
                    "λ = 340 / 680 = 0.50 m.",
                ],
                "answer": "0.50 m",
            }
        ],
        summary=(
            "v = fλ connects speed, frequency, and wavelength, while Snell's Law predicts reflection and refraction paths."
        ),
        takeaways=[
            "Angles in reflection and Snell's Law are always measured from the NORMAL (perpendicular) to the surface.",
            "Interference and diffraction confirm the wave nature of light.",
        ],
    ),
    "fluid dynamics and bernoulli's principle": _note(
        overview=(
            "Fluid mechanics applies mass conservation and energy conservation to flowing water, hydroelectric turbines (like Ethiopia's GERD), and airplane lift."
        ),
        key_concepts=[
            "Incompressible fluid flowing through a narrower pipe must speed up (Continuity Equation).",
            "Bernoulli's Principle: where fluid speed increases, internal static pressure decreases.",
        ],
        definitions=[
            {
                "term": "Volume Flow Rate (Q)",
                "amharic": "የፈሳሽ ፍሰት መጠን",
                "definition": "Fluid volume passing a cross-section per second: Q = A · v (m³/s).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Continuity & Bernoulli Equations",
                "expression": "A₁v₁ = A₂v₂   |   P + ½ρv² + ρgh = constant",
                "note": "Halving pipe radius r cuts cross-sectional area A = πr² to 1/4, multiplying fluid speed by 4!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Pipe Constriction",
                "problem": "Water flows at 2 m/s through a 0.06 m² pipe that narrows to 0.02 m². Find the new speed.",
                "steps": [
                    "Apply A₁v₁ = A₂v₂ ⇒ (0.06)(2) = (0.02) v₂.",
                    "v₂ = 0.12 / 0.02 = 6 m/s.",
                ],
                "answer": "6 m/s",
            }
        ],
        summary=(
            "Mass conservation narrows flow speed up, and Bernoulli links faster flow to lower static pressure."
        ),
        takeaways=[
            "A₁v₁ = A₂v₂ holds for steady incompressible flow.",
            "Fast air moving above an airfoil creates lower pressure on top, generating lift.",
        ],
    ),
    "magnetic fields and electromagnetic induction": _note(
        overview=(
            "Electromagnetism links moving charges to magnetic fields and reveals how changing magnetic flux generates electricity inside power plants."
        ),
        key_concepts=[
            "Magnetic force acts only on MOVING charges that have a velocity component perpendicular to magnetic field B.",
            "Faraday's Law: induced EMF equals the negative rate of change of magnetic flux through a coil.",
            "Lenz's Law ensures induced currents oppose the flux change that created them (conservation of energy).",
        ],
        definitions=[
            {
                "term": "Magnetic Flux (Φ_B)",
                "amharic": "የማግኔት ፍሰት",
                "definition": "Total magnetic field passing perpendicularly through area A: Φ_B = B A cos θ (Webers, Wb).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Lorentz Magnetic Force & Faraday's Law",
                "expression": "F = qvB sin θ   |   F_wire = BIL sin θ   |   ε = −N (ΔΦ_B / Δt)",
                "note": "Transformers rely on AC alternating flux: V_s / V_p = N_s / N_p.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Magnetic Force on Proton",
                "problem": "A charge q = 2×10⁻⁶ C moves at 5×10⁴ m/s perpendicular to a 0.4 T magnetic field. Find the magnetic force.",
                "steps": [
                    "Perpendicular motion gives sin 90° = 1.",
                    "F = (2×10⁻⁶)(5×10⁴)(0.4) = 0.04 N.",
                ],
                "answer": "0.04 N",
            }
        ],
        summary=(
            "Changing magnetic flux induces EMF across generators and transformers; steady unchanging flux induces zero voltage."
        ),
        takeaways=[
            "Charges moving parallel to B (θ = 0° or 180°) feel zero magnetic force.",
            "Lenz's Law enforces energy conservation in electromagnetic induction.",
        ],
    ),
    "quantum physics and the photoelectric effect": _note(
        overview=(
            "Early 20th-century experiments revealed that light energy arrives in discrete packets (photons), launching modern quantum physics."
        ),
        key_concepts=[
            "Each photon carries energy E = hf = hc / λ, where Planck's constant h ≈ 6.626 × 10⁻³⁴ J·s.",
            "Photoelectric emission occurs instantaneously ONLY if photon frequency exceeds the metal's threshold frequency f₀.",
            "Increasing light intensity increases the NUMBER of emitted electrons per second, NOT their maximum kinetic energy.",
        ],
        definitions=[
            {
                "term": "Work Function (Φ or W)",
                "amharic": "የብረት ኤሌክትሮን መልቀቂያ ኃይል",
                "definition": "Minimum energy needed to liberate an electron from a metal's surface (Φ = hf₀).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Einstein's Photoelectric Equation",
                "expression": "E_photon = h · f = h c / λ   |   KE_max = h f − Φ = e V_stop",
                "note": "Useful constant: hc ≈ 1240 eV·nm (1 eV = 1.602 × 10⁻¹⁹ J).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Maximum Electron Kinetic Energy",
                "problem": "Photons of energy 4.8 eV strike a zinc surface whose work function is Φ = 4.3 eV. Find KE_max and stopping voltage.",
                "steps": [
                    "Check threshold: 4.8 eV > 4.3 eV, so photoelectrons are emitted.",
                    "KE_max = hf − Φ = 4.8 − 4.3 = 0.5 eV.",
                    "Stopping potential V_stop = 0.5 V.",
                ],
                "answer": "KE_max = 0.5 eV, V_stop = 0.5 V",
            }
        ],
        summary=(
            "The photoelectric effect proves light interacts with electrons in discrete energy quanta E = hf."
        ),
        takeaways=[
            "Frequency controls electron kinetic energy; brightness (intensity) controls photocurrent.",
            "If hf < Φ, zero electrons escape regardless of light intensity.",
        ],
    ),
    "nuclear physics and radioactivity": _note(
        overview=(
            "Nuclear physics studies atomic nuclei, binding energy E = Δmc², radioactive decay, and nuclear energy applications."
        ),
        key_concepts=[
            "Alpha (α, ⁴₂He) decay lowers mass number A by 4 and atomic number Z by 2.",
            "Beta-minus (β⁻) turns a neutron into a proton, keeping A unchanged and increasing Z by 1.",
            "Gamma (γ) emission releases high-energy photons with zero change to A or Z.",
            "Half-life t_½ is the time required for half of a radioactive sample's nuclei to decay.",
        ],
        definitions=[
            {
                "term": "Mass Defect (Δm)",
                "amharic": "የክብደት ልዩነት",
                "definition": "Difference between total mass of separated nucleons and the bound nucleus mass, converted into binding energy.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Half-Life & Mass–Energy Equivalence",
                "expression": "N(t) = N₀ · (½)^(t / t_½)   |   E = Δm · c²",
                "note": "Always track both nucleon conservation (top A) and charge conservation (bottom Z) in nuclear equations!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Radioactive Half-Life",
                "problem": "A 64 g sample has a half-life of 4 days. How much remains after 12 days?",
                "steps": [
                    "Number of half-lives n = 12 days / 4 days = 3.",
                    "Remaining mass = 64 × (½)³ = 64 / 8 = 8 g.",
                ],
                "answer": "8 g remaining",
            }
        ],
        summary=(
            "Balancing A and Z alongside N₀(½)ⁿ solves nuclear decay and half-life problems cleanly."
        ),
        takeaways=[
            "Penetrating power: γ > β > α; ionizing power: α > β > γ.",
            "1 u ≈ 931.5 MeV/c².",
        ],
    ),
    "semiconductor electronics": _note(
        overview=(
            "Semiconductors power diodes, solar cells, transistors, and integrated microchips in modern technology."
        ),
        key_concepts=[
            "Pure silicon (Group IV, 4 valence electrons) is an intrinsic semiconductor whose conductivity increases with temperature.",
            "Doping with pentavalent Group V atoms (P, As) yields n-type semiconductors (electron majority carriers).",
            "Doping with trivalent Group III atoms (B, Ga) yields p-type semiconductors (hole majority carriers).",
            "A p–n junction diode conducts forward-biased current easily and blocks reverse-biased current (rectification).",
        ],
        definitions=[
            {
                "term": "Depletion Region",
                "amharic": "የባዶነት ቀጠና",
                "definition": "Narrow boundary layer across a p–n junction depleted of free charge carriers, creating a built-in barrier voltage (~0.7 V for Si).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Silicon Diode Forward Threshold & Doping Guide",
                "expression": "n-type = Group V donor (electrons)  |  p-type = Group III acceptor (holes)  |  V_knee(Si) ≈ 0.7 V",
                "note": "Forward bias (p to +, n to −) shrinks the depletion barrier; reverse bias widens it.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Identifying Doping & Bias",
                "problem": "Silicon is doped with Boron (Group III), then connected with its p-side to the positive battery terminal. Identify semiconductor type and bias state.",
                "steps": [
                    "Boron has 3 valence electrons (trivalent acceptor) ⇒ creates holes ⇒ p-type.",
                    "Positive battery terminal on p-side reduces depletion barrier ⇒ forward-biased (conducts).",
                ],
                "answer": "p-type semiconductor, forward-biased (conducting)",
            }
        ],
        summary=(
            "Controlled doping turns pure silicon into directional diodes and switching transistors."
        ),
        takeaways=[
            "Both n-type and p-type crystals remain electrically neutral overall.",
            "Half-wave and bridge rectifiers convert AC to pulsating DC using diodes.",
        ],
    ),
    "structure of matter and chemical changes": _note(
        overview=(
            "Grade 8 General Science introduces atomic structure and distinguishes reversible physical changes from chemical reactions."
        ),
        key_concepts=[
            "Atoms consist of positive protons (+1) and neutral neutrons (0) in the nucleus, surrounded by negative electrons (−1).",
            "Physical changes alter state or shape (melting ice, tearing paper) without forming new substances.",
            "Chemical changes rearrange bonds to create new substances (rusting iron, burning wood, cooking injera batter via fermentation).",
        ],
        definitions=[
            {
                "term": "Chemical Change",
                "amharic": "ኬሚካላዊ ለውጥ",
                "definition": "A process yielding new substances with distinct chemical properties, often shown by gas bubbles, precipitate, color shift, or heat.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Subatomic Particle Summary",
                "expression": "Proton (+1, nucleus)   |   Neutron (0, nucleus)   |   Electron (−1, shells)",
                "note": "Neutral atom: Number of protons = Number of electrons.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Physical vs. Chemical Classification",
                "problem": "Classify: (a) boiling water, (b) rusting of an iron nail.",
                "steps": [
                    "(a) Boiling water changes liquid H₂O to steam H₂O gas—same chemical formula ⇒ physical change.",
                    "(b) Rusting forms iron(III) oxide (Fe₂O₃·nH₂O) from iron + oxygen ⇒ chemical change.",
                ],
                "answer": "(a) Physical change, (b) Chemical change",
            }
        ],
        summary=(
            "Ask whether new molecules formed: if yes, it is a chemical reaction; if only form or phase changed, it is physical."
        ),
        takeaways=[
            "Almost all mass of an atom resides in its nucleus.",
            "Conservation of mass holds in every closed physical and chemical change.",
        ],
    ),
    "energy forms and transformations": _note(
        overview=(
            "Energy powers biological life, machinery, and hydroelectric stations by transforming smoothly from one form into another."
        ),
        key_concepts=[
            "Mechanical energy combines Kinetic Energy (KE = ½mv², motion) and Gravitational Potential Energy (PE = mgh, height).",
            "Law of Conservation of Energy: energy cannot be created or destroyed, only converted between forms.",
            "At Ethiopia's GERD dam, stored gravitational water energy turns turbines (kinetic) into electricity.",
        ],
        definitions=[
            {
                "term": "Kinetic & Potential Energy",
                "amharic": "የእንቅስቃሴ እና የአቅም ኃይል",
                "definition": "KE depends on speed squared; gravitational PE depends on mass, gravity, and height (Joules, J).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Mechanical Energy Equations",
                "expression": "KE = ½ m v²   |   PE = m g h   |   KE₁ + PE₁ = KE₂ + PE₂",
                "note": "In real machines, some useful energy turns into thermal friction; efficiency = (Useful Out / Total In) × 100%.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Gravitational Potential Energy",
                "problem": "Find the potential energy of 5 kg of water held 20 m high (g = 10 m/s²).",
                "steps": [
                    "Apply PE = mgh = 5 kg × 10 m/s² × 20 m.",
                    "Multiply: 1,000 J = 1 kJ.",
                ],
                "answer": "1,000 J (1 kJ)",
            }
        ],
        summary=(
            "Energy conversions conserve total Joules even when form shifts from potential to kinetic or electrical."
        ),
        takeaways=[
            "Doubling speed quadruples kinetic energy (v² dependence).",
            "SI unit of energy and work is the Joule (J).",
        ],
    ),
    "ecosystems and ecological balance": _note(
        overview=(
            "Ecosystems link living organisms and non-living environmental factors across Ethiopia's diverse highlands, Rift Valley lakes, and savannahs."
        ),
        key_concepts=[
            "Biotic factors include producers (plants/algae), consumers (herbivores, carnivores, omnivores), and decomposers (bacteria, fungi).",
            "Abiotic factors include sunlight, rainfall, temperature, soil pH, and mineral availability.",
            "Roughly 10% of chemical energy passes from one trophic level up to the next; 90% dissipates as heat and respiration.",
        ],
        definitions=[
            {
                "term": "Trophic Level",
                "amharic": "የምግብ ሰንሰለት እርከን",
                "definition": "Feeding step in a food chain, starting with autotrophic producers.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "10% Ecological Energy Rule",
                "expression": "Producer (10,000 J) → Primary Consumer (1,000 J) → Secondary Consumer (100 J)",
                "note": "Decomposers recycle nutrients back to soil, sustaining ecological balance.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Trophic Energy Transfer",
                "problem": "If grass captures 5,000 kJ from sunlight, how much energy is typically available to lions eating grazing antelopes?",
                "steps": [
                    "Antelope (primary consumer) receives ~10% of 5,000 kJ = 500 kJ.",
                    "Lion (secondary consumer) receives ~10% of 500 kJ = 50 kJ.",
                ],
                "answer": "≈ 50 kJ",
            }
        ],
        summary=(
            "Food webs and nutrient cycles keep Ethiopian ecosystems resilient when biodiversity is protected."
        ),
        takeaways=[
            "Only producers convert solar light directly into food energy.",
            "Energy flows one-way; matter (carbon, nitrogen, water) cycles continuously.",
        ],
    ),

    # =========================================================================
    # CHEMISTRY (GRADES 9–12)
    # =========================================================================
    "atomic structure and subatomic particles": _note(
        overview=(
            "Atomic structure explains why elements behave differently, how isotopes differ in mass, and how electrons fill energy shells."
        ),
        key_concepts=[
            "Atomic number Z = number of protons (defines the chemical element uniquely).",
            "Mass number A = protons + neutrons; thus neutrons N = A − Z.",
            "Isotopes have the same Z (identical chemical behavior) but different neutron counts N and mass numbers A.",
            "Principal shell n holds up to 2n² electrons (2, 8, 18, 32).",
        ],
        definitions=[
            {
                "term": "Isotopes",
                "amharic": "አይሶቶፖች",
                "definition": "Atoms of the same element sharing atomic number Z while differing in mass number A (e.g., ¹²C and ¹⁴C).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Atomic Notation ᴬ_Z X",
                "expression": "Protons = Z   |   Neutrons = A − Z   |   Shell capacity = 2n²",
                "note": "Cations (+ charge) lost electrons; anions (− charge) gained electrons.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Subatomic Particle Count",
                "problem": "Determine protons, neutrons, and electrons in ²³₁₁Na⁺.",
                "steps": [
                    "Atomic number Z = 11 ⇒ 11 protons.",
                    "Neutrons = A − Z = 23 − 11 = 12 neutrons.",
                    "+1 charge means 1 electron lost ⇒ 11 − 1 = 10 electrons.",
                ],
                "answer": "11 protons, 12 neutrons, 10 electrons",
            }
        ],
        summary=(
            "Atomic number Z determines element identity; outer valence electrons govern bonding."
        ),
        takeaways=[
            "Protons = Z never changes during chemical reactions.",
            "Average atomic mass weights each isotope by natural percent abundance.",
        ],
    ),
    "periodic classification of elements": _note(
        overview=(
            "The Periodic Table organizes elements into periods (rows) and groups (columns) so chemical trends can be predicted directly from electron configuration."
        ),
        key_concepts=[
            "Modern Periodic Law arranges elements by increasing atomic number Z.",
            "Elements in the same vertical group share the same valence electron count and similar chemical reactivity.",
            "Across a period (left → right): atomic radius decreases while ionization energy and electronegativity increase.",
            "Down a group (top → bottom): atomic radius increases due to added shells while ionization energy decreases.",
        ],
        definitions=[
            {
                "term": "Ionization Energy",
                "amharic": "አዮን መፍጠሪያ ኃይል",
                "definition": "Minimum energy needed to remove the outermost electron from a gaseous atom.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Periodic Trends Summary",
                "expression": "Across Period → : Radius ↓, Ionization Energy ↑, Electronegativity ↑\nDown Group ↓ : Radius ↑, Ionization Energy ↓, Metallic Character ↑",
                "note": "Noble gases (Group VIIIA) have full octets and very high stability.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Comparing Atomic Size",
                "problem": "Which atom is larger: Sodium (Z = 11, Period 3) or Chlorine (Z = 17, Period 3)?",
                "steps": [
                    "Both Na and Cl have electrons across 3 principal shells (Period 3).",
                    "Cl has higher nuclear charge (+17 vs +11), pulling the 3 shells tighter inward.",
                ],
                "answer": "Sodium (Na) has a larger atomic radius than Chlorine (Cl).",
            }
        ],
        summary=(
            "Valence electron count predicts group chemistry; shell count and nuclear charge explain size and ionization trends."
        ),
        takeaways=[
            "Period number = number of occupied electron shells.",
            "Fluorine (F) is the most electronegative element.",
        ],
    ),
    "chemical bonding: ionic and covalent": _note(
        overview=(
            "Chemical bonds join atoms into molecules and crystals so atoms attain stable noble-gas octets."
        ),
        key_concepts=[
            "Ionic bonding transfers valence electrons from metals (low IE) to non-metals (high EN), forming electrostatic crystal lattices (e.g., NaCl).",
            "Covalent bonding shares electron pairs between non-metal atoms (e.g., H₂O, CO₂, CH₄).",
            "Polar covalent bonds arise when bonded atoms differ moderately in electronegativity (e.g., O–H).",
        ],
        definitions=[
            {
                "term": "Octet Rule",
                "amharic": "የስምንት ኤሌክትሮን ሕግ",
                "definition": "Main-group atoms tend to gain, lose, or share electrons to achieve 8 valence electrons (2 for H/He).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Electronegativity Difference Guide",
                "expression": "ΔEN ≥ 1.7 → Ionic  |  0.4 < ΔEN < 1.7 → Polar Covalent  |  ΔEN ≤ 0.4 → Nonpolar Covalent",
                "note": "Ionic solids conduct electricity ONLY when molten or dissolved in water (mobile ions)!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Predicting Bond Type & Formula",
                "problem": "Predict the bond type and compound formula between Magnesium (Group IIA) and Fluorine (Group VIIA).",
                "steps": [
                    "Mg loses 2 valence electrons to form Mg²⁺; each F gains 1 electron to form F⁻.",
                    "Two F⁻ ions balance one Mg²⁺ ion across electrostatic attraction.",
                ],
                "answer": "Ionic bond, formula MgF₂",
            }
        ],
        summary=(
            "Metal + non-metal favors ionic electron transfer; non-metal + non-metal favors covalent electron sharing."
        ),
        takeaways=[
            "Ionic compounds have high melting points and form brittle crystals.",
            "Molecular covalent compounds generally have lower melting points and do not conduct electricity.",
        ],
    ),
    "the mole concept and molar mass": _note(
        overview=(
            "The mole bridges invisible atomic counts to weighable laboratory grams in chemical stoichiometry."
        ),
        key_concepts=[
            "One mole of any substance contains Avogadro's constant N_A = 6.022 × 10²³ particles.",
            "Molar mass M (g/mol) numerically equals atomic or molecular mass in amu.",
            "One mole of any ideal gas at STP (0 °C, 1 atm) occupies 22.4 L.",
        ],
        definitions=[
            {
                "term": "Avogadro's Number (N_A)",
                "amharic": "የአቮጋድሮ ቁጥር",
                "definition": "6.022 × 10²³ elementary entities (atoms, molecules, ions) per mole.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Mole Conversion Triangle",
                "expression": "n = m / M   |   N = n · N_A   |   V_STP = n · 22.4 L",
                "note": "Always compute Molar Mass M by summing atomic masses from the Periodic Table.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Grams to Moles & Molecules",
                "problem": "How many moles and molecules are in 88 g of CO₂ (C = 12, O = 16)?",
                "steps": [
                    "Molar mass M(CO₂) = 12 + 2(16) = 44 g/mol.",
                    "Moles n = 88 g / 44 g/mol = 2.0 mol.",
                    "Molecules N = 2.0 × 6.022×10²³ = 1.2044 × 10²⁴ molecules.",
                ],
                "answer": "2.0 mol; 1.204 × 10²⁴ molecules",
            }
        ],
        summary=(
            "Convert grams to moles first (n = m/M) before finding particle counts or gas volumes."
        ),
        takeaways=[
            "Check diatomic elements (H₂, N₂, O₂, F₂, Cl₂, Br₂, I₂) when computing molar mass.",
            "Molar volume at STP (22.4 L/mol) applies strictly to gases.",
        ],
    ),
    "stoichiometry and limiting reactants": _note(
        overview=(
            "Stoichiometry predicts exact reactant amounts needed and maximum theoretical product yields from balanced chemical equations."
        ),
        key_concepts=[
            "Balanced chemical equations reflect molar ratios between reactants and products—never gram ratios!",
            "The limiting reactant is consumed completely first and determines maximum theoretical product yield.",
            "Percent yield compares actual lab yield against theoretical yield.",
        ],
        definitions=[
            {
                "term": "Limiting Reactant",
                "amharic": "ገዳቢ ግብዓት",
                "definition": "Reactant producing the smallest molar amount of product, halting the reaction once exhausted.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Yield & Mole-Ratio Recipe",
                "expression": "Step 1: Balance Eq  →  Step 2: Moles = m/M  →  Step 3: % Yield = (Actual / Theoretical) × 100%",
                "note": "Compare (moles available / stoichiometric coefficient) to spot the limiting reactant immediately.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Limiting Reactant",
                "problem": "In 2H₂ + O₂ → 2H₂O, you mix 3 mol H₂ with 2 mol O₂. Find limiting reactant and moles of H₂O formed.",
                "steps": [
                    "Check mole/coefficient ratio: H₂ = 3/2 = 1.5; O₂ = 2/1 = 2.0.",
                    "1.5 < 2.0 ⇒ H₂ is the limiting reactant (O₂ is in excess by 0.5 mol).",
                    "From 2:2 ratio, 3 mol H₂ produces 3 mol H₂O.",
                ],
                "answer": "Limiting: H₂; Yield: 3 mol H₂O",
            }
        ],
        summary=(
            "Always convert masses to moles, divide by balanced coefficients to spot the limiting reactant, and scale product moles accordingly."
        ),
        takeaways=[
            "Never balance an equation by changing chemical subscripts—adjust only front coefficients.",
            "Actual yield is always ≤ theoretical yield (≤ 100%).",
        ],
    ),
    "acids, bases, and the ph scale": _note(
        overview=(
            "Acid–base chemistry controls digestion, agriculture, soil pH management in Ethiopia, and industrial neutralization."
        ),
        key_concepts=[
            "Brønsted–Lowry acids donate protons (H⁺); bases accept protons.",
            "Neutral water at 25 °C has [H⁺] = [OH⁻] = 1.0 × 10⁻⁷ M, giving pH = 7.",
            "Each 1-unit drop in pH multiplies acidity [H⁺] by 10×!",
        ],
        definitions=[
            {
                "term": "Neutralization",
                "amharic": "ማለዘብ (Acid + Base)",
                "definition": "Reaction of an acid with a base forming salt and water: H⁺ + OH⁻ → H₂O.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "pH, pOH & Water Ion Product (25 °C)",
                "expression": "pH = −log₁₀[H⁺]   |   pH + pOH = 14   |   [H⁺][OH⁻] = 1.0 × 10⁻¹⁴",
                "note": "pH < 7 = acidic, pH = 7 = neutral, pH > 7 = basic/alkaline.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Computing pH & pOH",
                "problem": "Calculate the pH and pOH of a 0.001 M HCl solution (strong monoprotic acid).",
                "steps": [
                    "Strong acid dissociates completely: [H⁺] = 1.0 × 10⁻³ M.",
                    "pH = −log₁₀(10⁻³) = 3.0.",
                    "pOH = 14 − 3.0 = 11.0.",
                ],
                "answer": "pH = 3.0, pOH = 11.0 (acidic)",
            }
        ],
        summary=(
            "Negative base-10 logarithms turn tiny molarities into an intuitive 0–14 pH scale."
        ),
        takeaways=[
            "Lower pH = stronger acidity / higher [H⁺].",
            "Blue litmus turns red in acid; red litmus turns blue in base.",
        ],
    ),
    "chemical kinetics and reaction rates": _note(
        overview=(
            "Chemical kinetics examines how fast reactions proceed and how temperature, concentration, surface area, and catalysts control reaction rates."
        ),
        key_concepts=[
            "Collision Theory requires molecules to collide with proper orientation AND energy ≥ activation energy E_a.",
            "Raising temperature, increasing concentration, or grinding solids into powder raises collision frequency.",
            "Catalysts speed up BOTH forward and reverse rates equally by providing a lower-E_a pathway without being consumed.",
        ],
        definitions=[
            {
                "term": "Activation Energy (E_a)",
                "amharic": "የምላሽ መነሻ ኃይል",
                "definition": "Minimum kinetic energy colliding reactants need to reach the transition state.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Experimental Rate Law",
                "expression": "Rate = k [A]ᵐ [B]ⁿ   |   Overall Order = m + n",
                "note": "Reaction orders m and n are determined from experimental data—NOT automatically from balanced coefficients!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Finding Rate Order",
                "problem": "In Rate = k[A]ᵐ, doubling [A] makes the reaction rate 4× faster. Find m.",
                "steps": [
                    "Set up ratio: 2ᵐ = 4.",
                    "Solve: m = 2 (second-order with respect to A).",
                ],
                "answer": "Second order (m = 2)",
            }
        ],
        summary=(
            "Catalysts lower activation energy E_a without altering total enthalpy change ΔH."
        ),
        takeaways=[
            "Rate constant k increases rapidly with temperature.",
            "Catalysts do NOT change the final equilibrium position—they reach equilibrium faster.",
        ],
    ),
    "chemical equilibrium and le chatelier's principle": _note(
        overview=(
            "Many industrial reactions (such as ammonia synthesis) are reversible and settle into dynamic equilibrium unless disturbed."
        ),
        key_concepts=[
            "At equilibrium, forward reaction rate equals reverse reaction rate and macroscopic concentrations stay constant.",
            "Le Chatelier's Principle: a disturbed equilibrium shifts to counteract the applied change.",
            "Only TEMPERATURE changes the numerical value of equilibrium constant K_c or K_p.",
        ],
        definitions=[
            {
                "term": "Dynamic Equilibrium",
                "amharic": "ተለዋዋጭ ሚዛን",
                "definition": "Balanced state where forward and reverse reactions continue at equal non-zero speeds.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Equilibrium Constant K_c (aA + bB ⇌ cC + dD)",
                "expression": "K_c = ([C]ᶜ [D]ᵈ) / ([A]ᵃ [B]ᵇ)   (Exclude pure solids & liquids!)",
                "note": "K_c ≫ 1 favors products; K_c ≪ 1 favors reactants.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Le Chatelier Shift",
                "problem": "For exothermic N₂(g) + 3H₂(g) ⇌ 2NH₃(g) + heat, what happens if pressure increases?",
                "steps": [
                    "Count gas moles: 1 + 3 = 4 mol gas on left vs. 2 mol gas on right.",
                    "Higher pressure shifts equilibrium toward fewer gas moles ⇒ right (more NH₃).",
                ],
                "answer": "Shifts right toward NH₃ product.",
            }
        ],
        summary=(
            "Le Chatelier's Principle predicts direction of shift under changes in concentration, gas pressure, and temperature."
        ),
        takeaways=[
            "Pure solids (s) and liquids (l) are omitted from K_c.",
            "Raising temperature favors the endothermic direction.",
        ],
    ),
    "organic chemistry: functional groups and nomenclature": _note(
        overview=(
            "Organic chemistry studies carbon compounds whose chemical behavior is controlled by characteristic functional groups and systematic IUPAC names."
        ),
        key_concepts=[
            "Carbon forms 4 covalent bonds (chains, rings, single/double/triple bonds).",
            "Hydrocarbons classify as alkanes (CₙH₂ₙ₊₂), alkenes (CₙH₂ₙ), alkynes (CₙH₂ₙ₋₂), or aromatics.",
            "Functional groups determine class: −OH (alcohol), −CHO (aldehyde), −CO− (ketone), −COOH (carboxylic acid), −COO− (ester).",
        ],
        definitions=[
            {
                "term": "Homologous Series",
                "amharic": "ተመሳሳይ ኦርጋኒክ ተከታታይ",
                "definition": "Family of organic compounds sharing the same functional group where successive members differ by −CH₂−.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "IUPAC Naming Steps",
                "expression": "1) Longest chain containing principal group → 2) Number from end closest to principal group → 3) Prefix + Root + Suffix",
                "note": "Principal suffixes: −ane (alkane), −ene (alkene), −ol (alcohol), −oic acid (carboxylic acid).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Naming & Classifying",
                "problem": "Classify and name CH₃–CH(CH₃)–CH₂–OH.",
                "steps": [
                    "Longest chain holding −OH has 3 carbons (propan-) ⇒ suffix −ol.",
                    "Number from −OH carbon as C1 ⇒ methyl branch sits on C2.",
                ],
                "answer": "2-methylpropan-1-ol (an alcohol)",
            }
        ],
        summary=(
            "Functional groups give organic molecules predictable polarity, boiling points, and reaction pathways."
        ),
        takeaways=[
            "Carboxylic acids + alcohols react to form fruity-smelling esters + water (esterification).",
            "Hydrogenation converts unsaturated alkenes into saturated alkanes.",
        ],
    ),
    "electrochemistry and galvanic cells": _note(
        overview=(
            "Electrochemistry connects oxidation-reduction (redox) electron transfers to batteries, electroplating, and corrosion protection."
        ),
        key_concepts=[
            "OIL RIG: Oxidation Is Loss of electrons; Reduction Is Gain of electrons.",
            "AN OX, RED CAT: Oxidation always occurs at the Anode; Reduction always occurs at the Cathode.",
            "A galvanic (voltaic) cell runs spontaneously (E°_cell > 0); an electrolytic cell requires external voltage.",
        ],
        definitions=[
            {
                "term": "Salt Bridge",
                "amharic": "የጨው ድልድይ",
                "definition": "Tube of inert ions maintaining electrical neutrality across galvanic half-cells without mixing bulk solutions.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Standard Cell Potential",
                "expression": "E°_cell = E°_cathode(reduction) − E°_anode(reduction)",
                "note": "Electrons always travel through the external wire from Anode → Cathode!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Zinc–Copper Daniell Cell",
                "problem": "Given E°(Cu²⁺/Cu) = +0.34 V and E°(Zn²⁺/Zn) = −0.76 V, find the anode, cathode, and E°_cell.",
                "steps": [
                    "Higher reduction potential (+0.34 V) reduces at the cathode (Cu); Zn oxidizes at the anode.",
                    "E°_cell = +0.34 V − (−0.76 V) = +1.10 V > 0 (spontaneous).",
                ],
                "answer": "Anode: Zn; Cathode: Cu; E°_cell = +1.10 V",
            }
        ],
        summary=(
            "Subtracting standard reduction potential of anode from cathode immediately verifies voltage and spontaneity."
        ),
        takeaways=[
            "Anode mass decreases in galvanic cells as metal oxidizes into solution.",
            "E°_cell > 0 indicates a spontaneous battery reaction.",
        ],
    ),

    # =========================================================================
    # BIOLOGY (GRADES 9–12)
    # =========================================================================
    "the cell: structure and function": _note(
        overview=(
            "Cells are the fundamental units of all living organisms—from unicellular bacteria to complex plants and humans."
        ),
        key_concepts=[
            "Cell Theory: all living things are composed of cells, cells are the basic unit of life, and all cells arise from pre-existing cells.",
            "Prokaryotes (bacteria) lack a membrane-bound nucleus; eukaryotes (plants, animals, fungi, protists) have membrane-bound organelles.",
            "Mitochondria generate ATP via cellular respiration; ribosomes synthesize proteins.",
        ],
        definitions=[
            {
                "term": "Mitochondrion",
                "amharic": "ማይቶኮንድሪያ (የሴል ኃይል ፋብሪካ)",
                "definition": "Double-membraned organelle responsible for aerobic ATP energy production.",
            },
            {
                "term": "Chloroplast",
                "amharic": "ክሎሮፕላስት",
                "definition": "Plant and algal organelle containing chlorophyll that performs photosynthesis.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Plant vs. Animal Cell Distinctions",
                "expression": "Plant ONLY: Cellulose Cell Wall, Chloroplasts, Large Central Vacuole   |   Animal: Centrioles & Lysosomes",
                "note": "Both plant and animal cells contain nucleus, plasma membrane, mitochondria, ER, Golgi, and ribosomes!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Microscope Organelle Identification",
                "problem": "Under a microscope, a cell shows a rigid rectangular wall, green oval structures, and a large central sac. Classify it.",
                "steps": [
                    "Rigid outer boundary = cellulose cell wall.",
                    "Green ovals = chloroplasts; large central sac = vacuole.",
                ],
                "answer": "Eukaryotic plant cell",
            }
        ],
        summary=(
            "Eukaryotic cells compartmentalize metabolism inside specialized organelles so incompatible reactions run efficiently."
        ),
        takeaways=[
            "Ribosomes have no membrane and exist in BOTH prokaryotes and eukaryotes.",
            "Do not forget plants also have mitochondria—they respire too!",
        ],
    ),
    "cell biology: plant vs. animal cells": _note(
        overview=(
            "Comparing eukaryotic plant and animal cells reveals how structure directly reflects lifestyle—rigid photosynthesis vs. flexible motility."
        ),
        key_concepts=[
            "Cellulose cell walls provide structural rigidity and protect plant cells from bursting when absorbing water.",
            "Animal cells lack cell walls, enabling flexible shapes, nerve signaling, and muscle contraction.",
        ],
        definitions=[
            {
                "term": "Turgor Pressure",
                "amharic": "የሴል ውስጣዊ ግፊት",
                "definition": "Outward water pressure of the central vacuole against the plant cell wall, keeping leaves upright.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Microscopy Magnification",
                "expression": "Total Magnification = Eyepiece × Objective   |   Actual Size = Image Size / Magnification",
                "note": "1 mm = 1,000 μm (micrometers).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Calculating Actual Cell Size",
                "problem": "A cheek cell image measures 12 mm under 400× magnification. Find its actual diameter in μm.",
                "steps": [
                    "Convert 12 mm = 12,000 μm.",
                    "Actual size = 12,000 / 400 = 30 μm.",
                ],
                "answer": "30 μm",
            }
        ],
        summary=(
            "Plant walls and chloroplasts support autotrophic growth; centrioles and flexible membranes aid animal division and movement."
        ),
        takeaways=[
            "Mitochondria = energy (ATP); Golgi = packaging & secretion; Ribosome = protein synthesis.",
        ],
    ),
    "cell membrane transport: diffusion & osmosis": _note(
        overview=(
            "Living cells constantly import nutrients and export wastes across a selectively permeable phospholipid bilayer."
        ),
        key_concepts=[
            "Diffusion moves solutes passively down their concentration gradient (High → Low) without ATP.",
            "Osmosis is the passive net diffusion of WATER across a semipermeable membrane toward higher solute concentration.",
            "Active transport uses ATP energy and protein pumps to move solutes AGAINST their gradient (Low → High).",
        ],
        definitions=[
            {
                "term": "Hypertonic / Hypotonic",
                "amharic": "ከፍተኛ እና ዝቅተኛ የጨው መጠን መፍትሄ",
                "definition": "Hypertonic outside shrinks cells (crenation/plasmolysis); hypotonic outside swells cells.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Water Movement Rule in Osmosis",
                "expression": "Water moves: Hypotonic (more free water) ──► Hypertonic (more solute)",
                "note": "In pure water (hypotonic), animal red blood cells can burst (lysis), while plant cells become turgid!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Potato Strip in Salt Water",
                "problem": "A fresh potato strip placed in concentrated 15% NaCl solution becomes limp and loses mass. Explain why.",
                "steps": [
                    "15% NaCl outside is hypertonic relative to potato cell sap.",
                    "Water exits the vacuoles by osmosis into the salty solution (plasmolysis).",
                ],
                "answer": "Hypertonic water loss caused loss of turgor and mass.",
            }
        ],
        summary=(
            "Passive diffusion and osmosis follow natural gradients for free; active transport spends ATP to climb steep gradients."
        ),
        takeaways=[
            "Osmosis specifically refers to solvent (water) transport across a selectively permeable membrane.",
            "Sodium–potassium pumps in neurons are classic examples of active transport.",
        ],
    ),
    "human digestive system and nutrients": _note(
        overview=(
            "Human digestion breaks insoluble food macromolecules mechanically and chemically into small soluble monomers absorbed into blood and lymph."
        ),
        key_concepts=[
            "Salivary amylase starts starch breakdown in the mouth; pepsin digests proteins in acidic stomach juice (HCl, pH ~2).",
            "Bile produced by the liver (stored in gallbladder) emulsifies fats into tiny droplets for pancreatic lipase.",
            "Tiny finger-like villi in the small intestine maximize surface area for nutrient absorption.",
        ],
        definitions=[
            {
                "term": "Peristalsis",
                "amharic": "የምግብ ቧንቧ መኮማተር እንቅስቃሴ",
                "definition": "Wave-like smooth muscle contractions propelling food through the esophagus and gut.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Enzyme → Substrate → End Product",
                "expression": "Amylase: Starch → Maltose  |  Protease/Pepsin: Protein → Amino Acids  |  Lipase: Lipid → Fatty Acids + Glycerol",
                "note": "Each enzyme requires an optimal pH (stomach pepsin ~2, intestinal trypsin/lipase ~8).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Tracing Digestion of Injera & Egg",
                "problem": "Where are starch (from teff injera) and protein (from egg) chemically digested?",
                "steps": [
                    "Teff starch starts in mouth (salivary amylase) and finishes in small intestine (pancreatic amylase & maltase → glucose).",
                    "Egg protein starts in stomach (pepsin) and finishes in small intestine (trypsin & peptidases → amino acids).",
                ],
                "answer": "Starch: mouth + small intestine; Protein: stomach + small intestine.",
            }
        ],
        summary=(
            "The small intestine completes enzymatic digestion and absorbs nearly all nutrients via richly vascularized villi."
        ),
        takeaways=[
            "Bile is NOT an enzyme—it physically emulsifies fats.",
            "The large intestine primarily absorbs water and electrolytes.",
        ],
    ),
    "photosynthesis explained": _note(
        overview=(
            "Photosynthesis powers almost all life on Earth by capturing solar photons inside green chloroplasts to synthesize glucose and release oxygen."
        ),
        key_concepts=[
            "Light-dependent reactions inside thylakoid membranes split H₂O, releasing O₂ and producing ATP + NADPH.",
            "The Calvin Cycle (light-independent) inside the stroma fixes CO₂ into glucose using ATP + NADPH.",
            "Limiting factors of photosynthesis rate include light intensity, CO₂ concentration, and temperature.",
        ],
        definitions=[
            {
                "term": "Chlorophyll",
                "amharic": "ክሎሮፊል",
                "definition": "Green photosynthetic pigment absorbing red and blue light while reflecting green.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Overall Balanced Photosynthesis Equation",
                "expression": "6 CO₂ + 6 H₂O + Light Energy ──► C₆H₁₂O₆ + 6 O₂",
                "note": "Notice oxygen gas (O₂) released comes from splitting WATER (H₂O), not from CO₂!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Limiting Factor Plateau",
                "problem": "A pondweed's oxygen bubbling stops increasing even as lamp brightness rises at 15 °C. Give two possible limiting factors.",
                "steps": [
                    "Light is no longer limiting because extra brightness produces no change.",
                    "Either low CO₂ availability or cool enzyme temperature (15 °C) is capping the Calvin Cycle.",
                ],
                "answer": "CO₂ concentration or temperature.",
            }
        ],
        summary=(
            "Photosynthesis converts solar energy, CO₂, and water into chemical carbohydrates while replenishing atmospheric O₂."
        ),
        takeaways=[
            "Light reactions occur in thylakoids; Calvin Cycle occurs in stroma.",
            "Excess heat above ~40 °C denatures photosynthetic enzymes, dropping rate sharply.",
        ],
    ),
    "respiration and energy": _note(
        overview=(
            "Cellular respiration extracts usable ATP energy from glucose inside living cells across animals, plants, and microbes."
        ),
        key_concepts=[
            "Aerobic respiration requires oxygen and breaks glucose completely to CO₂ and H₂O, yielding ~32–38 ATP.",
            "Anaerobic fermentation runs without oxygen in cytoplasm, yielding only 2 ATP plus lactic acid (muscles) or ethanol + CO₂ (yeast).",
        ],
        definitions=[
            {
                "term": "ATP (Adenosine Triphosphate)",
                "amharic": "የሴል ኃይል ሞለኪዩል (ATP)",
                "definition": "Immediate cellular energy currency powering muscle contraction, active transport, and synthesis.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Aerobic vs. Anaerobic Equations",
                "expression": "Aerobic: C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + ~36 ATP\nMuscle Anaerobic: C₆H₁₂O₆ → 2 Lactic Acid + 2 ATP",
                "note": "Photosynthesis and aerobic respiration are complementary ecological energy partners!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Sprint Muscle Fatigue",
                "problem": "Why does a 400 m runner breathe heavily after finishing a race?",
                "steps": [
                    "Intense sprinting outpaces oxygen supply, forcing anaerobic lactic acid fermentation.",
                    "Extra post-race oxygen ('oxygen debt') is needed by the liver to break down accumulated lactic acid.",
                ],
                "answer": "To repay oxygen debt and clear lactic acid.",
            }
        ],
        summary=(
            "Oxygen unlocks ~18× more ATP per glucose molecule than anaerobic pathways."
        ),
        takeaways=[
            "Glycolysis splits 6-carbon glucose into two 3-carbon pyruvates in the cytoplasm.",
            "Yeast fermentation produces CO₂ (bread rising) and ethanol (tella/tej brewing).",
        ],
    ),
    "mendelian genetics and monohybrid crosses": _note(
        overview=(
            "Gregor Mendel discovered mathematical laws explaining how inherited traits pass predictably from parents to offspring."
        ),
        key_concepts=[
            "Dominant alleles (e.g., T) mask recessive alleles (t) in heterozygotes (Tt).",
            "Law of Segregation: allele pairs separate cleanly during meiosis so each gamete receives one allele.",
            "Crossing two heterozygotes (Tt × Tt) yields a 1:2:1 genotypic ratio and 3:1 phenotypic ratio.",
        ],
        definitions=[
            {
                "term": "Genotype vs. Phenotype",
                "amharic": "ዘረ-መል እና የሚታይ ባህሪ",
                "definition": "Genotype is the genetic allele combination (TT, Tt, tt); phenotype is the observable trait (tall/short).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Standard Monohybrid Heterozygous Cross (Aa × Aa)",
                "expression": "Genotypes: 1 AA : 2 Aa : 1 aa   |   Phenotypes: 3 Dominant : 1 Recessive",
                "note": "Test cross (unknown dominant × homozygous recessive aa) reveals whether the unknown parent is AA or Aa!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Punnett Square Prediction",
                "problem": "In peas, round seeds (R) dominate wrinkled (r). Cross Rr × rr and give offspring percentages.",
                "steps": [
                    "Rr produces gametes R, r; rr produces only r.",
                    "Offspring combinations: 50% Rr (round) and 50% rr (wrinkled).",
                ],
                "answer": "50% Round (Rr), 50% Wrinkled (rr)",
            }
        ],
        summary=(
            "Punnett squares predict exact Mendelian inheritance probabilities across single-gene traits."
        ),
        takeaways=[
            "Homozygous = identical alleles (AA or aa); Heterozygous = different alleles (Aa).",
            "Recessive phenotypes appear ONLY in homozygous recessive individuals (aa).",
        ],
    ),
    "ethiopian biodiversity and endemic wildlife": _note(
        overview=(
            "Ethiopia's dramatic elevation shifts—from Danakil lowlands to Bale and Semien alpine peaks—create unique ecosystems and remarkable endemic species."
        ),
        key_concepts=[
            "Endemic species occur naturally ONLY inside Ethiopia (e.g., Walia Ibex, Ethiopian Wolf, Mountain Nyala, Gelada Baboon, Prince Ruspoli's Turaco).",
            "Ethiopia is also a primary center of origin and genetic diversity for Arabica coffee (Coffea arabica), Teff, and Enset.",
            "In-situ conservation protects habitats in National Parks (Semien Mountains, Bale Mountains, Nechisar, Awash).",
        ],
        definitions=[
            {
                "term": "Endemic Species",
                "amharic": "በኢትዮጵያ ብቻ የሚገኝ ዝርያ",
                "definition": "A native plant or animal restricted exclusively to one geographic country or region.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Flagship Endemic Mammals & Parks",
                "expression": "Walia Ibex → Semien Mts  |  Ethiopian Wolf (Canis simensis) & Mountain Nyala → Bale Mts",
                "note": "Protecting highland Afro-alpine watersheds safeguards downstream agriculture and rivers.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Why Endemics Face High Risk",
                "problem": "Why is the Ethiopian Wolf (Canis simensis) especially vulnerable to habitat fragmentation?",
                "steps": [
                    "It is specialized for Afro-alpine grasslands above 3,000 m, found only in small isolated highland pockets.",
                    "Highland farming and rabies transmission from domestic dogs threaten these small sub-populations.",
                ],
                "answer": "Restricted high-altitude range plus disease/habitat pressure.",
            }
        ],
        summary=(
            "Conserving Ethiopia's endemic wildlife and crop gene pools protects global biological heritage."
        ),
        takeaways=[
            "In-situ = conservation in natural habitat; Ex-situ = zoos, botanical gardens, seed banks (EBI).",
        ],
    ),
    "biochemistry: proteins, lipids, and carbohydrates": _note(
        overview=(
            "Four classes of biological macromolecules—carbohydrates, lipids, proteins, and nucleic acids—build cells and drive enzymatic reactions."
        ),
        key_concepts=[
            "Monomers join via dehydration synthesis (condensation, releasing H₂O) and break via hydrolysis.",
            "Proteins fold into 3D shapes from 20 amino acids linked by peptide bonds; enzymes lower reaction activation energy E_a.",
            "Extreme heat or wrong pH denatures enzyme active sites permanently.",
        ],
        definitions=[
            {
                "term": "Active Site",
                "amharic": "የኢንዛይም መገናኛ ቦታ",
                "definition": "Specific 3D pocket on an enzyme where the substrate binds to undergo catalysis.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Macromolecule Building Blocks",
                "expression": "Starch ← Glucose  |  Protein ← Amino Acids (peptide bond)  |  Lipid ← Glycerol + 3 Fatty Acids",
                "note": "Biuret test detects proteins (violet); Iodine detects starch (blue-black); Benedict's detects reducing sugars.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Enzyme Temperature Curve",
                "problem": "Why does human salivary amylase work fastest at 37 °C but stop working at 80 °C?",
                "steps": [
                    "Up to 37 °C, faster molecular collisions raise reaction rate.",
                    "At 80 °C, hydrogen bonds unfold the protein's 3D active site (denaturation).",
                ],
                "answer": "Heat-induced denaturation destroys active-site shape.",
            }
        ],
        summary=(
            "Enzyme shape dictates catalytic function; structure and pH/temperature stability are inseparable."
        ),
        takeaways=[
            "Enzymes are reusable biological catalysts—they do not alter reaction equilibrium.",
        ],
    ),
    "biological macromolecules and enzyme action": _note(
        overview=(
            "Enzymes accelerate cellular biochemistry millions of times faster via Lock-and-Key and Induced-Fit substrate binding."
        ),
        key_concepts=[
            "Competitive inhibitors mimic the substrate and block the active site (overcome by raising [substrate]).",
            "Non-competitive inhibitors bind an allosteric site, changing active-site shape.",
        ],
        definitions=[
            {
                "term": "Induced Fit Model",
                "amharic": "ተለዋዋጭ የኢንዛይም መገጣጠም",
                "definition": "The enzyme active site slightly adjusts its shape around the bound substrate to stabilize the transition state.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Inhibition Comparison",
                "expression": "Competitive → Binds Active Site (high [S] helps)  |  Non-Competitive → Binds Allosteric Site (V_max drops)",
                "note": "Many coenzymes derive from essential dietary vitamins (e.g., B-complex, NAD⁺).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Distinguishing Inhibitors",
                "problem": "Adding extra substrate restores maximum enzyme speed. Was the inhibitor competitive or non-competitive?",
                "steps": [
                    "High substrate concentration outcompetes an inhibitor ONLY when both compete for the same active site.",
                ],
                "answer": "Competitive inhibitor.",
            }
        ],
        summary=(
            "Understanding active-site competition vs. allosteric shape changes explains metabolic regulation and pharmacology."
        ),
        takeaways=[
            "Competitive inhibitors raise apparent K_m without lowering V_max.",
        ],
    ),
    "cellular respiration and atp generation": _note(
        overview=(
            "Aerobic respiration extracts maximum ATP across three sequential stages: Glycolysis, the Krebs Cycle, and Oxidative Phosphorylation."
        ),
        key_concepts=[
            "1) Glycolysis (cytoplasm, anaerobic): Glucose → 2 Pyruvate + 2 net ATP + 2 NADH.",
            "2) Krebs (Citric Acid) Cycle (mitochondrial matrix): generates CO₂, 2 ATP, and electron carriers NADH + FADH₂.",
            "3) Electron Transport Chain (inner mitochondrial cristae): oxygen acts as the FINAL electron acceptor, driving ATP synthase (~28–34 ATP).",
        ],
        definitions=[
            {
                "term": "Chemiosmosis",
                "amharic": "ኬሚኦስሞሲስ",
                "definition": "Flow of H⁺ protons down an electrochemical gradient through ATP synthase to phosphorylate ADP into ATP.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Stage-by-Stage ATP Accounting",
                "expression": "Glycolysis (2 ATP) + Krebs Cycle (2 ATP) + ETC/Chemiosmosis (~28–34 ATP) ≈ 32–38 Total ATP",
                "note": "Without O₂ as the final electron acceptor, ETC backs up and only glycolysis (2 ATP) can run.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Role of Oxygen",
                "problem": "Why does cyanide or lack of oxygen stop ATP production inside mitochondria?",
                "steps": [
                    "Oxygen accepts spent electrons at Complex IV to form water (½O₂ + 2H⁺ + 2e⁻ → H₂O).",
                    "Blocking that final step halts electron transport, collapsing the H⁺ proton gradient.",
                ],
                "answer": "Oxygen is essential as the terminal electron acceptor of the ETC.",
            }
        ],
        summary=(
            "NADH and FADH₂ deliver high-energy electrons from food breakdown to power mitochondrial ATP synthesis."
        ),
        takeaways=[
            "Glycolysis occurs outside mitochondria in every cell type.",
            "Exhaled CO₂ originates from pyruvate oxidation and the Krebs Cycle.",
        ],
    ),
    "molecular genetics: central dogma of biology": _note(
        overview=(
            "The Central Dogma traces genetic information flow from nuclear DNA blueprints through mRNA transcripts to functional proteins."
        ),
        key_concepts=[
            "DNA uses base-pairing A–T and G–C; RNA substitutes Uracil (U) for Thymine (T).",
            "Transcription (nucleus): RNA polymerase reads DNA template 3′→5′ to synthesize complementary mRNA.",
            "Translation (ribosome): tRNA anticodons read mRNA codons (3 bases = 1 amino acid) using a universal genetic code.",
        ],
        definitions=[
            {
                "term": "Codon",
                "amharic": "ኮዶን (የሶስት ቤዝ ኮድ)",
                "definition": "A 3-nucleotide mRNA sequence specifying one amino acid or a stop signal (AUG = Start/Met).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Central Dogma & Base Pairing",
                "expression": "DNA ──(Transcription)──► mRNA ──(Translation)──► Polypeptide Protein\nDNA → RNA pairing: A → U,  T → A,  C → G,  G → C",
                "note": "DNA replication is semi-conservative (Meselson–Stahl): each new helix keeps one parent strand.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Transcribing DNA to mRNA",
                "problem": "Transcribe the DNA template strand 3′-TAC-GGA-ATT-5′ into mRNA and count codons.",
                "steps": [
                    "Pair T→A, A→U, C→G, G→C carefully.",
                    "TAC → AUG (Start), GGA → CCU, ATT → UAA (Stop).",
                ],
                "answer": "5′-AUG-CCU-UAA-3′ (3 codons)",
            }
        ],
        summary=(
            "Complementary base pairing preserves hereditary instructions accurately across cell divisions and protein synthesis."
        ),
        takeaways=[
            "AUG initiates translation; UAA, UAG, UGA signal stop.",
            "Point mutations can alter codons (silent, missense, or nonsense).",
        ],
    ),
    "molecular genetics: central dogma and protein synthesis": _note(
        overview=(
            "From semi-conservative replication to post-transcriptional splicing, molecular genetics explains gene expression in eukaryotic cells."
        ),
        key_concepts=[
            "Helicase unwinds DNA; DNA polymerase III synthesizes new DNA 5′→3′ (leading continuously, lagging via Okazaki fragments).",
            "In eukaryotes, pre-mRNA removes non-coding introns and splices coding exons together before leaving the nucleus.",
        ],
        definitions=[
            {
                "term": "Exons vs. Introns",
                "amharic": "ኤክሶን እና ኢንትሮን",
                "definition": "Exons are expressed coding sequences kept in mature mRNA; introns are spliced out in the nucleus.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Chargaff's DNA Rule",
                "expression": "%A = %T   and   %G = %C   |   %Purines (A+G) = %Pyrimidines (T+C) = 50%",
                "note": "If a DNA sample contains 22% Adenine, it must contain 22% Thymine and 28% each of Guanine & Cytosine!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Chargaff Calculation",
                "problem": "A double-stranded DNA molecule has 18% Guanine. Find % Adenine.",
                "steps": [
                    "%C = %G = 18%, so G + C = 36%.",
                    "Remaining A + T = 100% − 36% = 64% ⇒ %A = 64% / 2 = 32%.",
                ],
                "answer": "32% Adenine",
            }
        ],
        summary=(
            "Every strand polarity (5′→3′) and base-pairing rule governs replication and mRNA processing cleanly."
        ),
        takeaways=[
            "New DNA and RNA strands ALWAYS elongate in the 5′ → 3′ direction.",
        ],
    ),
    "human nervous system and synaptic transmission": _note(
        overview=(
            "The nervous system coordinates rapid electrical impulses along neurons and chemical signaling across synapses."
        ),
        key_concepts=[
            "Resting membrane potential (~ −70 mV) is maintained by Na⁺/K⁺ ATPase pumps (3 Na⁺ out, 2 K⁺ in).",
            "Depolarization opens voltage-gated Na⁺ channels (+30 mV spike), followed by repolarization via K⁺ efflux.",
            "Myelin sheaths (Schwann cells) speed impulse conduction via saltatory jumping between Nodes of Ranvier.",
        ],
        definitions=[
            {
                "term": "Synapse",
                "amharic": "ሲናፕስ (የነርቭ መገናኛ)",
                "definition": "Microscopic junction where neurotransmitters (like acetylcholine) diffuse across the synaptic cleft from axon terminal to target cell.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Action Potential Sequence",
                "expression": "Resting (−70 mV) → Threshold (−55 mV) → Na⁺ Influx (Depolarization) → K⁺ Efflux (Repolarization)",
                "note": "Action potentials obey the All-or-None Law once threshold is reached!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Signal Direction at a Chemical Synapse",
                "problem": "Why do impulses cross a chemical synapse in only one direction?",
                "steps": [
                    "Neurotransmitter vesicles exist ONLY in the presynaptic axon terminal.",
                    "Specific receptors exist ONLY on the postsynaptic membrane.",
                ],
                "answer": "Vesicles are presynaptic and receptors are postsynaptic.",
            }
        ],
        summary=(
            "Electrical ion flows speed signals along axons, while chemical neurotransmitters allow fine integration at synapses."
        ),
        takeaways=[
            "Ca²⁺ influx triggers synaptic vesicle exocytosis.",
            "Reflex arcs process urgent signals in the spinal cord before reaching the brain.",
        ],
    ),
    "mechanisms of evolution and hardy-weinberg equilibrium": _note(
        overview=(
            "Population genetics tracks how allele frequencies shift over generations through natural selection, mutation, drift, and migration."
        ),
        key_concepts=[
            "Hardy–Weinberg Equilibrium serves as a null baseline: allele frequencies stay constant only when 5 strict conditions hold.",
            "Five conditions: (1) infinitely large population, (2) random mating, (3) no mutation, (4) no migration/gene flow, (5) no natural selection.",
            "Peppered moths, antibiotic resistance in bacteria, and Darwin's finches demonstrate directional natural selection.",
        ],
        definitions=[
            {
                "term": "Allele Frequency (p, q)",
                "amharic": "የዘረ-መል ተደጋጋሚነት",
                "definition": "Proportion of dominant allele (p) and recessive allele (q) in a gene pool, summing to p + q = 1.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Hardy–Weinberg Equations",
                "expression": "p + q = 1   |   p² + 2pq + q² = 1",
                "note": "Always find q FIRST from the recessive phenotype frequency (q²), then take √q² = q!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Carrier Frequency",
                "problem": "In a population in Hardy–Weinberg equilibrium, 9% (0.09) express a recessive trait. Find the carrier (2pq) percentage.",
                "steps": [
                    "Recessive phenotype frequency q² = 0.09 ⇒ q = √0.09 = 0.3.",
                    "Dominant allele frequency p = 1 − 0.3 = 0.7.",
                    "Heterozygous carriers 2pq = 2(0.7)(0.3) = 0.42 = 42%.",
                ],
                "answer": "42% carriers",
            }
        ],
        summary=(
            "Starting from q² makes Hardy–Weinberg population calculations straightforward on Grade 12 EUEE exams."
        ),
        takeaways=[
            "Natural selection acts directly on phenotypes, changing population allele frequencies over generations.",
        ],
    ),

    # =========================================================================
    # ENGLISH & AMHARIC LANGUAGES
    # =========================================================================
    "tenses and auxiliary verbs in context": _note(
        overview=(
            "Accurate tense selection expresses exact timing, duration, and completion across English reading and essay writing."
        ),
        key_concepts=[
            "Present simple expresses routines and scientific facts; present continuous captures actions happening right now.",
            "Auxiliary verbs (be, do, have) form questions, negatives, passive voice, and continuous/perfect aspects.",
            "Subject-verb agreement requires singular subjects to match singular verbs (e.g., 'She studies', not 'She study').",
        ],
        definitions=[
            {
                "term": "Auxiliary Verb",
                "amharic": "ረዳት ግስ",
                "definition": "A helping verb (do/does/did, am/is/are, have/has/had) paired with a main verb.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Core Tense Formulas",
                "expression": "Simple: V₁/V₂  |  Continuous: be + V-ing  |  Perfect: have/has/had + V₃ (past participle)",
                "note": "After 'did' or 'didn't' in questions/negatives, always return the main verb to base form V₁!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Fixing Tense & Auxiliary Errors",
                "problem": "Correct: 'Did Abebe went to library yesterday?'",
                "steps": [
                    "'Did' already carries the past tense marker.",
                    "Change 'went' back to base verb 'go' and add 'the'.",
                ],
                "answer": "'Did Abebe go to the library yesterday?'",
            }
        ],
        summary=(
            "Pairing the right auxiliary (be, do, have) with the matching verb participle guarantees grammatically clean sentences."
        ),
        takeaways=[
            "Use 'for' with durations (for 3 years) and 'since' with starting points (since 2022).",
        ],
    ),
    "reading comprehension and context clues": _note(
        overview=(
            "Context clues empower readers to unlock unfamiliar academic vocabulary during passages without needing a dictionary."
        ),
        key_concepts=[
            "Look for four clue types: Definition/Restatement (marked by 'means', dashes, or commas), Synonym, Antonym ('however', 'unlike'), and Examples ('such as').",
            "Identify the main idea in topic sentences before answering inference questions.",
        ],
        definitions=[
            {
                "term": "Inference",
                "amharic": "ፍንጭ ተኮር ድምዳሜ",
                "definition": "A logical conclusion drawn from passage evidence plus background reasoning rather than stated word-for-word.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "IDEAS Context Clue Strategy",
                "expression": "I-Inference  |  D-Definition  |  E-Example  |  A-Antonym  |  S-Synonym",
                "note": "Test your guessed meaning by substituting it back into the sentence to verify tone and grammar.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Antonym Clue",
                "problem": "'Unlike his loquacious sister who spoke nonstop, Dawit remained quiet.' What does 'loquacious' mean?",
                "steps": [
                    "The signal word 'Unlike' sets up an antonym contrast.",
                    "Opposite of 'quiet' + clue 'spoke nonstop' = talkative.",
                ],
                "answer": "Very talkative / chatty.",
            }
        ],
        summary=(
            "Contrast signals ('although', 'whereas', 'however') and examples clarify advanced words quickly."
        ),
        takeaways=[
            "Read the surrounding sentences—not just the single word in isolation.",
        ],
    ),
    "active and passive voice": _note(
        overview=(
            "Passive voice shifts focus from who performed an action onto the action or receiver—widely used in science lab reports and news."
        ),
        key_concepts=[
            "Active voice: Subject (agent) + Verb + Object ('The students planted trees').",
            "Passive voice: Object becomes Subject + (appropriate form of 'to be' + V₃ past participle) + [by agent].",
            "Only transitive verbs (verbs taking a direct object) can be transformed into passive voice.",
        ],
        definitions=[
            {
                "term": "Past Participle (V₃)",
                "amharic": "የተፈጸመ ግስ (V₃)",
                "definition": "Third principal part of a verb used in passive and perfect tenses (written, built, broken, planted).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Voice Conversion Template",
                "expression": "Active: S + V + O   ──►   Passive: O + [be (same tense)] + V₃ + (by S)",
                "note": "Keep the ORIGINAL tense: present continuous 'is writing' → 'is being written'; past 'wrote' → 'was written'.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Active to Passive",
                "problem": "Convert: 'Ethiopian engineers are building a solar microgrid.'",
                "steps": [
                    "Identify tense: present continuous ('are building'); object: 'a solar microgrid' (singular).",
                    "Use singular present continuous passive: 'is being built'.",
                ],
                "answer": "'A solar microgrid is being built by Ethiopian engineers.'",
            }
        ],
        summary=(
            "Matching the exact tense of 'to be' before V₃ preserves time meaning across active-passive conversions."
        ),
        takeaways=[
            "Passive always requires BE + V₃; never omit 'been' or 'being' in perfect/continuous passives.",
        ],
    ),
    "grammar: perfect tenses and passive voice": _note(
        overview=(
            "Perfect tenses connect earlier actions to present or past reference points and combine smoothly with passive constructions."
        ),
        key_concepts=[
            "Present perfect (have/has + V₃) links past actions or experiences to present relevance.",
            "Past perfect (had + V₃) marks the EARLIER of two past events.",
            "Passive perfect uses have/has/had + BEEN + V₃.",
        ],
        definitions=[
            {
                "term": "Past Perfect",
                "amharic": "ቀዳሚ ኃላፊ ጊዜ",
                "definition": "Tense formed with 'had + V₃' showing which past action finished before another past event.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Perfect Passive Forms",
                "expression": "Present Perfect Passive: has/have + been + V₃   |   Past Perfect Passive: had + been + V₃",
                "note": "Sequence check: 'When I arrived (past simple), the exam had already started (past perfect).'",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Combining Past Events",
                "problem": "Complete: 'By the time Selam reached the station, the train ___ (already/leave).'",
                "steps": [
                    "Train departure happened BEFORE Selam arrived ('reached' = past simple).",
                    "Use past perfect: had already left.",
                ],
                "answer": "had already left",
            }
        ],
        summary=(
            "Use 'had + V₃' for the earlier past event and insert 'been' for perfect passive."
        ),
        takeaways=[
            "Never pair present perfect with finished past time words like 'yesterday' or 'in 2018'—use past simple instead.",
        ],
    ),
    "paragraph organization and connectors": _note(
        overview=(
            "Clear paragraph unity and transition words help essays persuade readers and score top marks on writing exams."
        ),
        key_concepts=[
            "A unified paragraph contains: (1) Topic Sentence, (2) Supporting Evidence/Examples, (3) Concluding/Transition Sentence.",
            "Connectors signal logic: Addition (moreover, furthermore), Contrast (however, although, nevertheless), Cause/Result (therefore, consequently).",
        ],
        definitions=[
            {
                "term": "Coherence",
                "amharic": "የሃሳብ ተያያዥነት",
                "definition": "Logical flow of ideas where each sentence smoothly links to the next using pronouns and transition markers.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Paragraph Blueprint (TEEL)",
                "expression": "T-Topic Sentence → E-Explain → E-Evidence/Example → L-Link/Conclude",
                "note": "Avoid comma splices: put a semicolon or period before conjunctive adverbs (e.g., '...; however, ...').",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Choosing the Right Connector",
                "problem": "Fill the blank: 'Solar energy reduces carbon emissions; _____, initial panel installation requires investment.'",
                "steps": [
                    "Clause 1 states a benefit; Clause 2 states a contrasting challenge.",
                    "Select contrast transition: 'however' or 'nevertheless'.",
                ],
                "answer": "however",
            }
        ],
        summary=(
            "Every sentence inside a paragraph must directly support its topic sentence."
        ),
        takeaways=[
            "Use 'Although + Clause' vs. 'Despite + Noun/Verb-ing'—never write 'Although ... but'.",
        ],
    ),
    "direct and reported speech transformations": _note(
        overview=(
            "Reported (indirect) speech retells another speaker's words without quotation marks by adjusting tenses, pronouns, and time expressions."
        ),
        key_concepts=[
            "When the reporting verb is past ('said', 'told'), verbs backshift one step into the past.",
            "Pronouns shift based on speaker/listener perspective.",
            "Universal truths or ongoing scientific facts may retain present tense.",
        ],
        definitions=[
            {
                "term": "Tense Backshift",
                "amharic": "የጊዜ ወደኋላ ሽግግር",
                "definition": "Shifting present → past, past simple → past perfect, will → would, can → could after past reporting verbs.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Adverb & Tense Shifts",
                "expression": "now → then  |  today → that day  |  yesterday → the previous day  |  tomorrow → the next day",
                "note": "In reported questions, drop 'do/did' and restore normal Statement word order (Subject before Verb)!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Reporting a Question",
                "problem": "Convert: Hana asked me, 'Where did you buy this book yesterday?'",
                "steps": [
                    "Change question word order back to statement order (no 'did').",
                    "Backshift past simple 'did buy' → past perfect 'had bought'; 'you' → 'I'; 'this' → 'that'; 'yesterday' → 'the previous day'.",
                ],
                "answer": "Hana asked me where I had bought that book the previous day.",
            }
        ],
        summary=(
            "Watch three elements during every conversion: verb backshift, pronouns, and time/place words."
        ),
        takeaways=[
            "'said to + person' becomes 'told + person'; 'said' takes no direct person object.",
        ],
    ),
    "modal auxiliaries: ability, obligation & probability": _note(
        overview=(
            "Modal verbs (can, could, may, might, must, should, ought to) express obligation, advice, permission, and logical deduction."
        ),
        key_concepts=[
            "All pure modals take a bare infinitive (V₁) with NO '-s', NO 'to', and NO '-ing' (e.g., 'must study', not 'must to study').",
            "'Mustn't' forbids an action (prohibition); 'don't have to' means absence of necessity (optional).",
            "Past deduction or regret uses 'modal + have + V₃' (e.g., 'should have revised').",
        ],
        definitions=[
            {
                "term": "Prohibition vs. No Obligation",
                "amharic": "ክልከላ እና አማራጭ",
                "definition": "'Must not' prohibits an action completely; 'need not / don't have to' leaves it optional.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Modal Strength Scale",
                "expression": "Certainty/Obligation: must > should/ought to (advice) > may/might/could (possibility)",
                "note": "Use 'can't be' (NOT 'mustn't be') for negative logical certainty!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Logical Deduction",
                "problem": "Fill the blank: 'All lights are off and the door is locked; nobody _____ be inside.'",
                "steps": [
                    "Evidence makes being inside logically impossible.",
                    "Use negative certainty modal: 'can't'.",
                ],
                "answer": "can't",
            }
        ],
        summary=(
            "Separate 'mustn't' (forbidden) from 'don't have to' (unnecessary) and follow modals directly with base verb V₁."
        ),
        takeaways=[
            "Never write 'to' after can, could, may, might, must, or should.",
        ],
    ),
    "amharic sentence structure and punctuation (የአማርኛ ዓረፍተ ነገር እና ሥርዓተ ነጥብ)": _note(
        overview=(
            "የአማርኛ ሰዋስው መሰረታዊ የዓረፍተ ነገር አወቃቀር (SOV) እና ትክክለኛ የሥርዓተ ነጥብ አጠቃቀም ግልጽና ጽሑፋዊ መልዕክት ለማስተላለፍ ወሳኝ ናቸው።"
        ),
        key_concepts=[
            "የአማርኛ መደበኛ ዓረፍተ ነገር ቅደም ተከተል ባለቤት (Subject) + ተሳቢ (Object) + ማሰሪያ አንቀጽ (Verb) ወይም SOV ነው።",
            "የገለልተኛ ወይም የድርብ ዓረፍተ ነገር ግልጽነት በባለቤትና በማሰሪያ አንቀጽ ስምምነት (ቁጥር፣ ጾታ፣ መደብ) ይወሰናል።",
            "ሥርዓተ ነጥቦች የዓረፍተ ነገርን መቋጫ፣ እረፍት፣ ዝርዝርና ስሜት በግልጽ ያሳያሉ።",
        ],
        definitions=[
            {
                "term": "አራት ነጥብ (።)",
                "amharic": "መደምደሚያ ነጥብ",
                "definition": "የአንድ ሙሉ ሐተታ ዓረፍተ ነገር መጨረሻን የሚያመለክት ምልክት።",
            },
            {
                "term": "ነጠላ ሰረዝ (፣) እና ድርብ ሰረዝ (፤)",
                "amharic": "የእረፍትና የዝርዝር ምልክቶች",
                "definition": "ነጠላ ሰረዝ (፣) ተዘርዝረው የቀረቡ ቃላትን ሲለይ ድርብ ሰረዝ (፤) ሁለት ተዛማጅ ንዑስ ዓረፍተ ነገሮችን ያገናኛል።",
            },
        ],
        formulas_or_rules=[
            {
                "title": "የአማርኛ ዓረፍተ ነገር መዋቅር (SOV)",
                "expression": "ባለቤት (S) + ተሳቢ/ተጨማሪ (O) + ማሰሪያ አንቀጽ (V)\nምሳሌ፦ አበበ (S) መጽሐፉን (O) አነበበ (V)።",
                "note": "ጥያቄ ሲጠየቅ (?)፤ አድናቆት ወይም ድንጋጤ ሲገለጽ (!)፤ ንግግር ሲጠቀስ («...» ወይም \"...\") ይጠቀሙ።",
            },
        ],
        examples=[
            {
                "title": "ምሳሌ፦ ሥርዓተ ነጥብ እና SOV ማስተካከል",
                "problem": "«ተማሪዎች ደብተር እስክሪብቶ መጽሐፍ ይዘው ወደ ትምህርት ቤት ሄዱ» የሚለውን ዓረፍተ ነገር በትክክለኛ ሥርዓተ ነጥብ ጻፍ።",
                "steps": [
                    "ተዘርዝረው በቀረቡት ስሞች መካከል ነጠላ ሰረዝ (፣) ያስገቡ፦ ደብተር፣ እስክሪብቶ እና መጽሐፍ።",
                    "በዓረፍተ ነገሩ መጨረሻ ላይ አራት ነጥብ (።) ያኑሩ።",
                ],
                "answer": "ተማሪዎች ደብተር፣ እስክሪብቶ እና መጽሐፍ ይዘው ወደ ትምህርት ቤት ሄዱ።",
            }
        ],
        summary=(
            "የባለቤት-ተሳቢ-አንቀጽ ቅደም ተከተልና ትክክለኛ ሥርዓተ ነጥቦች (። ፣ ፤ ? !) የአማርኛ ጽሑፍን ግልጽና ሳቢ ያደርጋሉ።"
        ),
        takeaways=[
            "ማሰሪያ አንቀጽ ሁልጊዜ በባለቤቱ ጾታና ቁጥር መስማማት አለበት።",
            "ለዝርዝር ነጠላ ሰረዝ (፣)፣ ለዓረፍተ ነገር መዝጊያ አራት ነጥብ (።) ይጠቀሙ።",
        ],
    ),
    "reading comprehension and vocabulary (ምንባብ እና ቃላት አጠቃቀም)": _note(
        overview=(
            "ምንባብን በጥልቀት ማንበብ ዋናውን ሃሳብ፣ ደጋፊ ዝርዝሮችን እና የቃላትን ቀጥተኛና ፍካሬያዊ ፍች ለመለየት ያስችላል።"
        ),
        key_concepts=[
            "ቀጥተኛ (መዝገበ-ቃላዊ) ፍች የቃሉ መደበኛ ትርጉም ሲሆን ፍካሬያዊ ፍች ደግሞ በዐውደ-ጽሑፍ የሚገኝ ምሳሌያዊ ትርጉም ነው።",
            "የአንድ አንቀጽ ዋና ሃሳብ ብዙውን ጊዜ በመክፈቻ ወይም በመደምደሚያ ዓረፍተ ነገር ውስጥ ይገኛል።",
        ],
        definitions=[
            {
                "term": "ፍካሬያዊ ፍች",
                "amharic": "ምሳሌያዊ ትርጉም",
                "definition": "አንድ ቃል ከመደበኛ ትርጉሙ ውጭ በቅኔ፣ በምሳሌ ወይም በዐውደ ጽሑፍ የሚሰጠው የተለየ ፍች።",
            },
            {
                "term": "ተመሳሳይ እና ተቃራኒ ቃላት",
                "amharic": "ፍች-ተመሳሳይ እና ፍች-ተቃራኒ",
                "definition": "አንድ ዓይነት ትርጉም ያላቸው ተመሳሳይ (ምሳሌ፦ ደስታ/ሐሴት)፣ ተቃራኒ ትርጉም ያላቸው ደግሞ ተቃራኒ (ምሳሌ፦ ብርሃን/ጨለማ) ይባላሉ።",
            },
        ],
        formulas_or_rules=[
            {
                "title": "ምንባብ የመረዳት ደረጃዎች",
                "expression": "1) ርዕስና መክፈቻ መመልከት → 2) ቁልፍ ቃላትን በዐውድ መፍታት → 3) ዋና ሃሳብ ማጠቃለል",
                "note": "ያልተለመዱ ቃላትን ትርጉም ከፊትና ከኋላ ያሉ ዓረፍተ ነገሮችን በማንበብ መገመት ይቻላል።",
            },
        ],
        examples=[
            {
                "title": "ምሳሌ፦ ቀጥተኛና ፍካሬያዊ ፍች መለየት",
                "problem": "«ትዕግሥት መራራ ሥር ቢኖረውም ፍሬው ጣፋጭ ነው።» የሚለው ምሳሌ ምን ዓይነት ፍች አለው?",
                "steps": [
                    "«መራራ ሥር» እና «ጣፋጭ ፍሬ» በቃላት ደረጃ ተክልን ቢያመለክቱም እዚህ ላይ የጽናትን ውጤት በምሳሌ ያሳያሉ።",
                ],
                "answer": "ፍካሬያዊ ፍች — ትዕግሥት መጀመሪያ ቢከብድም ውጤቱ መልካም መሆኑን ያሳያል።",
            }
        ],
        summary=(
            "የቃላትን ቀጥተኛና ፍካሬያዊ ፍች በዐውደ-ጽሑፍ መረዳት የአማርኛ ፈተናዎችን በብቃት ለመመለስ ይረዳል።"
        ),
        takeaways=[
            "ከምንባብ ውጪ የራስ ግምት ከመስጠት ይልቅ በጽሑፉ ውስጥ በተሰጡ ማስረጃዎች ላይ ይመሥረቱ።",
        ],
    ),

    # =========================================================================
    # SOCIAL STUDIES, CITIZENSHIP, HISTORY, GEOGRAPHY, ECONOMICS & IT
    # =========================================================================
    "physical geography and landforms of ethiopia": _note(
        overview=(
            "Ethiopia's dramatic relief—high plateaus divided by the East African Rift Valley—shapes its climate zones, agriculture, and rivers."
        ),
        key_concepts=[
            "Ethiopia sits between ~3°N and 15°N in the Horn of Africa with elevations from −125 m (Kobar Sink/Danakil) to 4,533 m (Mount Ras Dashen).",
            "Three major physiographic divisions: Western Highlands & Lowlands, Southeastern Highlands & Lowlands, and the central Rift Valley.",
            "Altitude controls climate far more strongly than latitude alone, producing Bereha, Kolla, Woina Dega, Dega, and Wurch zones.",
        ],
        definitions=[
            {
                "term": "Great East African Rift Valley",
                "amharic": "ታላቁ ስምጥ ሸለቆ",
                "definition": "A tectonic fault depression slicing NE–SW through Ethiopia, containing lakes like Ziway, Langano, Hawassa, and Chamo.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Ethiopian Traditional Agro-Climatic Zones",
                "expression": "Wurch (>3200m) | Dega (2300–3200m) | Woina Dega (1500–2300m) | Kolla (500–1500m) | Bereha (<500m)",
                "note": "Woina Dega ('warm temperate highlands') hosts most cereal farming and urban centers!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Elevation & Farming",
                "problem": "Why does Addis Ababa (~2,350 m) feel cool year-round despite lying only 9° North of the Equator?",
                "steps": [
                    "Air temperature drops roughly 6.5 °C per 1,000 m rise in altitude (environmental lapse rate).",
                    "Addis Ababa's 2,350 m elevation places it in the Dega/upper Woina Dega cool zone.",
                ],
                "answer": "High elevation moderates tropical latitude temperatures.",
            }
        ],
        summary=(
            "Topography acts as Ethiopia's master climate and ecological regulator."
        ),
        takeaways=[
            "Mount Ras Dashen (4,533 m, Semien Mts) is Ethiopia's highest peak.",
            "Danakil/Dallol depression is one of the lowest and hottest places on Earth.",
        ],
    ),
    "physiography of ethiopia and the rift valley": _note(
        overview=(
            "Geologic uplift, volcanic flood basalts, and tectonic rifting formed Ethiopia's highland plateaus and lake-filled Rift floor."
        ),
        key_concepts=[
            "The Northwestern Plateau (Semien, Gojjam, Shewa, Tigray) is bisected by the deep Abay (Blue Nile) gorge.",
            "The Southeastern Plateau (Arsi-Bale Massif, Hararghe) slopes gently toward Somalia and the Indian Ocean.",
            "The Rift Valley tapers south into a string of freshwater and alkaline lakes.",
        ],
        definitions=[
            {
                "term": "Plateau",
                "amharic": "አምባ (ጠፍጣፋ ከፍተኛ መሬት)",
                "definition": "Extensive elevated flat-topped highland formed by ancient Cenozoic Trap volcanic lava flows.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Rift Valley Subdivisions in Ethiopia",
                "expression": "Afar Triangle (North) ──► Main Ethiopian Rift (Lakes Region) ──► Chew Bahir / Omo-Turkana Basin",
                "note": "Geothermal energy potential (e.g., Aluto-Langano, Corbetti) concentrates along the active Rift zone.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Identifying Rift Valley Lakes",
                "problem": "Name three natural lakes located directly inside Ethiopia's Main Rift Valley.",
                "steps": [
                    "Avoid Lake Tana (which sits in the Northwestern Plateau basin, not the Rift Valley).",
                    "Rift lakes include Lake Ziway, Lake Abijatta, Lake Shalla, Lake Langano, Lake Hawassa, Lake Abaya, and Lake Chamo.",
                ],
                "answer": "e.g., Ziway, Langano, Hawassa (Lake Tana is a highland crater/tectonic lake outside the Rift).",
            }
        ],
        summary=(
            "Distinguishing highland plateau features (Lake Tana, Semien Mts) from Rift Valley landforms is essential in Ethiopian Geography."
        ),
        takeaways=[
            "Ethiopia covers ~1.14 million km² in the Horn of Africa.",
        ],
    ),
    "drainage systems and river basins of ethiopia": _note(
        overview=(
            "Highland rainfall feeds radial river networks flowing outward into three major drainage systems, earning Ethiopia the title 'Water Tower of East Africa'."
        ),
        key_concepts=[
            "Western (Mediterranean) System: Abay (Blue Nile), Tekeze, Baro-Akobo—accounting for ~70% of annual water volume.",
            "Southeastern (Indian Ocean) System: Wabe Shebelle and Genale–Dawa.",
            "Rift Valley (Inland/Endorheic) System: Awash River (terminates in Lake Abbe) and Omo–Gibe (flows into Lake Turkana).",
        ],
        definitions=[
            {
                "term": "Endorheic (Inland) Drainage",
                "amharic": "ውስጣዊ የውሃ ፍሰት",
                "definition": "River system whose waters never reach an open ocean, emptying instead into inland lakes or deserts.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Major Ethiopian River Destinations",
                "expression": "Abay/Tekeze/Baro → Nile/Mediterranean  |  Genale/Shebelle → Indian Ocean  |  Awash → Lake Abbe",
                "note": "Wabe Shebelle is the longest river in Ethiopia by channel length, often vanishing in sandy coastal plains before the sea.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Hydroelectric Potential",
                "problem": "Why do Ethiopian rivers excel at hydroelectricity (e.g., GERD, Gilgel Gibe) yet pose challenges for large-ship navigation?",
                "steps": [
                    "Highland-to-lowland drops create steep gradients, waterfalls, and gorges—ideal for turbine pressure.",
                    "Those same rapids, waterfalls (Tis Abay), and seasonal flow swings block continuous ship navigation.",
                ],
                "answer": "Steep gradients + gorges generate hydro power but prevent ocean-to-highland shipping.",
            }
        ],
        summary=(
            "Highland elevation gives Ethiopian rivers enormous hydroelectric capacity alongside cross-border basin significance."
        ),
        takeaways=[
            "Abay originates near Gish Abay and flows through Lake Tana.",
            "Awash is Ethiopia's most utilized river for irrigated agriculture (sugar, cotton) and early hydro.",
        ],
    ),
    "constitutionalism and rule of law": _note(
        overview=(
            "Constitutionalism limits government power through a supreme written charter, protecting citizens' rights equally under law."
        ),
        key_concepts=[
            "A constitution defines state structure, citizens' fundamental rights, and checks and balances.",
            "Rule of law means EVERY person—including leaders, officials, and police—is subject to publicly known, fair laws.",
            "Separation of powers splits government into Legislative (law-making), Executive (enforcing), and Judiciary (interpreting).",
        ],
        definitions=[
            {
                "term": "Rule of Law",
                "amharic": "የሕግ የበላይነት",
                "definition": "Governance principle requiring accountable, impartial, and equal enforcement of supreme laws for all.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Three Branches of Government",
                "expression": "Legislature (Makes Laws) ↔ Executive (Implements Laws) ↔ Judiciary (Interprets & Reviews)",
                "note": "Independent courts guarantee constitutional rights against arbitrary power.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Supremacy Clause",
                "problem": "If a municipal regulation contradicts the national Constitution, which remains legally valid?",
                "steps": [
                    "The Constitution is the supreme law of the land.",
                    "Any subordinate law or decree inconsistent with it is null and void.",
                ],
                "answer": "The Constitution prevails.",
            }
        ],
        summary=(
            "Balanced branches and impartial rule of law safeguard democratic stability and human dignity."
        ),
        takeaways=[
            "No official stands above the law.",
            "Transparency and accountability build public trust in democratic institutions.",
        ],
    ),
    "constitutional principles and democratic governance": _note(
        overview=(
            "Democratic governance rests on popular sovereignty, peaceful elections, pluralism, and minority-rights protection."
        ),
        key_concepts=[
            "Popular sovereignty places ultimate political authority in the consent of citizens.",
            "Core democratic principles: free and fair elections, multi-party choice, press freedom, and minority protection.",
        ],
        definitions=[
            {
                "term": "Popular Sovereignty",
                "amharic": "የሕዝብ ሉዓላዊነት",
                "definition": "Doctrine that government derives all legitimate authority from the people.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Pillars of Democracy",
                "expression": "Popular Sovereignty + Rule of Law + Human Rights + Peaceful Transfer of Power",
                "note": "Majority rule must always respect minority constitutional protections.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Direct vs. Representative Democracy",
                "problem": "Why do modern populous nations practice representative rather than pure direct democracy?",
                "steps": [
                    "Millions of citizens cannot assemble daily to vote on every technical budget or bill.",
                    "Voters elect representatives accountable at regular elections.",
                ],
                "answer": "Scale and practical governance require elected representation.",
            }
        ],
        summary=(
            "Democracy combines majority decision-making with constitutional safeguards for all citizens."
        ),
        takeaways=[
            "Active civic participation keeps elected representatives accountable.",
        ],
    ),
    "citizenship rights and responsibilities": _note(
        overview=(
            "Active citizenship balances protected rights (freedoms and entitlements) with shared duties toward community and nation."
        ),
        key_concepts=[
            "Human rights are universal and inalienable from birth (life, dignity, freedom from torture); democratic rights link to civic participation (voting, association).",
            "Key civic responsibilities: obeying laws, paying fair taxes, protecting public property, environmental care, and tolerance.",
        ],
        definitions=[
            {
                "term": "Civic Responsibility",
                "amharic": "የዜግነት ግዴታ",
                "definition": "Ethical and legal obligations citizens fulfill to sustain a peaceful, prosperous society.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Rights–Responsibilities Balance",
                "expression": "My Freedom of Speech/Property ↔ Duty to Respect Others' Rights & Public Property",
                "note": "Paying taxes funds public schools, clinics, roads, and electricity.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Distinguishing Civic vs. Legal Duties",
                "problem": "Compare paying taxes with volunteering to plant community trees.",
                "steps": [
                    "Paying taxes is a mandatory legal duty enforceable by law.",
                    "Volunteering to plant trees is a voluntary civic virtue strengthening society.",
                ],
                "answer": "Taxes = legal obligation; Volunteering = civic virtue.",
            }
        ],
        summary=(
            "Rights thrive when citizens actively uphold the duties and respect that protect everyone."
        ),
        takeaways=[
            "Corruption undermines public development and rule of law.",
        ],
    ),
    "rights and civic responsibilities of citizens": _note(
        overview=(
            "Responsible citizens safeguard constitutional equality, resolve conflicts peacefully, and contribute to national development."
        ),
        key_concepts=[
            "Equality before the law forbids discrimination based on ethnicity, gender, religion, or social status.",
            "Civic engagement includes voting, community service (such as Green Legacy tree planting), and defending constitutional order.",
        ],
        definitions=[
            {
                "term": "Patriotism",
                "amharic": "አርበኝነት / የአገር ፍቅር",
                "definition": "Constructive devotion to one's country expressed through honesty, hard work, unity, and civic service.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Ethical Citizenship Core",
                "expression": "Tolerance + Honesty + Lawfulness + Community Service = National Progress",
                "note": "Peaceful dialogue resolves disputes without harming community cohesion.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Protecting Public Resources",
                "problem": "Why does damaging a school desk or public bus hurt every citizen?",
                "steps": [
                    "Public infrastructure is funded by taxpayers' money.",
                    "Repairing vandalism diverts funds away from textbooks, clean water, and healthcare.",
                ],
                "answer": "Public property belongs to everyone and supports shared progress.",
            }
        ],
        summary=(
            "Everyday integrity, tolerance, and care for shared resources define model citizenship."
        ),
        takeaways=[
            "Rights and duties are two sides of the same civic coin.",
        ],
    ),
    "early civilizations in the ethiopian region": _note(
        overview=(
            "Long before modern borders, northern Ethiopia hosted advanced kingdoms—Da'amat and Aksum—linking Africa, the Red Sea, and the Mediterranean."
        ),
        key_concepts=[
            "Pre-Aksumite Da'amat (centered around Yeha, ~8th–5th century BCE) constructed monumental stone temples and practiced irrigation.",
            "The Kingdom of Aksum (1st–8th century CE) rose into a world-ranking commercial empire trading ivory, gold, and spices via the port of Adulis.",
            "Aksum minted its own gold, silver, and bronze coins (starting under King Endubis), erected giant monolithic stelae, and adopted Christianity under King Ezana (~330 CE).",
        ],
        definitions=[
            {
                "term": "Adulis",
                "amharic": "አዱሊስ ወደብ",
                "definition": "Aksum's historic Red Sea port connecting Ethiopian trade to Egypt, Rome, Arabia, and India.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Timeline of Early Ethiopian Civilizations",
                "expression": "Da'amat (Yeha Temple) ──► Kingdom of Aksum (Stelae, Coins, Ge'ez Script, Ezana) ──► Zagwe Dynasty (Lalibela)",
                "note": "Persian thinker Mani ranked Aksum among the four great powers of the 3rd-century world alongside Rome, Persia, and China!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Significance of Aksumite Coinage",
                "problem": "What does King Endubis minting gold coins tell historians about Aksum?",
                "steps": [
                    "Gold coinage requires sovereign authority, advanced metallurgy, and thriving international commerce.",
                    "Inscriptions in Greek and Ge'ez prove active Red Sea trade and literacy.",
                ],
                "answer": "Economic prosperity, sovereignty, and global trade integration.",
            }
        ],
        summary=(
            "Aksum's engineering, Ge'ez literacy, and Red Sea diplomacy laid enduring cultural foundations in the Horn of Africa."
        ),
        takeaways=[
            "Yeha Temple is the oldest standing pre-Aksumite monument in Ethiopia.",
            "Aksum later welcomed early Muslim migrants (First Hijra, 615 CE).",
        ],
    ),
    "the kingdom of aksum: trade, stelae & coins": _note(
        overview=(
            "At its zenith, Aksum controlled Red Sea maritime corridors, carved the tallest single-stone obelisks of antiquity, and fostered Ge'ez literature."
        ),
        key_concepts=[
            "Monolithic stelae at Aksum served as royal funerary monuments showing multi-story Aksumite architecture.",
            "Aksum issued coins in gold, silver, and copper inscribed with cross/crescent symbols reflecting religious transition under King Ezana.",
            "Decline after the 7th century stemmed from disrupted Red Sea trade routes, environmental degradation, and internal shifts southward.",
        ],
        definitions=[
            {
                "term": "Ge'ez Script",
                "amharic": "የግዕዝ ፊደል",
                "definition": "Ancient abugida writing system developed in northern Ethiopia that remains the ancestor of Amharic and Tigrigna scripts.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Major Aksumite Achievements",
                "expression": "Architecture (Stelae) + Economy (Adulis & Coins) + Culture (Ge'ez & Vocalized Fidels)",
                "note": "King Ezana's trilingual stone inscriptions (Ge'ez, Sabaean, Greek) are priceless primary sources.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Causes of Aksum's Decline",
                "problem": "Summarize one external and one internal factor behind Aksum's decline.",
                "steps": [
                    "External: Red Sea trade shifted elsewhere and Adulis suffered destruction in the 7th–8th centuries.",
                    "Internal: Soil exhaustion around Aksum and rebellions reduced agricultural surplus.",
                ],
                "answer": "Loss of Red Sea trade control plus soil/agricultural strain.",
            }
        ],
        summary=(
            "Aksum left behind Africa's only indigenous classical script, monumental stonework, and lasting religious heritage."
        ),
        takeaways=[
            "Port of Adulis = Aksum's economic lifeline.",
        ],
    ),
    "hominid evolution: ethiopia the cradle of humankind": _note(
        overview=(
            "Ethiopia's Afar Rift and Omo Valley contain the world's richest fossil record documenting early human evolution."
        ),
        key_concepts=[
            "Australopithecus afarensis ('Lucy' / 'Dinknesh', ~3.2 million years old) discovered in Hadar (Afar) walked upright (bipedalism).",
            "Older fossils such as Ardipithecus ramidus ('Ardi', ~4.4 Ma) and Australopithecus anamensis trace even earlier origins.",
            "Middle Awash sites also yielded early Homo sapiens fossils (Herto, ~160,000 years old) and Oldowan stone tools.",
        ],
        definitions=[
            {
                "term": "Bipedalism",
                "amharic": "በሁለት እግር መራመድ",
                "definition": "Habitual upright walking on two legs, freeing hands for carrying and tool-making.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Key Ethiopian Hominid Timeline",
                "expression": "Ardipithecus (~4.4 Ma) → Lucy / Dinknesh (~3.2 Ma, Hadar) → Homo habilis/erectus (Tools) → Early Homo sapiens (Herto/Omo)",
                "note": "Ma = Millions of years ago.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Why 'Dinknesh' (Lucy) Was Revolutionary",
                "problem": "What did Lucy's pelvic and knee anatomy reveal about human evolution?",
                "steps": [
                    "Even with a relatively small brain size, Lucy's pelvis and femur angle proved upright walking.",
                    "This showed bipedalism evolved BEFORE large brain expansion.",
                ],
                "answer": "Bipedalism preceded large brain size.",
            }
        ],
        summary=(
            "Paleoanthropological evidence from Hadar, Middle Awash, and Omo makes Ethiopia the Cradle of Humankind."
        ),
        takeaways=[
            "Dinknesh (Lucy) belongs to Australopithecus afarensis (~3.2 Ma).",
        ],
    ),
    "human origins: the east african rift cradle": _note(
        overview=(
            "Volcanic ash layers inside the East African Rift allow radiometric dating of fossils with remarkable precision."
        ),
        key_concepts=[
            "Periodic volcanic eruptions preserved fossils cleanly in Afar sediments and enabled potassium–argon dating.",
            "Stone Age progression: Paleolithic (chipped hunting tools, fire) → Mesolithic → Neolithic (farming, pottery, permanent villages).",
        ],
        definitions=[
            {
                "term": "Neolithic Revolution",
                "amharic": "የኒዮሊቲክ የግብርና አብዮት",
                "definition": "Transition from nomadic hunting-gathering to settled agriculture and animal domestication.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Stone Age Progression",
                "expression": "Paleolithic (Old Stone: Hunter-Gatherer) → Mesolithic (Microliths) → Neolithic (Farming & Settlement)",
                "note": "Ethiopia independently domesticated highland crops such as teff, enset, dagussa, and coffee.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Impact of Agriculture",
                "problem": "How did Neolithic farming transform early societies?",
                "steps": [
                    "Reliable food surpluses allowed larger, settled populations.",
                    "Surpluses freed specialists (potters, weavers, builders) and sparked towns.",
                ],
                "answer": "Permanent settlements, population growth, and division of labor.",
            }
        ],
        summary=(
            "Rift Valley geology preserved human origins and hosted independent agricultural domestication."
        ),
        takeaways=[
            "Archeology studies material remains; oral tradition and written records also reconstruct history.",
        ],
    ),
    "ancient civilizations: mesopotamia and nile valley": _note(
        overview=(
            "River-valley civilizations in Mesopotamia and ancient Egypt pioneered irrigation, writing, codes of law, and monumental engineering."
        ),
        key_concepts=[
            "Mesopotamia (Tigris–Euphrates) created cuneiform wedge writing on clay tablets and Hammurabi's written Code of Laws.",
            "Ancient Egypt (Nile Valley—fed largely by Ethiopia's Blue Nile!) developed hieroglyphics, pyramids, solar calendars, and geometry.",
        ],
        definitions=[
            {
                "term": "Cuneiform & Hieroglyphics",
                "amharic": "ጥንታዊ የጽሑፍ ሥርዓቶች",
                "definition": "Early writing systems: Mesopotamian wedge-shaped marks vs. Egyptian picture-symbol scripts.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "River Valley Comparison",
                "expression": "Tigris–Euphrates → Mesopotamia (Ziggurats, Cuneiform)  |  Nile → Egypt (Pyramids, Hieroglyphs, Papyrus)",
                "note": "Annual river silt fertilized fields, supporting dense populations and centralized states.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Why Rivers Built Early States",
                "problem": "Why did organizing irrigation canals encourage centralized government?",
                "steps": [
                    "Canals required thousands of coordinated workers across villages.",
                    "States formed to allocate water fairly, collect grain taxes, and defend fertile valleys.",
                ],
                "answer": "Large-scale irrigation demanded coordinated administration and law.",
            }
        ],
        summary=(
            "Fertile river floodplains turned surplus grain into cities, writing, laws, and ancient science."
        ),
        takeaways=[
            "Ancient Kush/Meroë south of Egypt also flourished along the Nile with iron smelting.",
        ],
    ),
    "unification of modern ethiopia (1855-1889)": _note(
        overview=(
            "From 1855 to 1889, Ethiopia emerged from the fragmented Zemene Mesafint ('Era of Princes') into a centralized modernizing state defending its sovereignty."
        ),
        key_concepts=[
            "Emperor Tewodros II (r. 1855–1868) ended the Zemene Mesafint, launched military/administrative reforms, and promoted national unity.",
            "Emperor Yohannes IV (r. 1872–1889) defended Ethiopia's borders against Egyptian (Gundet 1875, Gura 1876) and Mahdist invasions (Metemma 1889).",
            "Emperor Menelik II consolidated territorial unity, founded Addis Ababa, and accelerated modern infrastructure.",
        ],
        definitions=[
            {
                "term": "Zemene Mesafint",
                "amharic": "ዘመነ መሳፍንት",
                "definition": "Period (1769–1855) when regional warlords wielded real power and central imperial authority fractured.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Key Monarchs & Reforms (1855–1889)",
                "expression": "Tewodros II (Centralization, Gafat Foundry) → Yohannes IV (Gundet/Gura Defense) → Menelik II (Modernization)",
                "note": "Battle of Ayshal (1853) and Deresge (1855) paved Kassa Hailu's coronation as Tewodros II.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Comparing Tewodros II and Yohannes IV",
                "problem": "How did Yohannes IV's federal governance approach differ from Tewodros II's approach?",
                "steps": [
                    "Tewodros II sought direct central control under a salaried national army.",
                    "Yohannes IV recognized loyal regional kings (like Menelik of Shewa) under loose imperial suzerainty.",
                ],
                "answer": "Tewodros used strict centralization; Yohannes used flexible regional suzerainty.",
            }
        ],
        summary=(
            "Centralization and border defense between 1855 and 1889 enabled Ethiopia to stand united against European colonialism."
        ),
        takeaways=[
            "Sebastopol was the giant cannon cast at Gafat under Tewodros II.",
        ],
    ),
    "the era of centralization: tewodros ii to menelik ii": _note(
        overview=(
            "Reunification, modernization of institutions (ministries, railway, schools, banking), and diplomatic resistance defined late 19th-century Ethiopia."
        ),
        key_concepts=[
            "Menelik II founded Addis Ababa (1886) with Empress Taytu Betul, established Ethiopia's first ministerial cabinet (1907), modern school (Menelik II, 1908), and Bank of Abyssinia (1905).",
            "The Ethio-Djibouti railway connected Addis Ababa to the Red Sea coast, transforming trade.",
        ],
        definitions=[
            {
                "term": "Treaty of Wuchale (1889)",
                "amharic": "የውጫሌ ውል",
                "definition": "Bilateral treaty whose Article 17 Amharic and Italian versions differed on sovereignty, sparking the Italo-Ethiopian war.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Article 17 Dispute (1889)",
                "expression": "Amharic Version: 'May consult' (Optional)  ≠  Italian Version: 'Must conduct' (Protectorate Claim)",
                "note": "Menelik II officially abrogated the treaty in 1893, preparing national defense.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Why Addis Ababa Became Permanent",
                "problem": "What role did Empress Taytu Betul play in selecting Addis Ababa?",
                "steps": [
                    "Descending from cold Entoto hills, Taytu favored the warm Filwoha hot springs and fertile plains.",
                    "She named the settlement 'Addis Ababa' ('New Flower').",
                ],
                "answer": "She selected the Filwoha site and named Addis Ababa.",
            }
        ],
        summary=(
            "Diplomatic resolve paired with state modernization positioned Ethiopia to defeat imperial invasion."
        ),
        takeaways=[
            "1889 Treaty of Wuchale Article 17 directly led to the 1896 Adwa campaign.",
        ],
    ),
    "the victory of adwa (1896)": _note(
        overview=(
            "On March 1, 1896 (Yekatit 23, 1888 EC), Ethiopian forces achieved a historic victory over colonial Italy at Adwa, reshaping African and world history."
        ),
        key_concepts=[
            "Emperor Menelik II issued a national mobilization call answered by fighters from every region of Ethiopia.",
            "Empress Taytu Betul played a decisive strategic role, cutting off Italian water at the Siege of Mekelle and leading troops in battle.",
            "Italy recognized Ethiopia's full sovereignty in the Treaty of Addis Ababa (October 1896).",
        ],
        definitions=[
            {
                "term": "Treaty of Addis Ababa (Oct 26, 1896)",
                "amharic": "የአዲስ አበባ ስምምነት",
                "definition": "Peace agreement nullifying Wuchale and confirming Ethiopia's absolute independence before world powers.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Global Impact of Adwa",
                "expression": "National Unity + Logistics (Empress Taytu) + Tactical Surprise ──► Decisive Victory (March 1, 1896)",
                "note": "Adwa inspired Pan-Africanism and anti-colonial pride globally ('Ethiopianism').",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Causes of Victory at Adwa",
                "problem": "List three major reasons Ethiopian forces defeated a modern European army at Adwa.",
                "steps": [
                    "1) Nationwide unity across regions (~100,000 fighters vs. ~17,000 Italian troops).",
                    "2) Superior local terrain knowledge and false intelligence supplied to General Baratieri.",
                    "3) Strong strategic leadership from Menelik II, Taytu Betul, Ras Makonnen, Ras Alula, and Ras Mengesha.",
                ],
                "answer": "National unity, terrain/intelligence advantage, and coordinated leadership.",
            }
        ],
        summary=(
            "Adwa remains a towering symbol of African sovereignty and united resistance against colonialism."
        ),
        takeaways=[
            "Victory of Adwa date: March 1, 1896 (Yekatit 23).",
        ],
    ),
    "map scales and coordinates": _note(
        overview=(
            "Maps compress Earth onto paper using consistent scales and locate places worldwide via latitude and longitude grids."
        ),
        key_concepts=[
            "Three map scale formats: Statement ('1 cm represents 2 km'), Representative Fraction (1:50,000), and Graphic/Linear bar.",
            "Large-scale maps (e.g., 1:10,000) show small areas in rich detail; small-scale maps (1:10,000,000) cover continents with less detail.",
            "Latitude runs East–West measuring distance North/South of the Equator (0°–90°); Longitude runs North–South measuring East/West of the Prime Meridian (0°–180°).",
        ],
        definitions=[
            {
                "term": "Representative Fraction (RF)",
                "amharic": "የካርታ መጠን ክፍልፋይ",
                "definition": "Unitless ratio Map Distance : Ground Distance (e.g., 1:50,000 means 1 cm on map = 50,000 cm = 0.5 km on ground).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Map Scale Conversion",
                "expression": "Ground Distance = Map Distance × Scale Denominator   (1 km = 100,000 cm)",
                "note": "Time zones shift by 1 hour every 15° of longitude (360° / 24 h = 15°/h).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Calculating Real Distance",
                "problem": "Two towns are 8 cm apart on a 1:50,000 topographic map. What is the real ground distance in km?",
                "steps": [
                    "Multiply map distance by scale: 8 cm × 50,000 = 400,000 cm.",
                    "Divide by 100,000 cm/km: 400,000 / 100,000 = 4 km.",
                ],
                "answer": "4 km",
            }
        ],
        summary=(
            "Dividing a map's RF denominator by 100,000 immediately tells how many kilometers 1 cm represents."
        ),
        takeaways=[
            "Ethiopia sits at GMT+3 (~45°E reference), roughly 3 hours ahead of London.",
        ],
    ),
    "map scale and contour interpretation": _note(
        overview=(
            "Topographic contour maps turn flat sheets into 3D landscapes showing hills, valleys, cliffs, and river slopes."
        ),
        key_concepts=[
            "Contour lines connect points of equal elevation above mean sea level.",
            "Closely spaced contours indicate a STEEP slope; widely spaced contours show a GENTLE slope.",
            "V-shaped contours crossing a river ALWAYS point UPSTREAM toward higher elevation.",
        ],
        definitions=[
            {
                "term": "Contour Interval (CI)",
                "amharic": "የከፍታ ልዩነት",
                "definition": "Constant vertical elevation gap between two adjacent contour lines (e.g., 20 m).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Terrain Recognition Guide",
                "expression": "Tight Contours = Steep Cliff  |  Concentric Rings (Increasing inward) = Hilltop  |  V pointing high = River Valley",
                "note": "Contour lines NEVER cross except at an overhanging cliff.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Calculating Slope Gradient",
                "problem": "Point A is at 1,800 m and Point B is at 2,200 m, separated horizontally by 2,000 m. Find the gradient.",
                "steps": [
                    "Vertical rise Δh = 2,200 − 1,800 = 400 m.",
                    "Gradient = Rise / Horizontal Run = 400 / 2,000 = 1/5 = 20% (or 1 in 5).",
                ],
                "answer": "1:5 (20% gradient)",
            }
        ],
        summary=(
            "Contour spacing reveals steepness instantly; concentric elevation loops pinpoint summits and basins."
        ),
        takeaways=[
            "Always read the map's contour interval (CI) and scale before interpreting terrain.",
        ],
    ),
    "internal forces: continental drift and plate tectonics": _note(
        overview=(
            "Internal tectonic forces driven by mantle convection slowly move continents, build mountain ranges, and trigger earthquakes and Rift volcanism."
        ),
        key_concepts=[
            "Alfred Wegener's Continental Drift proposed all continents once formed supercontinent Pangaea, backed by jigsaw coastlines, matching fossils, and rock belts.",
            "Lithospheric plates move over the ductile asthenosphere across three boundaries: Divergent (pulling apart, e.g., East African Rift & Red Sea), Convergent (colliding, building Himalayas/Andes), and Transform (sliding past, causing earthquakes).",
        ],
        definitions=[
            {
                "term": "Plate Tectonics",
                "amharic": "የምድር ንጣፎች እንቅስቃሴ",
                "definition": "Unifying theory explaining seafloor spreading, volcanoes, and earthquakes via rigid crustal plates.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Plate Boundary Actions",
                "expression": "Divergent (← →): Rifts & Seafloor Spreading  |  Convergent (→ ←): Trenches & Fold Mts  |  Transform (⇅): Earthquakes",
                "note": "The Afar Triangle sits at a classic triple junction where Nubian, Somali, and Arabian plates diverge!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Erta Ale & Afar Volcanism",
                "problem": "Why does Ethiopia's Afar region feature active volcanoes like Erta Ale?",
                "steps": [
                    "Afar lies along a divergent plate boundary where the crust stretches and thins.",
                    "Hot magma rises through cracks from the mantle to form shield volcanoes and lava lakes.",
                ],
                "answer": "Divergent crustal thinning along the East African Rift triple junction.",
            }
        ],
        summary=(
            "Mantle convection drives plate boundaries that reshape continents over millions of years."
        ),
        takeaways=[
            "Folding bends rock layers; faulting fractures and displaces them (forming horsts and grabens).",
        ],
    ),
    "internal structure of the earth and plate tectonics": _note(
        overview=(
            "Seismic wave data reveals Earth's layered interior—thin crust, thick convective mantle, liquid outer core, and solid iron-nickel inner core."
        ),
        key_concepts=[
            "Crust divides into thin dense basaltic oceanic crust and thicker lighter granitic continental crust.",
            "Liquid outer core generates Earth's protective magnetic field; extreme pressure keeps the inner core solid despite extreme heat.",
        ],
        definitions=[
            {
                "term": "Lithosphere",
                "amharic": "ጠንካራው የምድር ቅርፊት",
                "definition": "Rigid outer shell combining Earth's crust and uppermost solid mantle, broken into tectonic plates.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Earth's Concentric Layers (Outside → Inside)",
                "expression": "Crust (5–70 km) → Mantle (~2,900 km, Convection) → Liquid Outer Core → Solid Iron–Nickel Inner Core",
                "note": "Earthquake S-waves cannot pass through liquids, proving the outer core is molten!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Continental vs. Oceanic Subduction",
                "problem": "At a convergent coast, why does oceanic crust sink beneath continental crust?",
                "steps": [
                    "Oceanic basaltic crust (~3.0 g/cm³) is denser than continental granitic crust (~2.7 g/cm³).",
                    "Denser oceanic plate subducts into the mantle, fueling coastal volcanoes.",
                ],
                "answer": "Higher density causes oceanic plates to subduct.",
            }
        ],
        summary=(
            "Seismic waves confirm Earth's layered core and convective mantle powering surface tectonics."
        ),
        takeaways=[
            "Seismographs measure earthquake P-waves (faster, longitudinal) and S-waves (transverse, solids only).",
        ],
    ),
    "the fundamental problem of economics": _note(
        overview=(
            "Economics begins with a universal tension: human wants are unlimited, while productive resources—time, land, labor, and capital—are scarce."
        ),
        key_concepts=[
            "Scarcity forces every individual, household, business, and government to choose—even wealthy nations face scarcity.",
            "Every choice creates an opportunity cost: the value of the NEXT BEST alternative given up.",
            "Every society answers three core economic questions: What to produce? How to produce? For whom to produce?",
        ],
        definitions=[
            {
                "term": "Scarcity",
                "amharic": "የሀብት እጥረት",
                "definition": "Fundamental condition where finite available resources cannot satisfy unlimited human desires.",
            },
            {
                "term": "Opportunity Cost",
                "amharic": "የተተወ አማራጭ ዋጋ",
                "definition": "The single highest-valued alternative foregone whenever one option is chosen over another.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Three Basic Economic Questions",
                "expression": "Unlimited Wants + Finite Resources = Scarcity  ──►  1) What?  2) How?  3) For Whom?",
                "note": "Scarcity ≠ Shortage: scarcity is permanent everywhere; a temporary shortage happens when price is set too low.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Opportunity Cost in Study Planning",
                "problem": "Dawit has 2 free hours tonight. His top options are: (1) study Physics, (2) earn 200 ETB tutoring, or (3) watch a football match. If he chooses studying Physics, what is his opportunity cost?",
                "steps": [
                    "Opportunity cost counts ONLY the single NEXT BEST alternative forgone, NOT the sum of all unchosen items.",
                    "Between earning 200 ETB and watching football, tutoring is his higher-valued alternative.",
                ],
                "answer": "The 200 ETB he could have earned tutoring.",
            }
        ],
        summary=(
            "Because resources are scarce, every choice carries an opportunity cost."
        ),
        takeaways=[
            "Free goods (air in open nature) have zero opportunity cost; economic goods carry positive opportunity cost.",
            "Microeconomics studies individuals & firms; macroeconomics studies national GDP, inflation, and employment.",
        ],
    ),
    "opportunity cost and production possibility": _note(
        overview=(
            "The Production Possibility Frontier (PPF / PPC) visualizes scarcity, full efficiency, unemployment, and economic growth."
        ),
        key_concepts=[
            "Points ON the PPF curve represent productive efficiency (using all resources fully).",
            "Points INSIDE the PPF indicate unemployment or inefficient resource use; points OUTSIDE are currently unattainable without growth.",
            "A bowed-out (concave) PPF reflects increasing opportunity cost because resources are specialized.",
        ],
        definitions=[
            {
                "term": "Production Possibility Frontier (PPF)",
                "amharic": "የምርት አቅም ድንበር",
                "definition": "Graph showing maximum combinations of two goods an economy can produce with fixed resources and technology.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Marginal Opportunity Cost Formula",
                "expression": "Opportunity Cost of 1 unit of Good X = (Units of Good Y sacrificed) / (Units of Good X gained)",
                "note": "Better education, new irrigation, or technology shifts the entire PPF OUTWARD (economic growth)!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Calculating PPF Opportunity Cost",
                "problem": "Moving from Point A (100 tons Teff, 20 tractors) to Point B (70 tons Teff, 30 tractors), find the opportunity cost of 1 additional tractor.",
                "steps": [
                    "Tractors gained = 30 − 20 = 10 tractors.",
                    "Teff sacrificed = 100 − 70 = 30 tons.",
                    "Cost per tractor = 30 tons / 10 tractors = 3 tons of Teff.",
                ],
                "answer": "3 tons of Teff per tractor",
            }
        ],
        summary=(
            "PPF curves prove that producing more of one good at full capacity requires sacrificing some of another."
        ),
        takeaways=[
            "Moving along the PPF shows opportunity cost; shifting the PPF outward shows long-run economic growth.",
        ],
    ),
    "factors of production and economic systems": _note(
        overview=(
            "Production combines four inputs—Land, Labor, Capital, and Entrepreneurship—organized under different national economic systems."
        ),
        key_concepts=[
            "The 4 Factors and their Factor Payments: Land (Rent), Labor (Wages), Capital (Interest), Entrepreneurship (Profit).",
            "Economic systems differ by ownership and coordination: Traditional (custom), Command (central state plan), Market (prices & private firms), and Mixed (private enterprise + public regulation/infrastructure).",
        ],
        definitions=[
            {
                "term": "Physical Capital vs. Money",
                "amharic": "የምርት ካፒታል",
                "definition": "In economics, 'capital' means man-made machines, tools, factories, and roads—not paper cash alone.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Factors of Production & Incomes",
                "expression": "Land → Rent  |  Labor → Wages  |  Capital → Interest  |  Entrepreneurship → Profit",
                "note": "Nearly every modern country operates a Mixed Economy balancing market efficiency with public goods.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Classifying Bakery Inputs",
                "problem": "In an Addis Ababa bakery, classify the electric oven, wheat plot, baker, and bakery founder.",
                "steps": [
                    "Wheat plot = Land (natural resource).",
                    "Baker's work = Labor; Electric oven = Physical Capital; Risk-taking founder = Entrepreneur.",
                ],
                "answer": "Land, Labor, Capital, Entrepreneurship respectively.",
            }
        ],
        summary=(
            "Entrepreneurs coordinate land, labor, and capital to innovate and create value inside mixed economic frameworks."
        ),
        takeaways=[
            "Entrepreneurs bear business risk in exchange for profit (or loss).",
        ],
    ),
    "national income accounting: gdp and gnp": _note(
        overview=(
            "Macroeconomists track national economic output using Gross Domestic Product (GDP) and Gross National Product (GNP)."
        ),
        key_concepts=[
            "GDP counts market value of all FINAL goods and services produced INSIDE a country's borders in a year (avoiding double counting intermediate inputs).",
            "GNP = GDP + Net Factor Income from Abroad (citizen earnings abroad minus foreign-owned earnings inside).",
            "Real GDP adjusts Nominal GDP for inflation using base-year constant prices.",
        ],
        definitions=[
            {
                "term": "Real vs. Nominal GDP",
                "amharic": "እውነተኛ እና ስመ GDP",
                "definition": "Nominal GDP uses current-year prices; Real GDP removes inflation so true output volume growth can be compared across years.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Expenditure Approach to GDP",
                "expression": "GDP = C + I + G + (X − M)   |   GDP Deflator = (Nominal GDP / Real GDP) × 100",
                "note": "C = Household Consumption, I = Business Investment, G = Government Purchases, (X−M) = Net Exports.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Computing GDP",
                "problem": "Given C = 400B, I = 150B, G = 120B, Exports X = 60B, Imports M = 90B (in ETB), find GDP.",
                "steps": [
                    "Net exports (X − M) = 60 − 90 = −30B.",
                    "GDP = 400 + 150 + 120 − 30 = 640 billion ETB.",
                ],
                "answer": "640 billion ETB",
            }
        ],
        summary=(
            "GDP measures domestic production boundary; Real GDP per capita tracks true average output growth."
        ),
        takeaways=[
            "Used second-hand sales, pure financial stocks, and unpaid household chores are excluded from GDP.",
        ],
    ),
    "inflation and unemployment": _note(
        overview=(
            "Controlling inflation and lowering unemployment are twin macroeconomic goals shaping household purchasing power and living standards."
        ),
        key_concepts=[
            "Inflation is a sustained rise in the overall price level measured by the Consumer Price Index (CPI).",
            "Demand-pull inflation happens when aggregate spending exceeds capacity; cost-push inflation comes from higher energy/input costs.",
            "Unemployment categories: Frictional (job switching), Structural (skill mismatch/tech change), Cyclical (recession downturn), and Seasonal.",
        ],
        definitions=[
            {
                "term": "Consumer Price Index (CPI)",
                "amharic": "የሸማቾች ዋጋ ጠቋሚ",
                "definition": "Index tracking the cost of a fixed household basket of goods and services over time.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Inflation & Unemployment Rates",
                "expression": "Inflation % = ((CPI₂ − CPI₁)/CPI₁) × 100   |   Unemployment % = (Unemployed / Labor Force) × 100",
                "note": "Labor Force = Employed + Unemployed (actively seeking work).",
            },
        ],
        examples=[
            {
                "title": "Worked Example: CPI Inflation Rate",
                "problem": "If CPI rises from 120 in Year 1 to 138 in Year 2, compute the annual inflation rate.",
                "steps": [
                    "Change = 138 − 120 = 18.",
                    "Inflation = (18 / 120) × 100% = 15%.",
                ],
                "answer": "15% inflation",
            }
        ],
        summary=(
            "Real income rises only if nominal wages grow faster than CPI inflation."
        ),
        takeaways=[
            "Unexpected inflation hurts fixed-income pensioners/lenders and favors fixed-rate borrowers.",
            "Even healthy economies have small frictional + structural ('natural') unemployment.",
        ],
    ),
    "inflation, unemployment and stabilization policies": _note(
        overview=(
            "Governments and central banks (such as the National Bank of Ethiopia) apply fiscal and monetary policies to stabilize business cycles."
        ),
        key_concepts=[
            "Expansionary Fiscal Policy cuts taxes and/or raises public infrastructure spending (G) to fight recessions.",
            "Contractionary Monetary Policy raises policy interest rates and bank reserve ratios to cool high inflation.",
        ],
        definitions=[
            {
                "term": "Fiscal vs. Monetary Policy",
                "amharic": "የፊስካል እና የገንዘብ ፖሊሲ",
                "definition": "Fiscal policy = Parliament/Ministry of Finance taxes & spending; Monetary policy = Central Bank money supply & interest rates.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Policy Toolkit Match",
                "expression": "Recession / High Cyclical Unemployment → Expansionary (Taxes ↓, G ↑, Rates ↓)\nHigh Inflation → Contractionary (Taxes ↑, G ↓, Rates ↑)",
                "note": "Supply-side improvements (training, logistics, power reliability) fight stagflation in the long run.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Fighting Inflation",
                "problem": "An overheating economy faces 20% demand-pull inflation. Recommend one monetary action.",
                "steps": [
                    "Central bank can raise interest rates or increase commercial bank reserve requirements.",
                    "Higher borrowing costs slow excess credit growth and ease aggregate demand.",
                ],
                "answer": "Raise policy interest rates / reserve requirements (contractionary monetary policy).",
            }
        ],
        summary=(
            "Coordinating fiscal budgets with central bank monetary tools smooths booms and recessions."
        ),
        takeaways=[
            "Central banks steer money supply and interest rates; ministries manage budgets and taxation.",
        ],
    ),
    "computer hardware and peripherals": _note(
        overview=(
            "Computer hardware comprises the electronic components that accept input, process data, store files, and deliver output."
        ),
        key_concepts=[
            "CPU (Central Processing Unit) executes instructions via Control Unit (CU) and Arithmetic Logic Unit (ALU).",
            "RAM (Random Access Memory) is fast volatile primary workspace; SSD/HDD provides permanent non-volatile secondary storage.",
            "Input devices (keyboard, mouse, scanner, microphone) feed data in; output devices (monitor, printer, speaker) display results.",
        ],
        definitions=[
            {
                "term": "Volatile vs. Non-Volatile Memory",
                "amharic": "ተለዋዋጭ እና ቋሚ ማህደረ ትውስታ",
                "definition": "RAM loses unsaved contents when power shuts off (volatile); ROM and SSD/HDD retain data without power (non-volatile).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Data Storage Units",
                "expression": "8 bits = 1 Byte  |  1 KB = 1024 B  |  1 MB = 1024 KB  |  1 GB = 1024 MB",
                "note": "ROM stores permanent firmware (BIOS/UEFI) needed to boot the computer.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Classifying Hardware Devices",
                "problem": "Classify: (a) SSD, (b) CPU ALU, (c) Touchscreen.",
                "steps": [
                    "(a) SSD = Non-volatile secondary storage.",
                    "(b) ALU = Processing unit performing arithmetic and logic.",
                    "(c) Touchscreen = Dual Input & Output (I/O) device.",
                ],
                "answer": "Storage, Processing, and Hybrid I/O respectively.",
            }
        ],
        summary=(
            "Every digital task follows the IPOS cycle: Input → Process → Output + Storage."
        ),
        takeaways=[
            "CPU speed is measured in Hertz (GHz = billions of cycles/sec).",
        ],
    ),
    "operating systems and file management": _note(
        overview=(
            "The Operating System (OS) bridges hardware and user applications, managing memory, processes, security, and hierarchical files."
        ),
        key_concepts=[
            "Core OS roles: process scheduling, memory allocation, device drivers, user interface (GUI/CLI), and file systems.",
            "Examples: Windows, Linux (Ubuntu), macOS, Android, and iOS.",
            "File extensions (.pdf, .docx, .py, .jpg) identify file formats and default programs.",
        ],
        definitions=[
            {
                "term": "File Path",
                "amharic": "የፋይል አድራሻ",
                "definition": "Hierarchical route from root drive through nested folders to locate a file (e.g., C:\\Docs\\Physics.pdf).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Clean File Hygiene",
                "expression": "Subject_Grade_Topic.ext  (e.g., Grade10_Physics_Optics.pdf)",
                "note": "Avoid illegal filename characters (/ \\ : * ? \" < > |) and keep backups of critical schoolwork.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: System vs. Application Software",
                "problem": "Explain why a smartphone needs Android/iOS (OS) even if you only use a calculator app.",
                "steps": [
                    "The calculator is application software—it cannot directly talk to touch sensors, RAM, or battery chips safely.",
                    "The OS allocates memory, schedules CPU time, and draws screen pixels for the app.",
                ],
                "answer": "The OS manages shared hardware resources so applications can run.",
            }
        ],
        summary=(
            "Understanding OS resource management and tidy folder structures boosts productivity and safety."
        ),
        takeaways=[
            "Application software helps users do tasks; system software runs and protects the computer itself.",
        ],
    ),
    "computer networks and the osi model": _note(
        overview=(
            "Modern networks and the Internet communicate across standardized protocol layers so phones, servers, and routers interoperate globally."
        ),
        key_concepts=[
            "Network scopes: LAN (Local Area, school/office), MAN (city), WAN (Wide Area across countries/Internet).",
            "The 7-layer OSI model breaks communication into Physical, Data Link, Network, Transport, Session, Presentation, Application.",
            "Switches forward frames by MAC address at Layer 2; Routers forward IP packets across networks at Layer 3.",
        ],
        definitions=[
            {
                "term": "TCP vs. UDP (Layer 4)",
                "amharic": "TCP እና UDP መተላለፊያ",
                "definition": "TCP guarantees ordered reliable delivery with handshakes (web/email); UDP is lightweight and fast for live streaming/gaming.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "OSI 7 Layers (Bottom → Top)",
                "expression": "1.Physical (Bits) → 2.Data Link (MAC/Switch) → 3.Network (IP/Router) → 4.Transport (TCP/UDP) → 5.Session → 6.Presentation → 7.Application (HTTP/DNS)",
                "note": "Mnemonic bottom-up: 'Please Do Not Throw Sausage Pizza Away'.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Mapping Web Browsing Protocols",
                "problem": "Match HTTP, IP addressing, and Ethernet switches to their OSI layers.",
                "steps": [
                    "HTTP runs at Layer 7 (Application).",
                    "IP routing operates at Layer 3 (Network).",
                    "Ethernet switch / MAC operates at Layer 2 (Data Link).",
                ],
                "answer": "HTTP = Layer 7, IP = Layer 3, Switch/MAC = Layer 2.",
            }
        ],
        summary=(
            "Layered networking isolates hardware transmission from routing, reliability, and user applications."
        ),
        takeaways=[
            "DNS translates human domain names (eduai.et) into numeric IP addresses.",
        ],
    ),
    "cybersecurity, cryptography, and digital defense": _note(
        overview=(
            "Cybersecurity safeguards digital systems, personal credentials, and national infrastructure against malware, phishing, and unauthorized access."
        ),
        key_concepts=[
            "CIA Triad: Confidentiality (authorized reading only), Integrity (tamper-free data), Availability (reliable uptime).",
            "Symmetric encryption (AES) uses ONE shared secret key (fast for bulk data); Asymmetric encryption (RSA, ECC) uses a Public + Private key pair.",
            "Hashing (SHA-256, bcrypt) is ONE-WAY—passwords are stored salted & hashed, never plaintext.",
        ],
        definitions=[
            {
                "term": "Phishing & Social Engineering",
                "amharic": "ፊሺንግ (የማታለያ ጥቃት)",
                "definition": "Deceptive messages or fake login pages tricking users into revealing passwords or OTP codes.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Symmetric vs. Asymmetric Keys",
                "expression": "Symmetric (AES): 1 Shared Key (Fast)  |  Asymmetric (RSA): Public Key (Encrypt) + Private Key (Decrypt)",
                "note": "HTTPS (TLS) combines asymmetric handshakes to exchange a fast symmetric session key!",
            },
        ],
        examples=[
            {
                "title": "Worked Example: CIA Triad Classification",
                "problem": "Match each threat to Confidentiality, Integrity, or Availability: (a) DDoS flooding a site, (b) altering exam grades in a DB, (c) leaking private messages.",
                "steps": [
                    "(a) DDoS knocks servers offline ⇒ breaks Availability.",
                    "(b) Tampering with grades ⇒ breaks Integrity.",
                    "(c) Unauthorized reading ⇒ breaks Confidentiality.",
                ],
                "answer": "(a) Availability, (b) Integrity, (c) Confidentiality.",
            }
        ],
        summary=(
            "Strong salted passwords, multi-factor authentication (2FA), HTTPS, and vigilance defeat common attacks."
        ),
        takeaways=[
            "Never share 2FA OTP codes or passwords—even with someone claiming to be 'support'.",
        ],
    ),
    "cybersecurity, cryptography and ethical practices": _note(
        overview=(
            "Ethical digital citizenship pairs cryptographic defense with privacy respect, intellectual property awareness, and safe online habits."
        ),
        key_concepts=[
            "Two-Factor Authentication (2FA) requires something you know (password) plus something you have (phone/token).",
            "Firewalls filter unauthorized network traffic; encrypted backups prevent ransomware data loss.",
        ],
        definitions=[
            {
                "term": "Digital Signature",
                "amharic": "ዲጂታል ፊርማ",
                "definition": "Cryptographic signature signed with a sender's private key proving authenticity and non-repudiation.",
            },
        ],
        formulas_or_rules=[
            {
                "title": "Defense-in-Depth",
                "expression": "Strong Passwords + 2FA + Regular Backups + OS Updates + Skepticism of Links",
                "note": "Encryption protects Confidentiality; hashing + digital signatures verify Integrity.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Checking a Suspicious Link",
                "problem": "You receive an urgent SMS saying your bank account will close unless you sign in at 'http://ethio-bank-login-free.com'. What should you do?",
                "steps": [
                    "Notice urgency pressure, non-official domain name, and unencrypted HTTP.",
                    "Do NOT click; verify directly via the official bank app or verified URL.",
                ],
                "answer": "Ignore/report as a phishing attempt.",
            }
        ],
        summary=(
            "Layered habits and ethical responsibility keep both individuals and institutions cyber-safe."
        ),
        takeaways=[
            "Verify sender domains carefully before entering any credentials.",
        ],
    ),
    "artificial intelligence & machine learning basics": _note(
        overview=(
            "Artificial Intelligence (AI) and Machine Learning (ML) enable software to recognize patterns, translate languages, and assist learners dynamically."
        ),
        key_concepts=[
            "Machine Learning improves automatically from data without hard-coding every rule explicitly.",
            "Three ML paradigms: Supervised Learning (labeled input-output examples, e.g., exam grading/spam filter), Unsupervised Learning (finding hidden clusters without labels), and Reinforcement Learning (learning via rewards & penalties).",
            "Responsible AI checks data quality, avoids unfair bias, and keeps humans in the decision loop.",
        ],
        definitions=[
            {
                "term": "Training vs. Test Data",
                "amharic": "የማሰልጠኛ እና የሙከራ ውሂብ",
                "definition": "Training data teaches model weights; unseen test data measures true generalization without memorization (overfitting).",
            },
        ],
        formulas_or_rules=[
            {
                "title": "ML Learning Paradigms",
                "expression": "Supervised = Labeled (X → Y)  |  Unsupervised = Unlabeled Clusters  |  Reinforcement = Agent + Action + Reward",
                "note": "Overfitting happens when a model memorizes training noise and performs poorly on new exams/inputs.",
            },
        ],
        examples=[
            {
                "title": "Worked Example: Selecting an ML Paradigm",
                "problem": "Classify: (a) predicting house prices from past labeled sales, (b) grouping shoppers by spending habits with no predefined categories.",
                "steps": [
                    "(a) Past sales include known price labels Y ⇒ Supervised Learning (regression).",
                    "(b) Grouping without labels ⇒ Unsupervised Learning (clustering).",
                ],
                "answer": "(a) Supervised Learning, (b) Unsupervised Learning.",
            }
        ],
        summary=(
            "Clean data, clear evaluation splits, and human ethics turn ML into reliable real-world tools."
        ),
        takeaways=[
            "Garbage in, garbage out: model accuracy depends heavily on training data quality.",
        ],
    ),
}

LESSON_NOTES_CATALOG["nuclear physics, binding energy & radioactivity"] = LESSON_NOTES_CATALOG[
    "nuclear physics and radioactivity"
]


def build_generic_structured_notes(
    title: str,
    subject: str,
    grade_level: str,
    raw_text: str,
) -> dict[str, Any]:
    """Build clean, structured fallback study notes for any lesson not explicitly listed."""
    cleaned = (raw_text or "").strip()
    sentences = [s.strip() for s in cleaned.replace("\n", " ").split(".") if s.strip()]
    lead = f"{sentences[0]}." if sentences else f"Explore core concepts and exam skills for {title}."
    extra = [f"{s}." for s in sentences[1:4] if s]
    return _note(
        overview=f"In {grade_level} {subject}, '{title}' builds foundational concepts needed for national curriculum mastery. {lead}",
        key_concepts=(
            extra
            if extra
            else [
                f"Understand the core principles and terminology of {title}.",
                f"Connect theoretical definitions in {subject} to practical Ethiopian curriculum applications.",
                "Practice applying step-by-step reasoning to solve exam-style problems.",
            ]
        ),
        definitions=[
            {
                "term": title.split(":")[0].strip(),
                "amharic": f"{subject}",
                "definition": lead,
            }
        ],
        formulas_or_rules=[
            {
                "title": f"{subject} Core Principle",
                "expression": f"Review key laws, units, and step-by-step relationships covered in {title}.",
                "note": "Always double-check definitions, units, and boundary conditions on exams.",
            }
        ],
        examples=[
            {
                "title": f"Guided Walkthrough: {title}",
                "problem": f"How do you approach a standard {grade_level} {subject} problem on {title}?",
                "steps": [
                    "Read the prompt carefully and list all known quantities or conditions.",
                    "Recall the governing definition, theorem, or formula.",
                    "Work step by step and verify units or reasonableness of your answer.",
                ],
                "answer": "Clear, verified curriculum solution.",
            }
        ],
        summary=f"{title} connects foundational {subject} theory to structured problem-solving for {grade_level}.",
        takeaways=[
            f"Master the core definitions in {title}.",
            f"Test yourself using the AI Tutor or {subject} 60-question model exam.",
        ],
    )


def get_structured_notes_for_lesson(
    title: str,
    subject: str = "Curriculum",
    grade_level: str = "Grade 10",
    raw_text: str = "",
) -> dict[str, Any]:
    """Look up rich structured notes by lesson title (with clean normalized fallback)."""
    key = (title or "").strip().lower()
    if key in LESSON_NOTES_CATALOG:
        return LESSON_NOTES_CATALOG[key]

    # Try matching partial normalized prefixes cleanly
    for catalog_key, payload in LESSON_NOTES_CATALOG.items():
        if catalog_key in key or key in catalog_key:
            return payload

    return build_generic_structured_notes(title, subject, grade_level, raw_text)


def format_structured_notes_markdown(notes: dict[str, Any]) -> str:
    """Format a structured notes dictionary into clean, readable Markdown/text."""
    parts: list[str] = []

    if notes.get("overview"):
        parts.append("## Overview\n" + str(notes["overview"]).strip())

    concepts = notes.get("key_concepts") or []
    if concepts:
        parts.append("## Key Concepts\n" + "\n".join(f"• {c}" for c in concepts))

    defs = notes.get("definitions") or []
    if defs:
        def_lines = []
        for item in defs:
            term = item.get("term", "")
            amharic = item.get("amharic", "")
            definition = item.get("definition", "")
            label = f"**{term}** ({amharic})" if amharic else f"**{term}**"
            def_lines.append(f"• {label}: {definition}")
        parts.append("## Key Definitions\n" + "\n".join(def_lines))

    rules = notes.get("formulas_or_rules") or []
    if rules:
        rule_lines = []
        for r in rules:
            rule_lines.append(f"**{r.get('title', 'Formula')}**: `{r.get('expression', '')}`")
            if r.get("note"):
                rule_lines.append(f"  _Note: {r['note']}_")
        parts.append("## Formulas & Core Rules\n" + "\n".join(rule_lines))

    examples = notes.get("examples") or []
    if examples:
        ex_lines = []
        for ex in examples:
            ex_lines.append(f"### {ex.get('title', 'Worked Example')}")
            ex_lines.append(f"**Problem:** {ex.get('problem', '')}")
            for idx, step in enumerate(ex.get("steps") or [], start=1):
                ex_lines.append(f"{idx}. {step}")
            if ex.get("answer"):
                ex_lines.append(f"**Answer:** {ex['answer']}")
        parts.append("## Step-by-Step Examples\n" + "\n".join(ex_lines))

    if notes.get("summary"):
        parts.append("## Summary\n" + str(notes["summary"]).strip())

    takeaways = notes.get("takeaways") or []
    if takeaways:
        parts.append("## Key Takeaways\n" + "\n".join(f"✓ {t}" for t in takeaways))

    return "\n\n".join(parts)
