from typing import Hashable, override, Iterable

from .UnionFindBase import UnionFindBase


class UndoableUnionFind[T: Hashable](UnionFindBase[T]):
    """
    Less optimal than UnionFind but supports undo
    """
    # _to_index: dict[T, int]
    # _to_original: tuple[T, ...]
    # _pointers: list[int]
    # _sizes: list[int]
    _edit_stack: list[int]

    def __init__(self, arg: Iterable[T] | None | UnionFindBase[T] = None):
        # are you happy, type-checker?
        if isinstance(arg, UnionFindBase):
            super().__init__(arg)
        else:
            super().__init__(arg)
        self._edit_stack = []

    @override
    def _find(self, x):
        """
        No path compression
        :param x: id of the item
        """
        prev, cur = x, self._pointers[x]
        while prev != cur:
            prev = cur
            cur = self._pointers[cur]
        return cur

    def union(self, x_original: T, y_original: T):
        """
        Puts two elements into the same set.

        Unnecessary unions create an ambiguous undo stack,
        so they are not allowed and raise an error.
        """
        x = self._to_index[x_original]
        y = self._to_index[y_original]
        x = self._find(x)
        y = self._find(y)
        if x == y:
            # different from UnionFind
            raise ValueError("unnecessary unions create an ambiguous undo stack")
        # merge by size, smaller into the bigger
        if self._sizes[x] < self._sizes[y]:
            x, y = y, x
        self._pointers[y] = x
        self._sizes[x] += self._sizes[y]
        self._set_count -= 1
        self._edit_stack.append(y)
        return

    def undo(self):
        """
        assembly is just disassembly in reverse
        """
        y = self._edit_stack.pop()  # undo self._edit_stack.append(y)
        self._set_count += 1  # undo self.setCount -= 1
        x = self._pointers[y]
        assert y != x
        assert self._pointers[x] == x
        self._sizes[x] -= self._sizes[y]  # undo self._sizes[x] += self._sizes[y]
        self._pointers[y] = y  # undo self._pointers[y] = x

    def clear_history(self):
        self._edit_stack = []


def main():
    from random import shuffle
    from itertools import product

    from UnionFind import UnionFind
    items = tuple("abcdefg")
    add_order = list(items)
    shuffle(add_order)
    testee_undo = UndoableUnionFind(items)
    proctor = UnionFind(items)
    pairs = tuple(zip(add_order, add_order[1:]))
    for idx, pair in enumerate(pairs):
        testee_undo.union(pair[0], pair[1])
        proctor.union(pair[0], pair[1])
        for x, y in product(items, items):
            assert proctor.related(x, y) == testee_undo.related(x, y)
        for a, b in pairs[idx + 1:]:
            testee_undo.union(a, b)
        for _ in pairs[idx + 1:]:
            testee_undo.undo()
        for x, y in product(items, items):
            assert proctor.related(x, y) == testee_undo.related(x, y)


if __name__ == '__main__':
    main()
