from .file_system_component import FileSystemComponent

INDENT = "  "


class Folder(FileSystemComponent):
    """Composite: holds children and computes its size from theirs."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._components: list[FileSystemComponent] = []

    def add_component(self, component: FileSystemComponent) -> None:
        self._components.append(component)

    def remove_component(self, component: FileSystemComponent) -> None:
        self._components.remove(component)

    @property
    def size(self) -> int:
        return sum(component.size for component in self._components)

    def show_details(self) -> str:
        lines = [f"Folder: {self.name}"]
        for component in self._components:
            lines.extend(INDENT + line for line in component.show_details().splitlines())
        return "\n".join(lines)
