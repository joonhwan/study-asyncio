import asyncio 
import logging
from time import sleep
from util import delay, log

logger = log.getLogger()
print = logger.info

async def hello_every_second():
    for i in range(2):
        await asyncio.sleep(1)
        print("I'm running other code while I'm waiting!")
 
 
async def main():
    # create_task 는 작업을 시작하게 하지 않는다?
    first_delay = asyncio.create_task(delay(3, "first"))
    second_delay = asyncio.create_task(delay(3, "second"))
    # await delay(1, 'here delay')
    await delay(0)
    logger.info("here 1")
    sleep(1)
    
    await hello_every_second()
    logger.info("here 2")
    await first_delay
    logger.info("here 3")
    await second_delay
    logger.info("here 4")
 
asyncio.run(main()) 