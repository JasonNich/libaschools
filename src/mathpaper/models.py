from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Item:
    item_id: str
    topic: str
    difficulty: str
    points: int
    prompt_tex: str
    answer_tex: str
    solution_tex: str
    images: List[str] = field(default_factory=list)
    uncertainties: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.item_id,
            "topic": self.topic,
            "difficulty": self.difficulty,
            "points": self.points,
            "prompt_tex": self.prompt_tex,
            "answer_tex": self.answer_tex,
            "solution_tex": self.solution_tex,
            "images": self.images,
            "uncertainties": self.uncertainties,
        }


@dataclass
class PaperSpec:
    exam_type: str
    modules: List[str]
    num_questions: int
    difficulty_distribution: Dict[str, int]
    points: int
    seed: int
    language: str
    teacher_version: bool
    paper_id: str
