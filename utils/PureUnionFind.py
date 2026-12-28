from collections.abc import Hashable
from typing import Tuple


class PureUnionFind[T: Hashable]:
    """
    Stores a partition of a set into disjoint subsets
    because the items are fixed,
    union returning a new unionfind
        can reuse toIndex and toOriginal

    either overlay or copy pointers+ranks
    overlay allows the rest of the tree to flatten but introduces a dict
    copy pointers + ranks is always O(n)
    use a dynamic union find as an overlay?
        there's still a dict to get to_index
    """

    __toIndex: dict[T, int] # readonly
    __toOriginal: tuple[T]
    __pointers: list[int]
    __ranks: tuple[int]
    # __sizes: list[int]
    setCount: int

    def __init__(self, items: Tuple[T]):
        pass