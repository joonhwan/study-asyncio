import asyncio 
import logging
from util import delay, log

logger = log.getLogger()


async def add_one(number: int) -> int:
    return number + 1
 
async def hello_world_message() -> str:
    await delay(1)
    return 'Hello World!'

async def main() -> None:
    message = await hello_world_message()
    one_plus_one = await add_one(1)
    logger.info(one_plus_one)
    logger.info(message)
 
asyncio.run(main()) 