import pytest

from designpatterns.structural.composite.file import File
from designpatterns.structural.composite.folder import Folder


@pytest.fixture
def folder2() -> Folder:
    folder1 = Folder("Folder1")
    folder1.add_component(File("file1.txt", 120))
    folder1.add_component(File("file2.txt", 200))

    folder2 = Folder("Folder2")
    folder2.add_component(folder1)
    folder2.add_component(File("file3.txt", 50))
    return folder2


def test_composite_shows_tree(folder2: Folder) -> None:
    expected_details = (
        "Folder: Folder2\n"
        "  Folder: Folder1\n"
        "    File: file1.txt (120 KB)\n"
        "    File: file2.txt (200 KB)\n"
        "  File: file3.txt (50 KB)"
    )

    assert folder2.show_details() == expected_details


def test_composite_sums_sizes_recursively(folder2: Folder) -> None:
    assert folder2.get_size() == 370


def test_leaf_and_composite_are_treated_uniformly(folder2: Folder) -> None:
    file = File("file4.txt", 30)
    folder2.add_component(file)
    assert folder2.get_size() == 400

    folder2.remove_component(file)
    assert folder2.get_size() == 370
