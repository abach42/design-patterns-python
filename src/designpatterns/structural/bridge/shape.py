from abc import ABC, abstractmethod

from .renderer import Renderer


class Shape[R](ABC):
    """Abstraction: holds the renderer, which is the bridge to the implementation."""

    # draw() returns whatever the renderer produces
    def __init__(self, renderer: Renderer[R]) -> None:
        self._renderer = renderer

    @abstractmethod
    def draw(self) -> R: ...
