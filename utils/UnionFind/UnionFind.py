from collections.abc import Iterable
from typing import Hashable

from .UnionFindBase import UnionFindBase


class UnionFind[T: Hashable](UnionFindBase[T]):
    """
    Stores a partition of a set into disjoint subsets
    """

    # _to_original: list[T]
    # _to_index: dict[T, int]
    # _pointers: list[int]
    # _sizes: list[int]
    # _set_count: int

    def __init__(self, arg: Iterable[T] | None | UnionFindBase[T] = None):
        # are you happy, type-checker?
        if isinstance(arg, UnionFindBase):
            super().__init__(arg)
        else:
            super().__init__(arg)

    def add(self, item: T) -> bool:
        """

        :param item: item to add
        :return: True if item was added, False if it already existed
        """
        if item in self._to_index:
            return False
        new_idx = len(self._to_original)
        self._to_original.append(item)  # todo
        self._to_index[item] = new_idx
        self._pointers.append(new_idx)
        self._set_count += 1
        self._sizes.append(1)
        return True

    def union(self, x_original: T, y_original: T) -> bool:
        """
        Puts two elements into the same set.
        :returns: False if the two elements were in the same set, True if two sets were joined.
        """
        x = self._to_index[x_original]
        y = self._to_index[y_original]
        x = self._find(x)
        y = self._find(y)
        if x == y:
            # different from UndoableUnionFind
            return False
        # merge by size, smaller into the bigger
        if self._sizes[x] < self._sizes[y]:
            x, y = y, x
        self._pointers[y] = x
        self._sizes[x] += self._sizes[y]
        self._set_count -= 1
        return True
