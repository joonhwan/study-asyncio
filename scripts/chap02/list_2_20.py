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
async def get_example_status() -> int:
    return requests.get('http://www.example.com').status_code

@async_timed()
async def main():
    task_1 = asyncio.create_task(get_example_status())
    task_2 = asyncio.create_task(get_example_status())
    task_3 = asyncio.create_task(get_example_status())
    print(await task_1)
    print(await task_2)
    print(await task_3)
 
asyncio.run(main())