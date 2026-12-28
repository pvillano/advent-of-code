from collections import defaultdict
from collections.abc import Iterable
from typing import Hashable


class UnionFind[T: Hashable]:
    """
    Stores a partition of a set into disjoint subsets
    """

    __toIndex: dict[T, int]
    __toOriginal: list[T]
    __pointers: list[int]
    __ranks: list[int]
    # __sizes: list[int]
    setCount: int

    def __init__(self, items: Iterable[T]|None = None):
        """

        :param items: a list of immutable items to be used as keys
        """
        self.__toOriginal = list(items or [])
        self.__toIndex = {item: i for i, item in enumerate(self.__toOriginal)}
        self.__pointers = list(range(len(self.__toOriginal)))
        self.setCount = len(self.__toOriginal)
        self.__ranks = [0] * len(self.__toOriginal)
        # self.__sizes = [1] * len(self.__toOriginal)

    def add(self, item: T) -> bool:
        """

        :param item: item to add
        :return: True if item was added, False if it already existed
        """
        if item in self.__toIndex:
            return False
        new_idx = len(self.__toOriginal)
        self.__toOriginal.append(item)
        self.__toIndex[item] = new_idx
        self.__pointers.append(new_idx)
        self.setCount += 1
        self.__ranks.append(0)
        # self.__sizes.append(1)
        return True


    def __find(self, x: int) -> int:
        """
        Find the id of the representative of x's set.
        Externally pure, but not internally.
        Can change the parent of nodes, but never the representative.
        :param x:
        :return:
        """
        while self.__pointers[x] != x:
            x_old_parent = self.__pointers[x]
            # x is adopted by their grandparent
            grandparent = self.__pointers[x_old_parent]
            self.__pointers[x] = grandparent
            # self.__sizes[x_old_parent] -= self.__sizes[x]
            x = x_old_parent
        return x

    def find(self, x: T) -> T:
        """
        Find the representative of x's set.
        :param x:
        :return:
        """
        return self.__toOriginal[self.__find(self.__toIndex[x])]

    def union(self, x_original: T, y_original: T):
        """
        Puts two elements into the same set.
        """
        x = self.__toIndex[x_original]
        y = self.__toIndex[y_original]
        x = self.__find(x)
        y = self.__find(y)
        # assert x == self.__pointers[x] # invariant from find
        # assert y == self.__pointers[y] # invariant from find
        if x == y:
            return
        # the new parent should have the higher starting rank
        # so that max height does not grow
        if self.__ranks[x] < self.__ranks[y]:
            x, y = y, x
        # # alternatively merge by size, smaller into the bigger
        # if self.__sizes[x] < self.__sizes[y]:
        #     x, y = y, x
        self.__pointers[y] = x
        # self.__sizes[x] += self.__sizes[y]
        self.setCount -= 1
        # the distance from the bottom only changes if y makes x taller
        if self.__ranks[x] == self.__ranks[y]:
            self.__ranks[x] += 1
        return

    def related(self, x: T, y: T) -> bool:
        """
        returns true if two elements are in the same set
        """
        return self.__find(self.__toIndex[x]) == self.__find(self.__toIndex[y])

    def to_sets(self) -> list[set[T]]:
        setlist: defaultdict[int, list[T]] = defaultdict(list)
        for idx, item in enumerate(self.__toOriginal):
            key = self.__find(idx)
            setlist[key].append(item)
        return [set(l) for l in setlist.values()]


__all__ = ["UnionFind"]