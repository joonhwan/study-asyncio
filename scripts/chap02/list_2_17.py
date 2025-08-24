from asyncio import Future
import asyncio
import functools
from time import time, perf_counter
from util import async_timed
from util.log import getLogger
from typing import Callable, Any

logger = getLogger()
print = logger.info
 
 
@async_timed('❤️')
async def delay(delay_seconds: int) -> int:
    print(f'sleeping for {delay_seconds} second(s)')
    await asyncio.sleep(delay_seconds)
    print(f'finished sleeping for {delay_seconds} second(s)')
    return delay_seconds
 
 
@async_timed('😮')
async def main():
    task_one = asyncio.create_task(delay(2))
    task_two = asyncio.create_task(delay(3))
 
    await task_one
    await task_two
 
 
asyncio.run(main())