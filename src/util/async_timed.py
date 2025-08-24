import functools
from time import time, perf_counter
from util.delay import generate_short_sha1
from util.log import getLogger
from typing import Callable, Any

logger = getLogger()

indent_state = {
    "indent": 0
}
 
def async_timed(icon=None):
    # icon = random.choice(['❤️😮🔥🚗⬅️🫨☕'])
    def wrapper(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapped(*args, **kwargs) -> Any:
            indent = indent_state['indent'] * '    '
            indent_state['indent'] += 1
            key = generate_short_sha1()
            if isinstance(icon, str):
                key = f"{icon} {key}"
            logger.info(f'[{key}] {indent} starting {func} with args {args} {kwargs}')
            start = perf_counter()
            try:
                return await func(*args, **kwargs)
            finally:
                end = perf_counter()
                total = end - start
                logger.info(f'[{key}] {indent} finished {func} in {total:.4f} second(s)')
                indent_state['indent'] -= 1

        return wrapped  
    return wrapper