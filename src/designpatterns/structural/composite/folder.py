from .file_system_component import FileSystemComponent

INDENT = "  "


# Composite
class Folder(FileSystemComponent):
    def __init__(self, name: str) -> None:
        self.name = name
        self.components: list[FileSystemComponent] = []

    def add_component(self, component: FileSystemComponent) -> None:
        self.components.append(component)

    def remove_component(self, component: FileSystemComponent) -> None:
        self.components.remove(component)

    def get_size(self) -> int:
        return sum(component.get_size() for component in self.components)

    def show_details(self) -> str:
        lines = [f"Folder: {self.name}"]
        for component in self.components:
            lines.extend(INDENT + line for line in component.show_details().splitlines())
        return "\n".join(lines)
