from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from .base import QuestionPlugin, register
from ..models import Item, PaperSpec


@register
@dataclass
class LinearEquationPlugin(QuestionPlugin):
    name: str = "linear_equation"
    topic: str = "algebra"

    def generate(self, rng, spec: PaperSpec, index: int) -> Item:
        x = sp.symbols("x")
        a = rng.randint(2, 6)
        b = rng.randint(-5, 5)
        c = rng.randint(1, 6)
        d = rng.randint(-6, 6)
        equation = sp.Eq(a * x + b, c * x + d)
        solution = sp.solve(equation, x)
        answer = solution[0]
        prompt = f"Solve $ {sp.latex(equation)} $."
        answer_tex = f"$x = {sp.latex(answer)}$"
        solution_tex = (
            f"Rearrange: ${sp.latex(a * x + b)} = {sp.latex(c * x + d)}$. "
            f"So ${sp.latex((a - c) * x)} = {sp.latex(d - b)}$, hence $x = {sp.latex(answer)}$."
        )
        uncertainties = None
        try:
            check = sp.simplify(a * answer + b - (c * answer + d))
            if check != 0:
                uncertainties = "Sympy validation failed."
        except Exception:
            uncertainties = "Sympy validation failed."
        return Item(
            item_id=f"alg-{index}",
            topic=self.topic,
            difficulty="easy",
            points=spec.points,
            prompt_tex=prompt,
            answer_tex=answer_tex,
            solution_tex=solution_tex,
            images=[],
            uncertainties=uncertainties,
        )
