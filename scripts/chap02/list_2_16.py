from asyncio import Future
import asyncio
import functools
from time import time, perf_counter
from util.log import getLogger
from typing import Callable, Any

logger = getLogger()
print = logger.info
 
 
 
def async_timed():
    def wrapper(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapped(*args, **kwargs) -> Any:
            print(f'starting {func} with args {args} {kwargs}')
            start = perf_counter()
            try:
                return await func(*args, **kwargs)
            finally:
                end = perf_counter()
                total = end - start
                print(f'finished {func} in {total:.4f} second(s)')
 
        return wrapped
 
    return wrapper