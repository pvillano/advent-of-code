from collections.abc import Hashable
from typing import Self

from .UnionFindBase import UnionFindBase


class FrozenUnionFind[T: Hashable](UnionFindBase[T]):

    def __new__(cls, other: UnionFindBase[T]) -> Self:
        if isinstance(other, cls):
            return other
        return super().__new__(cls)

    # noinspection missing-constructor
    def __init__(self, other: UnionFindBase[T]):

        # ChatGPT: __init__ is still called after __new__,
        # even when __new__ returns an existing instance.
        # Therefore, we guard against reinitializing it
        if isinstance(other, FrozenUnionFind):
            return

        self._to_index = dict(other._to_index)
        # this becomes static
        self._to_original = tuple(other._to_original)
        # still perform path compression!
        self._pointers = list(other._pointers)
        self._sizes = list(other._sizes)
        self._set_count = other._set_count
