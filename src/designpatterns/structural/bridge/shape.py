from abc import ABC, abstractmethod

from .renderer import Renderer


# "Abstraction"
class Shape[R](ABC):
    # dependency on Renderer makes the bridge; draw() returns what the renderer produces
    def __init__(self, renderer: Renderer[R]) -> None:
        self._renderer = renderer

    @abstractmethod
    def draw(self) -> R: ...
