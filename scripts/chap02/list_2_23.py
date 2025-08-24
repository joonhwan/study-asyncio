from asyncio import Future
import asyncio
import functools
from time import time, perf_counter

import requests
from util import async_timed, delay
from util.log import getLogger
from typing import Callable, Any

logger = getLogger()
print = logger.info
 
@async_timed()
async def cpu_bound_work() -> int:
    counter = 0
    for i in range(100000000):
        counter = counter + 1
    return counter
 
 
async def main() -> None:
    logger.info("debug...")
    asyncio.get_running_loop().slow_callback_duration = 1.0
    x = cpu_bound_work
    task_one = asyncio.create_task(x())
    await task_one
 
asyncio.run(main(), debug=True)