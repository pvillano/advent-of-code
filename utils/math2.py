from numbers import Number
from typing import Any, Never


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

__all__ = ["ForbidNaN"]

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