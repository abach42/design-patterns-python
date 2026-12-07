from designpatterns.behavioral.iterator.generator.tree import Tree


def test_tree_is_traversed_depth_first() -> None:
    tree = Tree(1, Tree(2, Tree(3)), Tree(4))

    assert list(tree) == [1, 2, 3, 4]


def test_every_loop_starts_a_new_traversal() -> None:
    tree = Tree("a", Tree("b"))

    assert list(tree) == list(tree) == ["a", "b"]
