from pathlib import Path

import json

from mathpaper.generator import generate_items, write_items_json
from mathpaper.latex import render_student
from mathpaper.models import PaperSpec


def _spec(seed: int) -> PaperSpec:
    return PaperSpec(
        exam_type="Test",
        modules=["algebra", "number_theory"],
        num_questions=2,
        difficulty_distribution={"easy": 2},
        points=5,
        seed=seed,
        language="en",
        teacher_version=True,
        paper_id=f"test_{seed}",
    )


def test_reproducible_items(tmp_path: Path) -> None:
    spec = _spec(123)
    items_a = generate_items(spec)
    items_b = generate_items(spec)
    assert [item.to_dict() for item in items_a] == [item.to_dict() for item in items_b]

    out = tmp_path / "items.json"
    write_items_json(out, items_a)
    loaded = json.loads(out.read_text(encoding="utf-8"))
    assert len(loaded) == 2
    assert loaded[0]["id"].startswith("alg-")


def test_render_latex() -> None:
    spec = _spec(456)
    items = generate_items(spec)
    latex = render_student(spec, items, "imagelib")
    assert "\\begin{document}" in latex
    assert items[0].prompt_tex in latex


def test_items_json_schema(tmp_path: Path) -> None:
    spec = _spec(789)
    items = generate_items(spec)
    out = tmp_path / "items.json"
    write_items_json(out, items)
    payload = json.loads(out.read_text(encoding="utf-8"))
    required = {"id", "topic", "difficulty", "points", "prompt_tex", "answer_tex", "solution_tex", "images", "uncertainties"}
    for entry in payload:
        assert required.issubset(entry.keys())


def test_algebra_answer_validation() -> None:
    spec = _spec(101)
    items = generate_items(spec)
    algebra_item = items[0]
    assert algebra_item.topic == "algebra"
    assert algebra_item.uncertainties is None
