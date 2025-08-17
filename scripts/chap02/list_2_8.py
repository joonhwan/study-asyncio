import asyncio 
import logging
from util import delay, log

logger = log.getLogger()


async def add_one(number: int) -> int:
    logger.info(f"adding one + {number}")
    return number + 1
 
async def hello_world_message() -> str:
    await delay(1)
    return 'Hello World!'

async def main() -> None:
    one_plus_one_task = asyncio.create_task(add_one(1))
    message_task = asyncio.create_task(hello_world_message())
    
    message = await message_task
    logger.info("here...")
    
    one_plus_one = await one_plus_one_task
    logger.info(one_plus_one)
    logger.info(message)
 
asyncio.run(main()) 