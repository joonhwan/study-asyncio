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
  
def call_later():
    print("I'm being called in the future!")
    
    
async def main():
    loop = asyncio.get_running_loop()
    loop.call_soon(call_later)
    await delay(1)
 
asyncio.run(main())