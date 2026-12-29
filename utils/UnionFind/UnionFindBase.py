from collections import defaultdict
from collections.abc import Hashable
from typing import overload, Iterable


class UnionFindBase[T: Hashable]:
    _to_original: list[T] | tuple[T, ...]
    _to_index: dict[T, int]
    _pointers: list[int]
    _sizes: list[int]
    _set_count: int

    @property
    def set_count(self):
        return self._set_count

    @overload
    def __init__(self, arg: Iterable[T] | None):
        ...

    @overload
    def __init__(self, arg: UnionFindBase[T]):
        ...

    def __init__(self, arg: Iterable[T] | None | UnionFindBase[T] = None):
        if arg is None:
            arg = []
        if isinstance(arg, Iterable):
            items = list(arg)
            self._to_original = items
            self._to_index = {item: i for i, item in enumerate(items)}
            self._pointers = list(range(len(items)))
            self._sizes = [1] * len(items)
            self._set_count = len(items)
            return
        if isinstance(arg, UnionFindBase):
            other = arg
            self._to_index = dict(other._to_index)
            self._to_original = list(other._to_original)
            self._pointers = list(other._pointers)
            self._sizes = list(other._sizes)
            self._set_count = other._set_count
            return
        # noinspection unreachable-code
        name = arg.__name__ if hasattr(arg, "__name__") else repr(arg)
        # noinspection unreachable-code
        raise TypeError(f"expected an Iterable, UnionFind, or None, got {name}")

    def _find(self, x: int) -> int:
        """
        Find the id of the representative of x's set.
        Externally pure, but not internally.
        Can change the parent of nodes, but never the representative.
        :param x: an element id
        :return: the id of the representative of x's set
        """
        while self._pointers[x] != x:
            x_old_parent = self._pointers[x]
            # x is adopted by their grandparent
            grandparent = self._pointers[x_old_parent]
            self._pointers[x] = grandparent
            self._sizes[x_old_parent] -= self._sizes[x]
            x = x_old_parent
        return x

    def related(self, x: T, y: T) -> bool:
        """
        Returns true if two elements are in the same set
        """
        return self._find(self._to_index[x]) == self._find(self._to_index[y])

    def to_sets(self) -> list[set[T]]:
        setlist: defaultdict[int, list[T]] = defaultdict(list)
        for idx, item in enumerate(self._to_original):
            key = self._find(idx)
            setlist[key].append(item)
        return [set(l) for l in setlist.values()]

    def siblings_o_n(self, x: T) -> set[T]:
        x_ptr = self._find(self._to_index[x])
        l = []
        for y_ptr, parent  in enumerate(self._pointers):
            if self._find(parent) == x_ptr:
                l.append(self._to_original[y_ptr])
        return set(l)

    def __contains__(self, item: T):
        return item in self._to_index
