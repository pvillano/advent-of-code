__all__ = ["pipe"]

from collections.abc import Callable


def pipe(first, *args: Callable):
    for func in args:
        first = func(first)
    return first

class TailCall:
    fn: Callable
    args: tuple
    kwargs: dict
    def __init__(self, fn: Callable, *args, **kwargs):
        if hasattr(fn, "tail_original"):
            self.fn = fn.tail_original
        else:
            self.fn = fn
        self.args = args
        self.kwargs = kwargs

    def __call__(self):
        return self.fn(*self.args, **self.kwargs)

    # for developers
    def __repr__(self) -> str:
        cls = self.__class__.__name__
        return f"{cls}({self.fn}, args={self.args}, kwargs={self.kwargs})"


def tail_optimize[I, O](user_function: Callable[I, O]):
    """
    Allows a function to do stackless tail calls, so long as they're wrapped with TailCall

    ```python
    @tail_optimize
    def binary_search(l, value, start, stop):
        if start >= stop:
            return start
        mid = (start+stop)//2 # might be subtle bug
        if l[mid] < value:
            return TailCall(binary_search, mid + 1, stop)
        if l[mid] > value:
            return TailCall(binary_search, start, mid - 1)
        assert l[mid] == value
        return mid
    ```

    :param user_function:
    :return:
    """
    def wrapper(*args, **kwargs):
        retval = user_function(*args, **kwargs)
        while isinstance(retval, TailCall):
            retval = retval()
        return retval


    wrapper.__name__ = user_function.__name__
    wrapper.__dict__ = user_function.__dict__
    wrapper.__doc__ = user_function.__doc__
    wrapper.tail_original = user_function
    return wrapper



if __name__ == '__main__':
    import inspect

    @tail_optimize
    def binary_search(l, value, start, stop):
        print("len stack:", len(inspect.stack()))
        if start >= stop:
            return start
        mid = (start + stop) // 2  # might be subtle bug
        if l[mid] < value:
            return TailCall(binary_search, l, value, mid + 1, stop)
        if l[mid] > value:
            return TailCall(binary_search, l, value, start, mid - 1)
        assert l[mid] == value
        return mid

    print(binary_search(tuple(range(100)), 33, 0, 100))