from abc import abstractmethod, ABC

from utils import UnionFind

SimpleCell = tuple[int, int, int, int] | tuple[None, None, None, None]
FrozenCell = tuple[int | None, int | None, int | None, int | None,]
LiveCell = list[int | None]
FrozenAtlas = tuple[tuple[FrozenCell]]
UncertainAtlas = list[list[list[int | None]]]

class OverlayABC(ABC):
    @abstractmethod
    def get(self, r: int, c: int) -> tuple[int | None]:
        raise NotImplementedError

    @abstractmethod
    def set(self, r: int, c: int, i: int, v: int | None):
        raise NotImplementedError

    @abstractmethod
    def union(self, rc0, rc1):
        raise NotImplementedError

    @abstractmethod
    def related(self, rc0, rc1):
        raise NotImplementedError


class OverlayOverlay(OverlayABC):
    __base_overlay: OverlayABC
    __overlay_atlas: dict[tuple[int, int], list[int | None]]
    __overlay_union_find: UnionFind[tuple[int, int]]

    def __init__(self, overlay: OverlayABC):
        self.__base_overlay = overlay
        self.__overlay_atlas = dict()
        self.__overlay_union_find = UnionFind()

    def get(self, r: int, c: int) -> tuple[int | None]:
        rc = (r, c)
        if rc in self.__overlay_atlas:
            return tuple(self.__overlay_atlas[rc])
        return self.__base_overlay.get(r, c)

    def set(self, r: int, c: int, i: int, v: int | None):
        self.__overlay_atlas[(r, c)][i] = v

    def union(self, rc0, rc1):
        if self.__base_overlay.related(rc0, rc1):
            return
        self.__overlay_union_find.add(rc0)
        self.__overlay_union_find.add(rc1)
        self.__overlay_union_find.union(rc0, rc1)

    def related(self, rc0, rc1):
        return self.__base_overlay.related(
            self.__overlay_union_find.find(rc0),
            self.__overlay_union_find.find(rc1),
        )


class LeafOverlay(OverlayABC):
    """
    Expected to be strictly more specific than the base atlas and union-find,
    which must not be updated for the lifetime of this object
    """
    __base_atlas: UncertainAtlas
    __base_union_find: UnionFind[tuple[int, int]]
    __overlay_atlas: dict[tuple[int, int], list[int | None]]
    __overlay_union_find: UnionFind[tuple[int, int]]

    def __init__(self, atlas: UncertainAtlas, union_find: UnionFind[tuple[int, int]]):
        self.__base_atlas = atlas
        self.__base_union_find = union_find
        self.__overlay_atlas = dict()
        self.__overlay_union_find = UnionFind()

    def get(self, r: int, c: int) -> tuple[int | None]:
        rc = (r, c)
        if rc in self.__overlay_atlas:
            return tuple(self.__overlay_atlas[rc])
        return tuple(self.__base_atlas[r][c])

    def set(self, r: int, c: int, i: int, v: int | None):
        self.__overlay_atlas[(r, c)][i] = v

    def union(self, rc0, rc1):
        if self.__base_union_find.related(rc0, rc1):
            return
        self.__overlay_union_find.add(rc0)
        self.__overlay_union_find.add(rc1)
        self.__overlay_union_find.union(rc0, rc1)

    def related(self, rc0, rc1):
        return self.__base_union_find.related(
            self.__overlay_union_find.find(rc0),
            self.__overlay_union_find.find(rc1),
        )

    def apply(self) -> tuple[UncertainAtlas, UnionFind[tuple[int, int]]]:
        for subset in self.__overlay_union_find.to_sets():
            if len(subset) < 2:
                continue
            an_item = next(iter(subset))
            for item in subset:
                self.__base_union_find.union(an_item, item)
        self.__overlay_union_find = UnionFind()

        for (r, c), v in self.__overlay_atlas.items():
            for i in range(4):
                if v[i] is not None:
                    self.__base_atlas[r][c][i] = v[i]
        self.__overlay_atlas = dict()

        return self.__base_atlas, self.__base_union_find