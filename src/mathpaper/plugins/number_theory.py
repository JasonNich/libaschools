from __future__ import annotations

from dataclasses import dataclass

import sympy as sp

from .base import QuestionPlugin, register
from ..models import Item, PaperSpec


@register
@dataclass
class ModularArithmeticPlugin(QuestionPlugin):
    name: str = "mod_arithmetic"
    topic: str = "number_theory"

    def generate(self, rng, spec: PaperSpec, index: int) -> Item:
        modulus = rng.choice([5, 7, 9, 11, 13])
        a = rng.randint(2, modulus - 1)
        b = rng.randint(2, modulus - 1)
        n = rng.randint(2, 6)
        value = pow(a, n, modulus)
        prompt = (
            f"Compute $ {a}^{{{n}}} + {b} $ modulo {modulus}. "
            "Give the least non-negative residue."
        )
        answer_val = (value + b) % modulus
        answer_tex = f"${answer_val}$"
        solution_tex = (
            f"Compute $ {a}^{{{n}}} \\equiv {value} \\pmod{{{modulus}}} $, "
            f"so $ {a}^{{{n}}} + {b} \\equiv {answer_val} \\pmod{{{modulus}}} $."
        )
        uncertainties = None
        try:
            check = sp.Mod(a**n + b, modulus)
            if int(check) != answer_val:
                uncertainties = "Sympy validation failed."
        except Exception:
            uncertainties = "Sympy validation failed."
        return Item(
            item_id=f"nt-{index}",
            topic=self.topic,
            difficulty="easy",
            points=spec.points,
            prompt_tex=prompt,
            answer_tex=answer_tex,
            solution_tex=solution_tex,
            images=[],
            uncertainties=uncertainties,
        )
