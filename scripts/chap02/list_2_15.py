from asyncio import Future
import asyncio
from util.log import getLogger
logger = getLogger()
print = logger.info

 
def make_request() -> Future:
    future = Future()
    asyncio.create_task(set_future_value(future))    # ❶Create a task to asynchronously set the value of the future.
    return future
 
 
async def set_future_value(future) -> None:
    await asyncio.sleep(1)                           # ❷Wait 1 second before setting the value of the future.
    future.set_result(42)
 
 
async def main():
    print("making request...")
    future = make_request()
    print(f'Is the future done? {future.done()}')
    value = await future                             # ❸Pause main until the future’s value is set.
    print(f'Is the future done? {future.done()}')
    print(value)
 
 
asyncio.run(main())