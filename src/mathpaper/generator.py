from __future__ import annotations

import json
from pathlib import Path
from random import Random
from typing import List

from .models import Item, PaperSpec
from .plugins import algebra, number_theory  # noqa: F401
from .plugins.base import available_plugins


def _select_plugins(modules: List[str]) -> List[str]:
    registry = available_plugins()
    selected = []
    for name, plugin_cls in registry.items():
        if plugin_cls().topic in modules:
            selected.append(name)
    if not selected:
        raise ValueError("No plugins available for selected modules.")
    return selected


def generate_items(spec: PaperSpec) -> List[Item]:
    rng = Random(spec.seed)
    selected = _select_plugins(spec.modules)
    registry = available_plugins()
    items: List[Item] = []
    for i in range(spec.num_questions):
        plugin_name = selected[i % len(selected)]
        plugin = registry[plugin_name]()
        items.append(plugin.generate(rng, spec, i + 1))
    return items


def write_items_json(path: Path, items: List[Item]) -> None:
    payload = [item.to_dict() for item in items]
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
