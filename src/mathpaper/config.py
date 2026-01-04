from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Dict, Any

import yaml

from .models import PaperSpec


DEFAULT_CONFIG = {
    "exam_type": "A-Level Style",
    "modules": ["algebra", "number_theory"],
    "num_questions": 2,
    "difficulty_distribution": {"easy": 1, "medium": 1},
    "points": 5,
    "seed": 42,
    "language": "bilingual",
    "teacher_version": True,
    "paper_id": "",
}


def write_template(path: Path) -> None:
    path.write_text(yaml.safe_dump(DEFAULT_CONFIG, sort_keys=False), encoding="utf-8")


def load_spec(path: Path) -> PaperSpec:
    data: Dict[str, Any] = yaml.safe_load(path.read_text(encoding="utf-8"))
    paper_id = data.get("paper_id") or f"{data['exam_type'].lower().replace(' ', '_')}_{data['seed']}"
    return PaperSpec(
        exam_type=data["exam_type"],
        modules=list(data["modules"]),
        num_questions=int(data["num_questions"]),
        difficulty_distribution=dict(data["difficulty_distribution"]),
        points=int(data["points"]),
        seed=int(data["seed"]),
        language=data["language"],
        teacher_version=bool(data["teacher_version"]),
        paper_id=paper_id,
    )


def spec_to_dict(spec: PaperSpec) -> Dict[str, Any]:
    return asdict(spec)
