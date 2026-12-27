from numbers import Number
from typing import Any, Never

class IntNegativeInfinity:
    def __eq__(self, other):
        return isinstance(other, IntNegativeInfinity)

    def __repr__(self) -> str:
        return "IntNegativeInfinity()"

    def __lt__(self, other) -> bool:
        if isinstance(other, IntNegativeInfinity):
            return False
        if isinstance(other, int):
            return True
        if isinstance(other, IntPosInfinity):
            return True
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return True
        if isinstance(other, int):
            return True
        if isinstance(other, IntPosInfinity):
            return True
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return False
        if isinstance(other, int):
            return False
        if isinstance(other, IntPosInfinity):
            return False
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return True
        if isinstance(other, int):
            return False
        if isinstance(other, IntPosInfinity):
            return False
        raise TypeError

    def __hash__(self) -> int:
        return -1

    def __add__(self, other) -> IntNegativeInfinity:
        if isinstance(other, IntNegativeInfinity):
            return IntNegativeInfinity()
        if isinstance(other, int):
            return IntNegativeInfinity()
        if isinstance(other, IntPosInfinity):
            raise ArithmeticError
        raise TypeError

    def __sub__(self, other):
        if isinstance(other, IntNegativeInfinity):
            raise ArithmeticError
        if isinstance(other, int):
            return IntNegativeInfinity()
        if isinstance(other, IntPosInfinity):
            return IntNegativeInfinity()
        raise TypeError

    def __neg__(self):
        return IntPosInfinity()

    def template(self, other):
        if isinstance(other, IntNegativeInfinity):
            return
        if isinstance(other, int):
            return
        if isinstance(other, IntPosInfinity):
            return
        raise TypeError


class IntPosInfinity:
    def __eq__(self, other):
        return isinstance(other, IntPosInfinity)

    def __repr__(self) -> str:
        return "IntPosInfinity()"

    def __gt__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return True
        if isinstance(other, int):
            return True
        if isinstance(other, IntPosInfinity):
            return False
        raise TypeError

    def __ge__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return True
        if isinstance(other, int):
            return True
        if isinstance(other, IntPosInfinity):
            return True
        raise TypeError

    def __lt__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return False
        if isinstance(other, int):
            return False
        if isinstance(other, IntPosInfinity):
            return False
        raise TypeError

    def __le__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return False
        if isinstance(other, int):
            return False
        if isinstance(other, IntPosInfinity):
            return True
        raise TypeError

    def __hash__(self) -> int:
        return 1

    def __add__(self, other):
        if isinstance(other, IntNegativeInfinity):
            raise ArithmeticError
        if isinstance(other, int):
            return IntPosInfinity()
        if isinstance(other, IntPosInfinity):
            return IntPosInfinity()
        raise TypeError

    def __sub__(self, other):
        if isinstance(other, IntNegativeInfinity):
            return IntPosInfinity()
        if isinstance(other, int):
            return IntPosInfinity()
        if isinstance(other, IntPosInfinity):
            raise ArithmeticError
        raise TypeError

    def __neg__(self):
        return IntNegativeInfinity()

    def template(self, other):
        if isinstance(other, IntNegativeInfinity):
            return
        if isinstance(other, int):
            return
        if isinstance(other, IntPosInfinity):
            return
        raise TypeError

    # __add__
    # __radd__
    # __sub__
    # __rsub__
    # __mul__
    # __rmul__
    # __truediv__
    # __rtruediv__
    # __floordiv__
    # __rfloordiv__
    # __mod__
    # __rmod__
    # __pow__
    # __rpow__
    # __lt__
    # __le__
    # __gt__
    # __ge__
    # __neg__
    # __pos__
    # __abs__
    # __int__
    # __float__
    # __complex__
    # __round__
    # __trunc__
    # __floor__
    # __ceil__

type ExtendedIntegerType = int | IntNegativeInfinity | IntPosInfinity

class ForbiddenNumber(Number):
    def __hash__(self) -> int:
        return 0

    def __eq__(self, value: object, /) -> bool | Never:
        if isinstance(value, ForbiddenNumber):
            return True
        self._forbidden()

    # rest of class is AI generated

    def _forbidden(self, *_: Any, **__: Any) -> Never:
        raise TypeError("Tried to compute with ForbidNaN")

    __add__ = _forbidden
    __radd__ = _forbidden
    __sub__ = _forbidden
    __rsub__ = _forbidden
    __mul__ = _forbidden
    __rmul__ = _forbidden
    __truediv__ = _forbidden
    __rtruediv__ = _forbidden
    __floordiv__ = _forbidden
    __rfloordiv__ = _forbidden
    __mod__ = _forbidden
    __rmod__ = _forbidden
    __pow__ = _forbidden
    __rpow__ = _forbidden
    __lt__ = _forbidden
    __le__ = _forbidden
    __gt__ = _forbidden
    __ge__ = _forbidden
    __neg__ = _forbidden
    __pos__ = _forbidden
    __abs__ = _forbidden
    __int__ = _forbidden
    __float__ = _forbidden
    __complex__ = _forbidden
    __round__ = _forbidden
    __trunc__ = _forbidden
    __floor__ = _forbidden
    __ceil__ = _forbidden


ForbidNaN = ForbiddenNumber()

# __all__ = ["ForbidNaN", "IntInfinity"]

if __name__ == '__main__':
    assert isinstance(ForbidNaN, Number)
    try:
        ForbidNaN + 1
        assert False
    except TypeError as e:
        print(e)
    try:
        ForbidNaN < 1
        assert False
    except TypeError as e:
        print(e)
    assert ForbidNaN != 1