from typing import Hashable


class UnionFindUndoable[T: Hashable]:
    """
    Less optimal than UnionFind but supports undo
    """
    __toIndex: dict[T, int]
    __toOriginal: tuple[T, ...]
    __pointers: list[int]
    __sizes: list[int]
    __edit_stack: list[int]

    def __init__(self, items: tuple[T, ...]):
        self.__toOriginal = items
        self.__toIndex = {item: i for i, item in enumerate(self.__toOriginal)}
        self.__pointers = list(range(len(self.__toOriginal)))
        self.__sizes = [1] * len(self.__toOriginal)
        self.setCount = len(self.__toOriginal)
        self.__edit_stack = []

    def __find(self, x: int):
        """
        No path compression
        :param x: id of the item
        """
        prev, cur = x, self.__pointers[x]
        while prev != cur:
            prev = cur
            cur = self.__pointers[cur]
        return cur

    def union(self, x_original: T, y_original: T):
        """
        Puts two elements into the same set.

        Unnecessary unions create an ambiguous undo stack,
        so they are not allowed and raise an error.
        """
        x = self.__toIndex[x_original]
        y = self.__toIndex[y_original]
        x = self.__find(x)
        y = self.__find(y)
        # assert x == self.__pointers[x] # invariant from find
        # assert y == self.__pointers[y] # invariant from find
        if x == y:
            raise ValueError("unnecessary unions create an ambiguous undo stack")
        # merge by size, smaller into the bigger
        if self.__sizes[x] < self.__sizes[y]:
            x, y = y, x
        self.__pointers[y] = x
        self.__sizes[x] += self.__sizes[y]
        self.setCount -= 1
        self.__edit_stack.append(y)
        return

    def undo(self):
        """
        assembly is just disassembly in reverse
        """
        y = self.__edit_stack.pop() # undo self.__edit_stack.append(y)
        self.setCount += 1 # undo self.setCount -= 1
        x = self.__pointers[y]
        assert y != x
        assert self.__pointers[x] == x
        self.__sizes[x] -= self.__sizes[y] # undo self.__sizes[x] += self.__sizes[y]
        self.__pointers[y] = y # undo self.__pointers[y] = x



    def related(self, x: T, y: T) -> bool:
        """
        returns true if two elements are in the same set
        """
        return self.__find(self.__toIndex[x]) == self.__find(self.__toIndex[y])

def main():
    from random import shuffle
    from itertools import product

    from UnionFind import UnionFind
    items = tuple("abcdefg")
    add_order = list(items)
    shuffle(add_order)
    testee_undo = UnionFindUndoable(items)
    proctor = UnionFind(items)
    pairs = tuple(zip(add_order, add_order[1:]))
    for idx, pair in enumerate(pairs):
        testee_undo.union(pair[0], pair[1])
        proctor.union(pair[0], pair[1])
        for x, y in product(items, items):
            assert proctor.related(x, y) == testee_undo.related(x,y)
        for a,b in pairs[idx+1:]:
            testee_undo.union(a,b)
        for _ in pairs[idx+1:]:
            testee_undo.undo()
        for x, y in product(items, items):
            assert proctor.related(x, y) == testee_undo.related(x,y)

if __name__ == '__main__':
    main()