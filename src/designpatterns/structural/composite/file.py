from dataclasses import dataclass

from .file_system_component import FileSystemComponent


# Leaf
@dataclass(frozen=True)
class File(FileSystemComponent):
    name: str
    size: int

    def get_size(self) -> int:
        return self.size

    def show_details(self) -> str:
        return f"File: {self.name} ({self.size} KB)"
