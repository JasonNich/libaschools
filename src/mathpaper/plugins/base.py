from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Dict, Type

from ..models import Item, PaperSpec


class QuestionPlugin(ABC):
    name: str
    topic: str

    @abstractmethod
    def generate(self, rng, spec: PaperSpec, index: int) -> Item:
        raise NotImplementedError


REGISTRY: Dict[str, Type[QuestionPlugin]] = {}


def register(plugin_cls: Type[QuestionPlugin]) -> Type[QuestionPlugin]:
    REGISTRY[plugin_cls.name] = plugin_cls
    return plugin_cls


def available_plugins() -> Dict[str, Type[QuestionPlugin]]:
    return REGISTRY.copy()
