from .component import Component


class Decorator(Component):
    """Wraps a component and has the same interface, so decorators can be stacked."""

    def __init__(self, component: Component) -> None:
        self._component = component
